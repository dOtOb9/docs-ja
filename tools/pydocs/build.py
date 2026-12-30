"""NumPy / pandas / Matplotlib の訳文ページを組み立てる。

訳文（pages/<lib>/<page>.md）には文章だけを書き、コードは原文から番号で取り込む。
pandas と Matplotlib のコードは実行し、出力と図を生成する。NumPy は原文のdoctestを照合する。

  python tools/pydocs/build.py source <lib> <page>   # 訳すための原文を、コードを番号に置き換えて表示
  python tools/pydocs/build.py build [<lib>/<page>]  # 訳文からMDX、図、目次を生成
  python tools/pydocs/build.py relink                # あとから訳したページへの公式リンクを、サイト内へ向ける

原文は SRC（環境変数 PYDOCS_SRC、既定は ../pydocs-src）の下に各リポジトリを置く。
詳しくは tools/pydocs/README.md を参照。
"""
import ast, contextlib, cProfile, doctest, functools, hashlib, importlib.util, io, itertools, json, os, pstats, re, shutil, statistics, sys, tempfile, textwrap, time, timeit, traceback, uuid, warnings, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SRC = Path(os.environ.get('PYDOCS_SRC', ROOT.parent / 'pydocs-src')).resolve()
LIBS = json.loads((HERE / 'toc.json').read_text(encoding='utf-8'))


def pages(lib):
    """目次に載っている全ページを {名前: 項目} で返す"""
    out = {}
    def walk(items):
        for x in items:
            walk(x['items']) if 'items' in x else out.setdefault(x['id'], x)
    walk(LIBS[lib]['toc'])
    return out


def translated(lib):
    return {p.stem for p in (HERE / 'pages' / lib).glob('*.md') if p.stem != 'index'}


# ---------------------------------------------------------------- 原文の読み取り

def indent(s):
    return len(s) - len(s.lstrip())


def body_after(lines, i, base):
    """i 行目以降の、base より深い字下げの塊を返す"""
    j = i
    while j < len(lines) and (not lines[j].strip() or indent(lines[j]) > base):
        j += 1
    while j > i and not lines[j - 1].strip():
        j -= 1
    return textwrap.dedent('\n'.join(lines[i:j])).strip('\n'), j


def scan_rst(text):
    """RSTを ('text', 行) と (コードの種類, 本体, オプション) の列に分ける"""
    lines, i, out, literal = text.split('\n'), 0, [], None
    while i < len(lines):
        s = lines[i]
        m = re.match(r'(\s*)\.\. +(ipython|plot|code-block|sourcecode|code|testcode|testsetup|testcleanup)::\s*(\S*)', s)
        if m:
            body, j = body_after(lines, i + 1, len(m[1]))
            opts = re.match(r'(?:\s*:[\w-]+:.*\n?)*', body)[0]
            body = textwrap.dedent(body[len(opts):].strip('\n'))
            kind = m[2]
            if kind == 'testcleanup':   # 原文でも表示されない後片付け
                i, literal = j, None
                continue
            if kind == 'ipython':
                kind = 'hidden' if ':suppress:' in opts else 'ipython'
                if '@verbatim' in body or ':verbatim:' in opts:
                    kind = 'literal'
                    body = re.sub(r'(?m)^\s*@verbatim\n', '', body)
            elif kind == 'testsetup':
                kind = 'setup'
            elif kind != 'plot':
                kind = 'literal'
            out.append((kind, body, {'lang': m[3], 'opts': opts}))
            i, literal = j, None
            continue
        m = re.match(r'(\s*)\.\.(?: (?![_|\[]).*)?$', s)
        if m and '::' not in s:   # コメント。原文でも表示されないので、照合用のコードだけを拾う
            body, j = body_after(lines, i + 1, len(m[1]))
            if '>>>' in body:
                out.append(('setup', body[body.index('>>>'):], {}))
            i, literal = j, None
            continue
        if s.strip().startswith('>>>') and (literal is None or indent(s) <= literal):
            j = i   # 本文にそのまま書かれたdoctestは、空行の次が >>> でなければ終わる
            while j < len(lines) and (lines[j].strip() or (j + 1 < len(lines) and lines[j + 1].strip().startswith('>>>'))):
                j += 1
            out.append(('doctest', textwrap.dedent('\n'.join(lines[i:j])).strip('\n'), {}))
            i = j
            continue
        if s.strip().startswith('>>>') or (literal is not None and s.strip() and indent(s) > literal):
            base = indent(s) - 1
            body, j = body_after(lines, i, base)
            out.append(('doctest' if body.startswith('>>>') else 'literal', body, {}))
            i, literal = j, None
            continue
        if s.strip():
            literal = indent(s) if s.rstrip().endswith('::') and not re.match(r'\s*\.\. \w', s) else None
        out.append(('text', s, {}))
        i += 1
    return out


