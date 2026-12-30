# LaTeXによるテキストの描画

Matplotlibは、LaTeXを使ってテキストを描画できます。rcParamsに`text.usetex : True`を設定するか、個々の[[Text]]オブジェクトの`usetex`プロパティをTrueに設定すると有効になります。LaTeXによるテキスト処理は、Matplotlibのとても高機能な[mathtext](ref:mathtext)より遅くなりますが、さまざまなLaTeXパッケージ（フォントパッケージ、数式パッケージなど）を使えるため、より柔軟です。特に、図の中で本文の文書と同じフォントを使うようにすると、目を見張るような結果が得られます。

MatplotlibのLaTeXサポートには、動作する[LaTeX](http://www.tug.org)のインストールが必要です。\*Aggバックエンドには、さらに[dvipng](http://www.nongnu.org/dvipng/)が必要です。PSバックエンドには、さらに[PSfrag](https://ctan.org/pkg/psfrag)、[dvips](https://tug.org/texinfohtml/dvips.html)、[Ghostscript](https://ghostscript.com/)が必要です。PDFバックエンドとSVGバックエンドでは、LuaTeXがあれば、後処理の一部を高速化するために使われます。ただし、TeX文字列そのものの解析には使われません（サポートしているのはLaTeXだけです）。これらの外部の依存関係の実行ファイルは、すべて[PATH](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-PATH)上になければなりません。

サポートしているフォントファミリーは、（[PSNFSS](http://www.ctan.org/tex-archive/macros/latex/required/psnfss/psnfss2e.pdf)スキームで定義された）少数のものだけです。次の表に、対応するLaTeXのフォント選択コマンドと、自動的に使われるLaTeXパッケージを示します。

| 総称ファミリー | フォント |
| --- | --- |
| serif（`\rmfamily`） | Computer Modern Roman、Palatino（`mathpazo`）、Times（`mathptmx`）、Bookman（`bookman`）、New Century Schoolbook（`newcent`）、Charter（`charter`） |
| sans-serif（`\sffamily`） | Computer Modern Serif、Helvetica（`helvet`）、Avant Garde（`avant`） |
| cursive（`\rmfamily`） | Zapf Chancery（`chancery`） |
| monospace（`\ttfamily`） | Computer Modern Typewriter、Courier（`courier`） |

デフォルトのフォントファミリー（LaTeXパッケージの読み込みが不要なもの）は、Computer Modernです。ほかのファミリーはすべてAdobeのフォントです。TimesとPalatinoにはそれぞれ専用の数式フォントが付属していますが、ほかのAdobeのセリフフォントではComputer Modernの数式フォントを使います。

LaTeXを有効にしてフォントを選ぶには、たとえば次のようにします。

@@1@@

同じことを、[matplotlibrc](ref:customizing)に次のように設定することでも行えます。

@@2@@

代わりに、`font.family`を総称ファミリー名のいずれかに設定してから、対応する総称ファミリーを設定することもできます。たとえば次のようにします。

@@3@@

（Matplotlib 3.5までは、この方法を使う必要がありました。）

標準的な例である[TeXのデモ](doc:gallery/text_labels_and_annotations/tex_demo.html)を次に示します。

![LaTeXで描画した、数式を含むタイトルと軸ラベルの付いた図](./img/gallery-tex_demo.png)

ディスプレイ数式モード（`$$ e=mc^2 $$`）はサポートしていませんが、上のデモのように`\displaystyle`コマンドを追加すると、同じ結果が得られることに注意してください。

非ASCII文字（上のyラベルの度の記号など）は、[inputenc](https://ctan.org/pkg/inputenc)がサポートする範囲でサポートします。

:::note
usetexを使わない場合と一貫させるために、Matplotlibは改行を特別に扱い、1つの改行が行の区切りになるようにしています（標準のLaTeXのように空白とは解釈しません）。

Matplotlibは[underscore](https://ctan.org/pkg/underscore)パッケージを使い、テキストモードでアンダースコア（`_`）が「そのまま」出力されるようにしています（標準のLaTeXのようにエラーにはなりません）。数式モードでは、アンダースコアは引き続き下付き文字を表します。
:::

:::note
次のような一部の文字は、TeXでは特別なエスケープが必要です。

@@4@@

そのため、これらの文字の動作は[[rc:text.usetex]]によって変わります。上で述べたように、アンダースコア（`_`）は、数式モードの外ではエスケープする必要がありません。
:::

:::note
LaTeXは、（`rcParams["font.family"] = "sans-serif"`の場合でも）数式には常にデフォルトでセリフフォントを使います。必要なら、`rcParams["text.latex.preamble"]`に`\usepackage{sfmath}`を追加すると、LaTeXがサンセリフの数式を出力するようになります。
:::

## PostScriptのオプション {#postscript-options}

新しいLaTeX文書に埋め込めるカプセル化PostScript（EPS）ファイルを生成するために、Matplotlibはデフォルトで出力を蒸留（distill）します。これにより、LaTeXが使うPostScript演算子のうち、EPSファイルでは許されないものが取り除かれます。この段階の結果は、一部の利用者には受け入れられないものかもしれません。テキストが粗くラスター化されてビットマップに変換され、標準のPostScriptのように拡大縮小できず、テキストを検索することもできないからです。回避策の1つは、rcの設定で[[rc:ps.distiller.res]]をより大きな値（たとえば6000）に設定することです。ファイルは大きくなりますが、見た目が良くなり、ある程度拡大縮小できるようになるかもしれません。より良い回避策は、[[rc:ps.usedistiller]]を`xpdf`に変更することです。これには[Poppler](https://poppler.freedesktop.org/)または[Xpdf](http://www.xpdfreader.com/)が必要です。この方法ではテキストをラスター化せずにPostScriptを生成するので、適切に拡大縮小でき、Adobe Illustratorで編集でき、pdf文書の中でテキストを検索できます。

## トラブルシューティング {#troubleshooting}

- `.matplotlib/tex.cache`ディレクトリを削除してみてください。`.matplotlib`の場所が分からない場合は、[Matplotlibの設定ディレクトリの場所](ref:locating-matplotlib-config-dir)を参照してください。

- LaTeX、dvipng、Ghostscriptがそれぞれ動作していて、[PATH](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-PATH)上にあることを確認してください。（特にWindowsでは）実行ファイルのあるディレクトリを含むように、環境変数[PATH](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-PATH)を変更する必要があるかもしれません。詳しくは[環境変数](ref:environment-variables)と[Windowsでの環境変数の設定](ref:setting-windows-environment-variables)を参照してください。

- やろうとしていることがLaTeX文書で可能であること、LaTeXの構文が正しいこと、意図しないエスケープシーケンスを避けるために必要なら生の文字列を使っていることを確認してください。

- [[rc:text.latex.preamble]]は公式にはサポートしていません。このオプションは柔軟性が高い分、問題を起こす可能性もたくさんあります。問題を報告する前に、このオプションを無効にしてください。

- MiKTeXをComputer Modernフォントと使っていて、\*AggやPNGの結果がおかしい場合は、MiKTeXのOptionsを開いて、フォーマットファイルを更新してください。

- type1cmなど、必要なLaTeXパッケージの一部は、最小構成のTeXのインストールには入っていないことがあります。必要なパッケージは[TeXの依存関係](ref:tex-dependencies)に一覧があります。

- それでも助けが必要な場合は、[問題の報告](ref:reporting-problems)を参照してください。
