# pgfバックエンドによるXeLaTeX/LuaLaTeXでのテキストの描画

`pgf`バックエンドを使うと、Matplotlibは、pdflatex、xelatex、lualatexで処理できるpgfの描画コマンドとして図を書き出せます。XeLaTeXとLuaLaTeXは、Unicodeを完全にサポートしており、OpenType、AAT、Graphiteの高度な組版機能を利用して、オペレーティングシステムにインストールされている任意のフォントを使えます。`plt.savefig('figure.pgf')`で作ったPgfの図は、LaTeX文書に生のコマンドとして埋め込めます。図は、`plt.savefig('figure.pdf')`で直接コンパイルしてPDFに保存することもできます。それには、次のようにバックエンドを切り替えるか、

@@1@@

次のように`pgf`バックエンドの使用を明示的に要求するか、

@@2@@

次のように、pdf出力を処理するバックエンドとして登録します。

@@3@@

最後の方法では、通常の対話的なバックエンドを使い続けながら、グラフィカルユーザーインターフェイスから、xelatex、lualatex、pdflatexでコンパイルしたPDFファイルを保存できます。この場合、対話的な表示には引き続き標準の対話的なバックエンド（QtAggなど）が使われ、特に、関係するテキスト片のコンパイルにはlatexが使われることに注意してください。