def scan_gallery(text):
    """sphinx-gallery形式の .py を読む"""
    text += '\n'
    m = re.match(r'\s*r?"""(.*?)"""[^\n]*\n', text, re.S)
    out = scan_rst(m[1])
    buf, mode = [], 'code'
    def flush():
        t = '\n'.join(buf).strip('\n')
        if t.strip():
            out.extend([('cell', t, {})] if mode == 'code' else scan_rst('\n' + t + '\n'))
        buf.clear()
    for s in text[m.end():].split('\n'):
        if re.match(r'# %%|#{20,}', s):
            flush(); mode = 'text'; continue
        if mode == 'text' and not s.startswith('#'):
            flush(); mode = 'code'
        if mode == 'code' and s.startswith('# sphinx_gallery'):
            continue
        buf.append(re.sub(r'^# ?', '', s) if mode == 'text' else s)
    flush()
    return out


def scan_nb(text):
    """Jupyterノートブックを読む。nbsphinx が隠すセルは実行だけする"""
    out = []
    for c in json.loads(text)['cells']:
        s = ''.join(c['source'])
        if c['cell_type'] != 'code':
            out.append(('text', s, {}))
        elif s.strip():
            out.append(('hidden' if c['metadata'].get('nbsphinx') == 'hidden' else 'ipython', s, {'opts': ''}))
    return out


def scan(lib, page):
    p = SRC / LIBS[lib]['repo'] / pages(lib)[page]['src']
    t = p.read_text(encoding='utf-8')
    return {'.py': scan_gallery, '.ipynb': scan_nb}.get(p.suffix, scan_rst)(t)


# ---------------------------------------------------------------- 実行

