# NumPy / pandas / Matplotlib の翻訳

`docs/numpy`、`docs/pandas`、`docs/matplotlib`のページと`sidebars.*.json`は、ここから生成します。生成されたMDXは直接編集しません。

- `pages/<ライブラリ>/<ページ>.md`：訳文。文章だけを書き、コードは番号で取り込む
- `toc.json`：目次と、各ページの原文の場所
- `build.py`：原文のコードを実行し、出力と図を埋め込んだMDXを作る

## 準備

原文は、リポジトリの隣の`pydocs-src/`に置きます（場所は環境変数`PYDOCS_SRC`で変えられます）。

```bash
mkdir ../pydocs-src
git clone --depth 1 -b v2.5.5 https://github.com/numpy/numpy ../pydocs-src/numpy
git clone --depth 1 -b v3.1.2 https://github.com/pandas-dev/pandas ../pydocs-src/pandas
git clone --depth 1 -b v3.11.2 https://github.com/matplotlib/matplotlib ../pydocs-src/matplotlib
python -m venv .venv
.venv/bin/pip install -r tools/pydocs/requirements.txt   # Windowsは .venv\Scripts\pip
```

## 1ページ訳す

1. `python tools/pydocs/build.py source pandas dsintro`で原文を表示する。コードは`@@1@@`のような番号の行として出る
2. `pages/pandas/dsintro.md`に訳文を書く。1行目は`# ページの題名`。コードの位置には番号だけの行`@@1@@`を、1から順にすべて置く
3. `python tools/pydocs/build.py build pandas/dsintro`でMDX、図、目次を作る
4. `python tools/pydocs/build.py relink`で、ほかのページにあるこのページへの公式リンクをサイト内へ向ける
5. `npm run build`でリンク切れがないことを確かめる

## 訳文の書き方

| 書き方 | 意味 |
| --- | --- |
| `## 見出し {#id}` | 見出しとリンク先の名前。原文の英語の見出しから付ける |
| `[[DataFrame.head()]]` | APIリファレンスへのリンク。`[[DataFrame.plot\|plot()]]`で表示を変えられる。Matplotlibは`[[axes.Axes.plot\|plot]]`のようにモジュール名から書く |
| `[表示](doc:user_guide/io.html#io)` | 同じドキュメントの別ページへのリンク。訳があればサイト内へ、なければ原文へつながる |
| `[表示](ref:ラベル)` | 原文の`:ref:`のラベルへのリンク（Matplotlib）。`matplotlib.inv`（公式の索引）でラベルを探す |
| `[[~axes.Axes.plot]]` | 最後の名前だけを表示する（Matplotlib） |
| `[[rc:axes.grid]]` | rcParamsへのリンクに、デフォルト値を添える（Matplotlib） |
| `[[math:cm:\alpha]]`、`[[symbols:Lower-case Greek]]` | mathtextで描いた数式の画像、記号の一覧（Matplotlib） |
| `[表示](gallery:分類/名前)` | ギャラリーの例を実行した図。画像の`![]()`で使う（Matplotlib） |
| `[[c:PyArray_FromAny]]` | C APIへのリンク（NumPy）。名前とURLは`capi.json`に書く |
| `@@include:パス@@` | 原文のリポジトリにあるファイルの中身をそのまま載せる |
| `<Tabs>`、`<TabItem>` | 切り替え表示。原文の`tab-set`に使う |
| `:::note`、`:::info[関連項目]`、`:::note[訳注]` | 囲み。原文にない補足は必ず「訳注」にする |

- 数式はKaTeXで組む。文中は`$$x$$`、独立した式は`$$`だけの行で挟む
- 原文には`.rst`のほか、ギャラリー形式の`.py`とノートブック（`.ipynb`）がある。どれも同じ手順で訳せる
- セルで作ったアニメーションは`.webp`で保存する
- 原文が`.. image::`などで使う画像は、`docs/<ライブラリ>/img/`へ手でコピーする
- コードの中のコメントは訳さない
- `>>>`付きのコードは、`In [n]`と`Out[n]`のセルに分けて出す。`>>>`の書き方そのものを説明する箇所だけ、`@@2:raw@@`と書くと原文の形で出る
- 用語は既存のページに合わせる（インデックス指定、ブロードキャスト、形状、軸、目盛り、カラーマップなど）