Matplotlibのpgfサポートには、TikZ/PGFパッケージを含む最近の[LaTeX](http://www.tug.org)のインストール（[TeXLive](http://www.tug.org/texlive/)など）が必要です。XeLaTeXまたはLuaLaTeXがインストールされていることが望まれます。システムにpdftocairoまたはghostscriptがあれば、図をPNG画像として保存することもできます。すべてのアプリケーションの実行ファイルは、[PATH](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-PATH)上になければなりません。

pgfバックエンドの動作を制御する[[rcParams]]は次のとおりです。

| パラメータ | 説明 |
| --- | --- |
| pgf.preamble | LaTeXのプリアンブルに含める行 |
| pgf.rcfonts | fontspecパッケージを使って、rcパラメータからフォントを設定する |
| pgf.texsystem | 「xelatex」（デフォルト）、「lualatex」、「pdflatex」のいずれか |

:::note
TeXでは、次のような特殊文字が定義されています。

@@4@@

一般に、これらの文字は正しくエスケープしなければなりません。便利なように、一部の文字（_、^、%）は、数式環境の外では自動的にエスケープされます。ほかの文字は、実際のTeXの式でよく必要になるため、エスケープされません。ただし、次のような独自のプリアンブルを使って、これらを「通常の」文字（TeXでは「カテゴリーコード12」と呼ばれる）として扱うようにTeXを設定できます。

@@5@@
:::

## 複数ページのPDFファイル {#multi-page-pdf-files}

pgfバックエンドは、[[~backend_pgf.PdfPages]]を使った複数ページのpdfファイルもサポートしています。

@@6@@

## フォントの指定 {#font-specification}

テキスト要素の大きさを取得するときや、図をPDFにコンパイルするときに使うフォントは、通常、[[rcParams]]で定義します。[[rc:font.serif]]、[[rc:font.sans-serif]]、[[rc:font.monospace]]のリストを空にすると、LaTeXのデフォルトのComputer Modernフォントを使うこともできます。これらのフォントに入っているグリフはとても限られていることに注意してください。Computer Modernの書体を保ったまま、Unicodeをより広くサポートする必要がある場合は、*CMU Serif*、*CMU Sans Serif*などの[Computer Modern Unicode](https://sourceforge.net/projects/cm-unicode/)フォントのインストールを検討してください。

`.pgf`に保存すると、図のレイアウトにMatplotlibが使ったフォントの設定が、テキストファイルのヘッダーに書き込まれます。

@@7@@

## 独自のプリアンブル {#custom-preamble}

プリアンブルに独自のコマンドを追加すると、すべてをカスタマイズできます。たとえば`unicode-math`を使って数式のフォントを設定する場合や、追加のパッケージを読み込む場合は、[[rc:pgf.preamble]]を使います。また、rcパラメータで指定したフォントを使わずに、自分でフォントを設定したい場合は、必ず[[rc:pgf.rcfonts]]を無効にしてください。

@@8@@

## TeXシステムの選択 {#choosing-the-tex-system}

Matplotlibが使うTeXシステムは、[[rc:pgf.texsystem]]で選びます。指定できる値は、`'xelatex'`（デフォルト）、`'lualatex'`、`'pdflatex'`です。pdflatexを選んだ場合は、フォントとUnicodeの処理をプリアンブルで設定しなければならないことに注意してください。

@@9@@

## トラブルシューティング {#troubleshooting}

- LaTeXが動作していて、[PATH](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-PATH)上にあることを確認してください（ラスター出力には、pdftocairoまたはghostscriptも必要です）。（特にWindowsでは）実行ファイルのあるディレクトリを含むように、環境変数[PATH](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-PATH)を変更する必要があるかもしれません。詳しくは[環境変数](ref:environment-variables)と[Windowsでの環境変数の設定](ref:setting-windows-environment-variables)を参照してください。

- png画像に保存した図で、フォントの描画がとても悪くなることがあります。これは、pdftocairoツールが使えず、pdfからpngへの変換にghostscriptが使われた場合に起こります。

- やろうとしていることがLaTeX文書で可能であること、LaTeXの構文が正しいこと、意図しないエスケープシーケンスを避けるために必要なら生の文字列を使っていることを確認してください。

- [[rc:pgf.preamble]]は柔軟性が高い分、問題を起こす可能性もたくさんあります。問題が起きたときは、独自のプリアンブルを最小限にするか、無効にしてみてください。

- `unicode-math`環境の設定は、少し難しいことがあります。たとえば、TeXLiveディストリビューションには一連の数式フォントが入っていますが、通常はシステム全体にはインストールされていません。XeLaTeXは、LuaLaTeXと違って、これらのフォントを名前で見つけられません。そのため、`\setmathfont{XITS Math}`の代わりに`\setmathfont{xits-math.otf}`と指定するか、OSがフォントを使えるようにする必要があるかもしれません。詳しくは、この[tex.stackexchange.comの質問](https://tex.stackexchange.com/q/43642/)を参照してください。

- Matplotlibが使うフォントの設定が、LaTeX文書のフォントの設定と異なると、読み込んだ図のテキスト要素の配置がずれることがあります。Matplotlibがレイアウトに使ったフォントが分からない場合は、`.pgf`ファイルのヘッダーを確認してください。

- グラフにオブジェクトがたくさんあると、ベクター画像、したがって`.pgf`ファイルは肥大化することがあります。画像処理や、とても大きな散布図で起こりえます。極端な場合は、TeXがメモリ不足になって「TeX capacity exceeded, sorry」と表示されることがあります。[tex.stackexchange.com](https://tex.stackexchange.com/q/7953/)で議論されているように、`.pdf`画像の生成に使えるメモリの量を増やすようにlatexを設定できます。別の方法として、[この例](doc:gallery/misc/rasterization_demo.html)のように、`rasterized=True`キーワードか`.set_rasterized(True)`を使って、グラフの中で問題を起こしている部分を「ラスター化」することもできます。

- さまざまな数式フォントは、対応するフォントパッケージが読み込まれている場合にだけコンパイルされ、描画されます。具体的には、ギリシャ文字に`\mathbf{}`を使う場合、デフォルトのComputer Modernフォントにはその文字が入っていないことがあり、その場合、文字は描画されません。このような場合は、`lmodern`パッケージを読み込んでください。

- それでも助けが必要な場合は、[問題の報告](ref:reporting-problems)を参照してください。