class Runner:
    def __init__(self, lib, page):
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        self.plt, self.ns, self.n, self.fig, self.page = plt, {'__name__': '__main__'}, 0, 0, page
        self.img = ROOT / 'docs' / lib / 'img'
        self.img.mkdir(parents=True, exist_ok=True)
        self.alt = pages(lib)[page].get('title', page)
        plt.close('all')
        matplotlib.rcdefaults()
        matplotlib.use('Agg')
        import numpy
        numpy.random.seed(19680801)   # 種を決めていない例でも、毎回同じ図にする
        plt.show = lambda *a, **k: None
        if lib == 'pandas':  # 原文の conf.py と同じ表示設定
            import tzdata
            os.environ.setdefault('TZDIR', str(Path(tzdata.__file__).parent / 'zoneinfo'))   # WindowsでORCを書くため
            os.chdir(SRC / LIBS[lib]['repo'] / 'doc')   # data/titanic.csv などを原文と同じパスで読む
            exec('import numpy as np, pandas as pd\nnp.random.seed(123456)\n'
                 'np.set_printoptions(precision=4, suppress=True)\npd.options.display.max_rows = 15', self.ns)
        src = SRC / LIBS[lib]['repo'] / pages(lib)[page]['src']
        self.nb = src.suffix == '.ipynb'
        if self.nb:
            self.as_notebook(src.parent)
        elif lib == 'matplotlib':
            os.chdir(src.parent)   # 画像などを原文と同じ相対パスで読む
            import matplotlib.font_manager as fm   # 簡体字のフォントの例のため。手元にあるフォントで代える
            if 'Noto Sans TC' not in fm.get_font_names() and 'Microsoft YaHei' in fm.get_font_names():
                fm.fontManager.ttflist.append(fm.FontEntry(fname=str(fm.findfont('Microsoft YaHei')), name='Noto Sans TC', style='normal', variant='normal', weight=400, stretch='normal', size='scalable'))

    def as_notebook(self, folder):
        """原文のフォルダを写した一時フォルダで動かし、毎回同じ結果になるよう乱数とIDを固定する"""
        import numpy as np
        import pandas.io.formats.style_render as render
        d = tempfile.mkdtemp()
        if (folder / 'templates').exists():
            shutil.copytree(folder / 'templates', Path(d, 'templates'))
        os.chdir(d)
        rng, ids = np.random.default_rng, itertools.count(1)
        np.random.default_rng = lambda seed=9: rng(seed)
        render.uuid4 = lambda: uuid.UUID(hashlib.md5(str(next(ids)).encode()).hexdigest())

    def save(self, fig):
        self.fig += 1
        name = f'{self.page}-{self.fig:02d}.png'
        fig.savefig(self.img / name, dpi=110)
        return f'![{self.alt}：図{self.fig}](./img/{name})'

    def figures(self):
        r = [self.save(self.plt.figure(k)) for k in self.plt.get_fignums()]
        self.plt.close('all')
        return r

    def cell(self, code):
        """Matplotlib：セル全体を実行し、開いている図を保存する"""
        old = {id(v) for v in self.ns.values()}
        with contextlib.redirect_stdout(io.StringIO()) as o, warnings.catch_warnings():
            warnings.simplefilter('ignore')
            exec(compile(code, self.page, 'exec'), self.ns)
        out = [['in', code]]
        from matplotlib.animation import Animation
        for a in [v for v in self.ns.values() if isinstance(v, Animation) and id(v) not in old]:
            self.fig += 1
            name = f'{self.page}-{self.fig:02d}.webp'
            a.save(self.img / name, writer='pillow', fps=1000 / a._interval, dpi=100)
            self.plt.close(a._fig)
            return self.notebook(out) + [f'![{self.alt}：アニメーション](./img/{name})']
        if o.getvalue().strip():
            out.append(['out', o.getvalue()])
        return self.notebook(out) + self.figures()

    def ipython(self, code, ok=False, hidden=False):
        """pandas：文ごとに実行し、IPythonと同じ区切りで出力を挟む"""
        code = code.replace('\xa0', ' ')   # 原文に混ざった改行しない空白
        if PROMPT.search(code):
            code = '\n'.join(t for k, t in session(code) if k == 'in')
        if code.lstrip().startswith('%%cython'):
            cython_magic(code.lstrip().split('\n', 1)[1], self.ns)
            return self.notebook([['in', code]])
        src = code.split('\n')
        saves = {i for i, s in enumerate(src) if s.strip().startswith('@savefig')}
        clean = textwrap.dedent('\n'.join('' if i in saves else s for i, s in enumerate(src)))
        clean = re.sub(r'\A((?:[ \t]*\n)*)[ \t]+(?=\S)', r'\1', clean)   # 1行目だけの字下げはIPythonと同じく無視する
        lines, out, start = clean.split('\n'), [], 0
        began = (time.perf_counter(), time.process_time()) if lines[0].strip() == '%%time' else None
        clean = re.sub(r'\A%%time[ \t]*$', '', clean, flags=re.M)
        clean = re.sub(r'(?m)^%timeit (.+)$', lambda m: f'_timeit_({m[1]!r})', clean)   # 表示は lines の原文のまま
        clean = re.sub(r'(?m)^%prun (.+)$', lambda m: f'_prun_({m[1]!r})', clean)
        clean = re.sub(r'(?m)^%load_ext .+$', 'pass', clean)
        self.ns['_prun_'] = lambda s: prun_magic(s, self.ns)
        self.ns['_timeit_'] = lambda s: timeit_magic(s, self.ns)
        body = ast.parse(clean).body
        for node in body:
            seg = '\n'.join(lines[start:node.end_lineno]).strip('\n')
            want = any(start <= i < node.end_lineno for i in saves)
            start = node.end_lineno
            res, o = None, io.StringIO()
            with contextlib.redirect_stdout(o), warnings.catch_warnings(record=True) as warned:
                warnings.simplefilter('always')
                try:
                    one = ast.get_source_segment(clean, node)
                    if isinstance(node, ast.Expr):
                        res = eval(compile(one, '<input>', 'eval'), self.ns)
                    else:
                        exec(compile(one, '<input>', 'exec'), self.ns)
                except Exception as e:
                    if not ok:
                        raise
                    print('Traceback (most recent call last):\n  ...\n'
                          + ''.join(traceback.format_exception_only(e)).strip())
            for w in warned:   # 本文で説明している警告だけを見せる
                if w.category.__name__ == 'ChainedAssignmentError':
                    print(f'ChainedAssignmentError: {str(w.message).strip()}', file=o)
            if hidden:
                continue
            out.append(['in', seg])
            quiet = lines[node.end_lineno - 1].rstrip().endswith(';')
            if self.nb:   # ノートブックは最後の式だけを表示する。ウィジェットは静的なページでは動かない
                res = res if node is body[-1] else None
                o = io.StringIO() if isinstance(node, ast.FunctionDef) else o
                if type(res).__name__ != 'DataFrame' and hasattr(res, '_repr_html_'):
                    out.append(['html', res._repr_html_()])
                    continue
            shown = o.getvalue().rstrip() + (repr(res) if res is not None and not quiet else '')
            if shown:
                out.append(['out', shown])
            if want:
                out.append(['fig', self.save(self.plt.gcf())])
                self.plt.close('all')
        if began:
            wall, cpu = time.perf_counter() - began[0], time.process_time() - began[1]
            out.append(['out', f'CPU times: total: {cpu:.3g} s\nWall time: {wall:.3g} s'])
        return self.notebook(out)

    def notebook(self, out):
        """('in' / 'out' / 'fig', 本体) の列を、ノートブックと同じ In [n] / Out[n] の枠にする"""
        cells = []
        for k, t in out:
            if k == 'in' and cells and cells[-1][0] == 'in':   # 出力のない文は次の文とまとめる
                cells[-1][1] += '\n' + t
            else:
                cells.append([k, t])
        r = []
        for k, t in cells:
            if k == 'in':
                self.n += 1
                r.append(fence(t, 'python', f'In [{self.n}]'))
            elif k == 'html':
                r.append(f'<HtmlOutput title="Out[{self.n}]" html={{{json.dumps(t, ensure_ascii=False)}}} />')
            else:
                r.append(t if k == 'fig' else fence(t, 'text', f'Out[{self.n}]'))
        return r

    def doctest(self, code):
        """>>> 付きのコードを、入力と原文の出力に分ける"""
        out = []
        for e in doctest.DocTestParser().parse(re.sub(r'(?m)^(\s*\.\.\.)(?=\S)', r'\1 ', code) + '\n'):
            if isinstance(e, str):
                gap = len(e) - len(e.lstrip('\n'))
                if e.strip():   # >>> のない行（%matplotlib inline やコメント）
                    out.append(['in', '\n' + e.strip('\n') + '\n'])
                elif gap and out and out[-1][0] == 'in':
                    out[-1][1] += '\n'
                continue
            src = re.sub(r'(?m)[ \t]*#\s*doctest:.*$', '', e.source).rstrip()
            if src:
                out.append(['in', src])
            if e.want.strip():
                w = re.sub(r'(?m)^<BLANKLINE>$', '', e.want)
                out.append(['out', re.sub(r'[ \t]*#\s*doctest:.*', '', textwrap.dedent(w))])
        return self.notebook(out)

    def plot(self, code, opts=''):
        """.. plot:: を実行する。NumPyはdoctest形式、Matplotlibはふつうのコード"""
        if '>>>' not in code:
            self.ns = {'__name__': '__main__', 'np': __import__('numpy'), 'plt': self.plt}
            r = self.cell(code)
            return r if ':include-source:' in opts else r[1:]
        py = ''.join(e.source for e in doctest.DocTestParser().get_examples(code + '\n'))
        self.plt.close('all')
        exec(compile(py, self.page, 'exec'), self.ns)
        return self.doctest(code) + self.figures()

    def plot_file(self, name):
        """NumPy：.. plot:: に渡されたファイルを実行する。コードは直前の本文にあるので、図だけを返す"""
        f = SRC / LIBS['numpy']['repo'] / 'doc/source' / name
        self.plt.close('all')
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            exec(compile(f.read_text(encoding='utf-8'), name, 'exec'), {})
        return self.figures()


def timeit_magic(code, ns):
    """IPythonの %timeit と同じ形で結果を表示する"""
    opt = dict(re.findall(r'-([rn]) ?(\d+) ', code))
    code = re.sub(r'^(-[rn] ?\d+ )+', '', code)
    t = timeit.Timer(code, globals=ns)
    n, runs = int(opt.get('n', 0)) or t.autorange()[0], int(opt.get('r', 7))
    v = [s / n for s in t.repeat(runs, n)]
    def unit(s):
        for k, u in ((1, 's'), (1e-3, 'ms'), (1e-6, 'us'), (1e-9, 'ns')):
            if s >= k or u == 'ns':
                return f'{s / k:.3g} {u}'
    print(f'{unit(statistics.mean(v))} +- {unit(statistics.pstdev(v))} per loop '
          f'(mean +- std. dev. of {runs} run{"s" * (runs > 1)}, {n:,} loop{"s" * (n > 1)} each)')


def prun_magic(code, ns):
    """IPythonの %prun -l N と同じ形で、時間のかかった順に表示する"""
    n, code = re.match(r'-l (\d+) (.+)', code).groups()
    p = cProfile.Profile()
    p.runctx(code, ns, ns)
    pstats.Stats(p, stream=sys.stdout).strip_dirs().sort_stats('time').print_stats(int(n))


def cython_magic(code, ns):
    """%%cython のセルをコンパイルし、公開された名前を取り込む"""
    import numpy
    from Cython.Build import cythonize
    from setuptools import Distribution, Extension
    d = Path(tempfile.mkdtemp())
    name = f'_cython_{d.name}'
    (d / f'{name}.pyx').write_text(code, encoding='utf-8')
    with contextlib.chdir(d):
        ext = cythonize([Extension(name, [f'{name}.pyx'], include_dirs=[numpy.get_include()])], quiet=True, language_level=3)
        cmd = Distribution({'ext_modules': ext}).get_command_obj('build_ext')
        cmd.inplace = True
        cmd.ensure_finalized()
        cmd.run()
    spec = importlib.util.spec_from_file_location(name, next(d.glob('*.pyd'), None) or next(d.glob('*.so')))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ns.update({k: v for k, v in vars(mod).items() if not k.startswith('_')})


PROMPT = re.compile(r'(?m)^[ \t]*In \[\d+\]: ?')


def session(code):
    """原文に In [n]: / Out[n]: のまま書かれたものを ('in' / 'out', 本体) の列に分ける"""
    out, kind = [], ''
    for s in textwrap.dedent(code).split('\n'):
        if m := re.match(r'\s*In \[\d+\]: ?', s):
            kind = 'in'
            out.append(['in', s[m.end():]])
        elif m := re.match(r'\s*\.{3,}: ?', s):
            if out:
                out[-1][1] += '\n' + s[m.end():]
        elif m := re.match(r'\s*Out ?\[\d+\]: ?', s):
            kind = 'out'
            out.append(['out', s[m.end():]])
        elif kind and s.startswith('# '):   # 入力の前に置かれたコメント
            kind = 'in'
            out.append(['in', s])
        elif kind == 'in' and s.strip():
            if out[-1][1].startswith('%%'):   # セル全体に効くマジックは、続きの行もコード
                out[-1][1] += '\n' + s
            else:
                kind = 'out'
                out.append(['out', s])
        elif out:
            out[-1][1] += '\n' + s
    return [[k, b.strip('\n')] for k, b in out if b.strip()]


def fence(t, lang, title=''):
    t = '\n'.join(s.rstrip() for s in t.strip('\n').split('\n'))
    f = '```' if '```' not in t else '````'
    return f'{f}{lang}' + (f' title="{title}"' if title else '') + f'\n{t}\n{f}'


def doc(code):
    code = re.sub(r'(?m)^<BLANKLINE>$', '', code)
    code = re.sub(r'\s*#\s*doctest:.*', '', code)
    return fence(re.sub(r'(?m)^>>>\s*$\n', '', code), 'python')


def check_doctests(page, blocks):
    """実行結果が原文の出力と違うものを知らせる（訳注の要否を判断するため）"""
    text = '\n\n'.join(b for k, b, _ in blocks if k in ('doctest', 'setup')) + '\n'
    if '>>>' not in text:
        return
    t = doctest.DocTestParser().get_doctest(text, {}, page, page, 0)
    exec('import numpy as np, sys', t.globs)
    class Loose(doctest.OutputChecker):
        def check_output(self, want, got, flags):
            return 'may vary' in want or super().check_output(want, got, flags)
    r = doctest.DocTestRunner(Loose(), optionflags=doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE
                              | doctest.IGNORE_EXCEPTION_DETAIL)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d, contextlib.chdir(d):   # 例の中で保存するファイルを残さない
        r.run(t, clear_globs=False)
    print(f'  doctest: {r.tries}件中 {r.failures}件が不一致')


# ---------------------------------------------------------------- 訳文の組み立て

@functools.cache
def inventory():
    """Matplotlib公式の索引 → ({API名: URL}, {ラベル: URL})"""
    d = (HERE / 'matplotlib.inv').read_bytes()
    apis, labels = {}, {}
    for s in zlib.decompress(d.split(b'\n', 4)[4]).decode().split('\n'):
        if m := re.match(r'(.+?) (\S+:\S+) -?\d+ (\S*) ', s):
            u = LIBS['matplotlib']['base'] + (m[3][:-1] + m[1] if m[3].endswith('$') else m[3])
            if m[2].startswith('py:'):
                apis[m[1]] = u
            elif m[2] == 'std:label':
                labels[re.sub(r'[^a-z0-9]+', '-', m[1].lower()).strip('-')] = u
    return apis, labels


@functools.cache
def inv_api(n):
    """完全な名前か、末尾の名前（Figure.add_axes など）からURLを引く"""
    a = inventory()[0]
    for x in (f'matplotlib.{n}', f'mpl_toolkits.{n}', n):
        if x in a:
            return a[x]
    hit = [x for x in a if x.endswith('.' + n)]
    if len(hit) > 1 and '.' not in n or len({x.count('.') for x in hit}) == 1 and len(hit) > 1:
        print(f'  候補が複数あるAPI: {n} {hit[:4]}')
    return a[min(hit, key=lambda x: (x.count('.'), len(x)))] if hit else None


@functools.cache
def label_pages(lib):
    """原文のラベル → それを含むページ"""
    out = {}
    for pid, x in pages(lib).items():
        t = (SRC / LIBS[lib]['repo'] / x['src']).read_text(encoding='utf-8')
        for m in re.findall(r'(?m)^(?:# )?\.\. _([^:`]+):\s*$', t):
            out[re.sub(r'[^a-z0-9]+', '-', m.lower()).strip('-')] = pid
    return out


def ref(lib, m):
    """ref:ラベル を、訳があればサイト内へ、なければ公式の節へのリンクにする"""
    k = re.sub(r'[^a-z0-9]+', '-', m[1].lower()).strip('-')
    pid = label_pages(lib).get(k)
    if pid in translated(lib) and (h := anchors(lib, pid).get(k)) is not None:
        return f'](./{pid}.mdx' + (f'#{h}' if h else '') + ')'
    if k not in inventory()[1]:
        print(f'  索引にないラベル: {m[1]}')
        return f']({LIBS[lib]["base"]})'
    return f']({inventory()[1][k]})'


def api(lib, name):
    """[[名前]] / [[名前|表示]] をAPIリファレンスへのリンクにする"""
    name, _, label = name.replace('\\|', '|').partition('|')   # 表の中では \| と書く
    n = name.rstrip('()')
    base = LIBS[lib]['base']
    if lib == 'pandas':
        n = LIBS[lib].get('alias', {}).get(n, n)
        if re.match(r'(DataFrame|Series)GroupBy\.', n):
            n = 'api.typing.' + n
        u = f'{base}reference/api/pandas.{n}.html'
    elif lib == 'numpy' and n.startswith('c:'):   # [[c:名前]] はC APIへのリンク（capi.json に名前とURLを書く）
        n, name = n[2:], name[2:]
        u = json.loads((HERE / 'capi.json').read_text(encoding='utf-8'))[n]
    elif lib == 'numpy':
        sub = 'reference/random/generated/' if n.startswith('random.') else 'reference/generated/'
        u = base + ('reference/constants.html#numpy.newaxis' if n == 'newaxis' else f'{sub}numpy.{n}.html')
    else:
        if n.startswith('rc:'):   # [[rc:名前]] は原文の :rc: と同じく、デフォルト値を添える
            import matplotlib
            k, d = n[3:], matplotlib.rcParamsDefault
            v = f'（デフォルト：`{d[k]!r}`）' if k in d and k != 'backend' else ''
            u = inventory()[1].get('rcparam-' + re.sub(r'[^a-z0-9]+', '-', k))
            if not u:
                print(f'  索引にないrcParams: {k}')
            return (f'[`rcParams["{k}"]`]({u})' if u else f'`rcParams["{k}"]`') + v
        if m := re.match(r'(math|symbols):(.+)', name):
            return mathtext(m[2]) if m[1] == 'math' else symbols(m[2])
        n = n.lstrip('~')
        if name.startswith('~'):
            name = name.rstrip('()').split('.')[-1] + name[len(name.rstrip('()')):]
        u = inv_api(n)
        if not u:
            print(f'  索引にないAPI: {n}')
            return f'`{label or name}`'
    return f'[`{label or name}`]({u})'


@functools.cache
def mathtext(s):
    """[[math:フォントセット:数式]] を、Matplotlibのmathtextで描いた画像にする"""
    import matplotlib
    from matplotlib.figure import Figure
    from matplotlib.mathtext import MathTextParser
    font, tex = s.split(':', 1)
    name = f'mathtext-{hashlib.md5(s.encode()).hexdigest()[:8]}.svg'
    with matplotlib.rc_context({'mathtext.fontset': font, 'svg.hashsalt': name}):
        w, h, d, *_ = MathTextParser('path').parse(f'${tex}$', dpi=72)
        size = 1.4
        fig = Figure(figsize=((w * size + 6) / 72, (h * size + 6) / 72))
        fig.text(3 / (w * size + 6), (d * size + 3) / (h * size + 6), f'${tex}$', fontsize=12 * size * 10 / 12)
        fig.savefig(ROOT / 'docs/matplotlib/img' / name, metadata={'Date': None})
    return f'![{re.sub(r"([\\\\{}_*|^`~<])", r"\\\1", tex)}](./img/{name})'


@functools.cache
def symbol_groups():
    """原文の記号表の拡張を、Sphinxなしで読み込む"""
    import types
    m = types.ModuleType('sphinx.util.docutils')
    m.SphinxDirective = object
    sys.modules |= {'sphinx': types.ModuleType('sphinx'), 'sphinx.util': types.ModuleType('sphinx.util'), 'sphinx.util.docutils': m}
    spec = importlib.util.spec_from_file_location('symbol_table', SRC / LIBS['matplotlib']['repo'] / 'doc/sphinxext/math_symbol_table.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = []
    mod.run(types.SimpleNamespace(insert_input=lambda lines, _: out.extend(lines)))
    groups = {}
    for s in out:
        if m := re.match(r'\*\*(.+)\*\*', s):
            now = groups.setdefault(m[1], [])
        elif m := re.match(r' +\.\. grid-item-card:: (.*)', s):
            shown = re.sub(r'^\\(?=.)', '', m[1])
        elif m := re.match(r' +``(.+)``', s):
            now.append((shown, m[1]))
    return groups


def symbols(group):
    """[[symbols:分類名]] を記号とコマンドの一覧にする"""
    return ('<div className="symbolGrid">'
            + ''.join(f'<div><span>{{{json.dumps(a, ensure_ascii=False)}}}</span><code>{{{json.dumps(c)}}}</code></div>' for a, c in symbol_groups()[group])
            + '</div>')


def gallery(path):
    """](gallery:分類/名前) を、原文のギャラリーの例を実行した最初の図にする"""
    import matplotlib, numpy
    import matplotlib.pyplot as plt
    name = f"gallery-{path.split('/')[-1]}.png"
    f = SRC / LIBS['matplotlib']['repo'] / 'galleries/examples' / f'{path}.py'
    dest = ROOT / 'docs/matplotlib/img' / name
    if not dest.exists():
        matplotlib.rcdefaults()
        matplotlib.use('Agg')
        plt.close('all')
        plt.show = lambda *a, **k: None
        numpy.random.seed(19680801)
        with contextlib.chdir(f.parent), warnings.catch_warnings(), contextlib.redirect_stdout(io.StringIO()):
            warnings.simplefilter('ignore')
            exec(compile(f.read_text(encoding='utf-8'), str(f), 'exec'), {'__name__': '__main__'})
        plt.figure(plt.get_fignums()[0]).savefig(dest, dpi=110)
        plt.close('all')
        matplotlib.rcdefaults()
    return f'](./img/{name})'


@functools.cache
def anchors(lib, page):
    """原文のラベル → 訳文の見出しID。見出しの順番で対応させる"""
    src = SRC / LIBS[lib]['repo'] / pages(lib)[page]['src']
    text = src.read_text(encoding='utf-8')
    if src.suffix == '.ipynb':   # nbsphinx は見出しの空白を - に替えたものを錨にする
        text = re.sub(r'(?ms)^```.*?^```', '', '\n'.join(b for k, b, _ in scan_nb(text) if k == 'text'))
        text = '\n'.join(f".. _{h.strip().replace(' ', '-')}:\n\n{h}\n====\n" for h in re.findall(r'(?m)^#{1,6} (.+)$', text))
    lines = ['' if re.fullmatch(r'r?"""|#|\.\.\.', s) else s for s in text.split('\n')]   # .py の """ やdoctestの ... を見出しの下線と間違えない
    md = (HERE / 'pages' / lib / f'{page}.md').read_text(encoding='utf-8')
    md = re.sub(r'(?ms)^```.*?^```', '', md)
    ids = [re.search(r'\{#([^}]+)\}', h) for h in re.findall(r'(?m)^#{1,6} .+$', md)]
    ids = [i[1] if i else '' for i in ids]
    out, wait, n = {}, [], -1
    for i, s in enumerate(lines):
        if m := re.match(r'(?:# )?\.\. _([^:`]+):\s*$', s):
            wait.append(re.sub(r'[^a-z0-9]+', '-', m[1].lower()).strip('-'))
        elif re.match(r'(?:# )? ?\S', s) and i + 1 < len(lines) and re.match(r'(?:# )?([=\-~^*#"\'`+.:])\1{2,}\s*$', lines[i + 1]) \
                and not re.match(r'(?:# )?([=\-~^*#"\'`+.:])\1{2,}\s*$', s):
            n += 1
            out |= {w: n for w in wait}
            wait = []
        elif s.strip() and wait and not re.match(r'(?:# )?([=\-~^*#"\'`+.:])\1{2,}\s*$', s) and not s.startswith(('..', '{{')):
            out |= {w: max(n, 0) for w in wait}   # 段落に付いたラベルは、その段落のある節へ
            wait = []
    if n + 1 != len(ids):
        print(f'  見出しの数が違う: {page} 原文{n + 1} 訳文{len(ids)}')
        return {}
    named = {i: i for i in re.findall(r'<Anchor id="([^"]+)"', md)}
    return {k: ids[v] for k, v in out.items()} | named


def link(lib, m):
    """doc:パス#錨 を、訳があればサイト内へ、なければ原文へのリンクにする"""
    path, _, frag = m[1].partition('#')
    for pid, x in pages(lib).items():
        if x['url'] == path and pid in translated(lib):
            h = anchors(lib, pid).get(frag) if frag else ''
            if h is None:
                print(f'  節が決まらないリンク: {m[1]}')
            return f'](./{pid}.mdx' + (f'#{h}' if h else '') + ')'
    frag = f'#{frag}' if frag else ''
    return f']({LIBS[lib]["base"]}{path}{frag})'


def build(lib, page):
    print(f'{lib}/{page}')
    x, conf = pages(lib)[page], LIBS[lib]
    blocks = scan(lib, page)
    run, codes, raw = Runner(lib, page), [], {}
    for k, b, o in blocks:
        if k in ('text', 'setup'):
            continue
        if k == 'hidden':
            run.ipython(b, ok=':okexcept:' in o['opts'], hidden=True)
            continue
        if k == 'ipython':
            codes.append(run.ipython(b, ok=':okexcept:' in o['opts']))
        elif k == 'cell':
            codes.append(run.cell(b))
        elif k == 'plot':
            codes.append(run.plot_file(o['lang']) if o['lang'].endswith('.py') else run.plot(b, o.get('opts', '')))
        elif k == 'doctest':
            codes.append(run.doctest(b)); raw[len(codes)] = doc(b)
        elif PROMPT.search(b):
            codes.append(run.notebook(session(b)))
        elif re.search(r'(?m)^>>> ', b):
            codes.append(run.doctest(b))
        else:
            lang = {'ipython': 'python', '': 'text', 'console': 'bash', 'shell': 'bash'}.get(o.get('lang', ''), o.get('lang'))
            codes.append([fence(b, 'python' if lang == 'text' and re.search(r'^\w+(, \w+)* = |\w\(', b, re.M)
                                and '<TAB>' not in b else lang)])
    if lib == 'numpy':
        check_doctests(page, blocks)
    text = (HERE / 'pages' / lib / f'{page}.md').read_text(encoding='utf-8')
    title, text = re.match(r'# (.+)\n', text)[1], text.split('\n', 1)[1].strip()
    used = [int(n) for n in re.findall(r'^[ \t]*@@(\d+)(?::raw)?@@[ \t]*$', text, re.M)]
    if used != list(range(1, len(codes) + 1)):
        raise SystemExit(f'コードの番号が合いません：原文は1〜{len(codes)}、訳文は{used}')
    text = re.sub(r'^([ \t]*)@@(\d+):raw@@[ \t]*$', lambda m: textwrap.indent(raw[int(m[2])], m[1]), text, flags=re.M)   # >>> の書き方を説明する箇所用
    text = re.sub(r'^([ \t]*)@@(\d+)@@[ \t]*$', lambda m: textwrap.indent('\n\n'.join(codes[int(m[2]) - 1]), m[1]), text, flags=re.M)
    text = re.sub(r'(?m)^@@include:(.+)@@$', lambda m: fence((SRC / conf['repo'] / m[1]).read_text(encoding='utf-8').rstrip(), 'text'), text)
    text = expand(lib, text)
    url = conf['base'] + x['url']
    head = (f'---\ntitle: {json.dumps(title, ensure_ascii=False)}\n---\n\n'
            f'{{/* tools/pydocs で生成。直すときは tools/pydocs/pages/{lib}/{page}.md を編集する */}}\n\n'
            f'<SourceLinks source="{url}" />\n\n')
    (ROOT / 'docs' / lib / f'{page}.mdx').write_text(head + text + '\n', encoding='utf-8', newline='\n')


def expand(lib, text):
    parts = re.split(r'(```.*?\n[ \t]*```)', text, flags=re.S)   # コードの中は置き換えない
    for i in range(0, len(parts), 2):
        s = re.sub(r'\[\[([^\]]+)\]\]', lambda m: api(lib, m[1]), parts[i])
        s = re.sub(r'\]\(gallery:([^)]+)\)', lambda m: gallery(m[1]), s)
        s = re.sub(r'\]\(doc:([^)]+)\)', lambda m: link(lib, m), s)
        s = re.sub(r'\]\(ref:([^)]+)\)', lambda m: ref(lib, m), s)
        parts[i] = re.sub(r'(?m)^(#{2,5} .+?) \{#([\w.-]+)\}$', r'\1 {/* #\2 */}', s)
    return ''.join(parts)


def relink(lib):
    """生成済みのページにある、あとから訳したページへの公式リンクを、コードを実行し直さずにサイト内へ向ける"""
    urls = {LIBS[lib]['base'] + pages(lib)[p]['url']: p for p in translated(lib)}
    def to(m):
        pid, frag = urls.get(m[1]), m[2] or ''
        h = anchors(lib, pid).get(re.sub(r'[^a-z0-9]+', '-', frag.lower()).strip('-')) if pid and frag else ''
        return m[0] if not pid or h is None else f'](./{pid}.mdx' + (f'#{h}' if h else '') + ')'
    for p in sorted(translated(lib)):
        f = ROOT / 'docs' / lib / f'{p}.mdx'
        old = f.read_text(encoding='utf-8')
        parts = re.split(r'(```.*?\n[ \t]*```)', old, flags=re.S)   # コードの中は置き換えない
        for i in range(0, len(parts), 2):
            parts[i] = re.sub(r'\]\((https?://[^)#\s]+)(?:#([^)\s]*))?\)', to, parts[i])
        if (new := ''.join(parts)) != old:
            print(f'{lib}/{p}')
            f.write_text(new, encoding='utf-8', newline='\n')


def index(lib):
    p = HERE / 'pages' / lib / 'index.md'
    lic = (ROOT / 'licenses' / f'{lib}.txt').read_text(encoding='utf-8').strip()
    done, total = len(translated(lib)), len(pages(lib))
    t = expand(lib, p.read_text(encoding='utf-8').replace('@@DONE@@', str(done)).replace('@@TOTAL@@', str(total)))
    (ROOT / 'docs' / lib).mkdir(parents=True, exist_ok=True)
    (ROOT / 'docs' / lib / 'index.mdx').write_text(t.replace('@@LICENSE@@', lic), encoding='utf-8', newline='\n')


def sidebar(lib):
    done = translated(lib)
    def item(x):
        if 'items' in x:
            return {'type': 'category', 'label': x['label'], 'items': [item(y) for y in x['items']]}
        if x['id'] in done:
            return f'{lib}/{x["id"]}'
        return {'type': 'link', 'label': x['title'] + '（英語）', 'href': LIBS[lib]['base'] + x['url']}
    s = [f'{lib}/index'] + [item(x) for x in LIBS[lib]['toc']]
    (ROOT / f'sidebars.{lib}.json').write_text(json.dumps(s, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def main(a):
    if a[:1] == ['source'] and len(a) == 3:
        n = 0
        for k, b, _ in scan(a[1], a[2]):
            if k == 'text':
                print(b)
            elif k not in ('hidden', 'setup'):
                n += 1
                print(f'@@{n}@@   <<{k}>>\n' + textwrap.indent(b, '    | '))
    elif a[:1] == ['build']:
        for lib in LIBS:
            index(lib)
            for p in sorted(translated(lib)):
                if len(a) == 1 or a[1] == f'{lib}/{p}':
                    build(lib, p)
            sidebar(lib)
    elif a == ['relink']:
        for lib in LIBS:
            relink(lib)
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
