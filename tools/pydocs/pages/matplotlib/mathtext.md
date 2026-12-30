# 数式の記述

Matplotlibは、軽量なTeXの式のパーサーとレイアウトエンジンを実装しています。*Mathtext*は、このエンジンがサポートするTeXマークアップのサブセットです。[[rc:text.usetex]]が*True*の場合、Matplotlibは、すべてのテキストをTeXで直接描画することもできます。詳しくは[LaTeXによるテキストの描画](ref:usetex)を参照してください。Mathtextは、[[rc:text.usetex]]が*False*の場合に使えます。

文字列をドル記号`'$'`の組で囲むと、任意の文字列をMathtextとして処理できます。Mathtextには多くのバックスラッシュ`'\'`が含まれることがよくあります。バックスラッシュをエスケープせずに済むように、Mathtextはよく生の文字列（raw string）で書きます。次に例を示します。

@@1@@

:::info[関連項目]
[Mathtextの例](doc:gallery/text_labels_and_annotations/mathtext_demo.html)
:::

MatplotlibにはMathtextのパーサーとエンジンが同梱されているので、Mathtextを使うためにTeXをインストールする必要は*ありません*。Mathtextのレイアウトエンジンは、Donald KnuthのTeXのレイアウトアルゴリズムを、かなり忠実に移植したものです。別のTeXエンジンを使って数式のテキストを描画するには、[LaTeXによるテキストの描画](ref:usetex)を参照してください。

:::note
`mathtext`が生成する出力と正確に一致するhtml出力をドキュメントに生成するには、Sphinx拡張[[matplotlib.sphinxext.mathmpl]]を使ってください。
:::

## 特殊文字 {#special-characters}

Mathtextは、（米）ドル記号`'$'`の組で囲まなければなりません。Mathtextを含む文字列の中で文字としてのドル記号`'$'`を使うには、`'\$'`のようにバックスラッシュでエスケープしなければなりません。文字列には複数のドル記号の組を含めることができ、その場合は複数のMathtextの式になります。ドル記号の数が奇数の文字列は、全体がプレーンテキストとして描画されます。

@@2@@

Mathtextは通常のTeXとの互換性を目指していますが、特殊文字をいつエスケープする必要があるかについては異なります。TeXでは、数式でないテキストの中でドル記号を`'\$'`のようにエスケープしなければなりませんが、Matplotlibでは、Mathtextを書くときにドル記号をエスケープしなければなりません。

次のほかの特殊文字も、数式でないTeXではエスケープします。Matplotlibでは、これらの動作は[[rc:text.usetex]]の設定によって変わります。

@@3@@

詳しくは[usetexのチュートリアル](ref:usetex)を参照してください。

## 下付き文字と上付き文字 {#subscripts-and-superscripts}

下付き文字と上付き文字を作るには、記号`'_'`と`'^'`を使います。

@@4@@

$$
\alpha_i > \beta_i
$$

複数の文字からなる下付き文字や上付き文字を正しく表示するには、波括弧`{...}`で囲む必要があります。

@@5@@

$$
\alpha^{ic} > \beta_{ic}
$$

一部の記号では、下付き文字と上付き文字が、自動的に演算子の下と上に置かれます。たとえば、$$x_i$$の$$0$$から$$\infty$$までの和を書くには、次のようにします。

@@6@@

$$
\sum_{i=0}^\infty x_i
$$

## 分数、二項係数、積み重ねた数 {#fractions-binomials-and-stacked-numbers}

分数、二項係数、積み重ねた数は、それぞれ`\frac{}{}`、`\binom{}{}`、`\genfrac{}{}{}{}{}{}`コマンドで作れます。

@@7@@

これは次のようになります。

$$
\frac{3}{4} \binom{3}{4} \genfrac{}{}{0pt}{}{3}{4}
$$

分数は、いくらでも入れ子にできます。

@@8@@

これは次のようになります。

$$
\frac{5 - \frac{1}{x}}{4}
$$

分数の周りに丸括弧や角括弧を置くには、特別な注意が必要です。普通に書くと、小さすぎる括弧になります。

@@9@@

$$
(\frac{5 - \frac{1}{x}}{4})
$$

解決策は、括弧の前に`\left`と`\right`を付けて、その括弧がオブジェクト全体を囲むことをパーサーに伝えることです。

@@10@@

$$
\left(\frac{5 - \frac{1}{x}}{4}\right)
$$

## 根号 {#radicals}

根号は、`\sqrt[]{}`コマンドで作れます。次に例を示します。

@@11@@

$$
\sqrt{2}
$$

角括弧の中に、（必要に応じて）任意の根の指数を指定できます。指数は単純な式でなければならず、分数や下付き・上付き文字などのレイアウトコマンドは含められないことに注意してください。

@@12@@

$$
\sqrt[3]{x}
$$

## フォント {#fonts}

数学記号のデフォルトのフォントは、*イタリック*です。

このデフォルトは、[[rc:mathtext.default]]を使って変更できます。rcParamsの設定については、[Matplotlibのカスタマイズ](ref:customizing)を参照してください。たとえば、デフォルトを`regular`に設定すると、数式のテキストと、数式でない通常のテキストに同じフォントを使えます。

たとえば「sin」をローマン体で書くなど、フォントを変えるには、テキストをフォントコマンドで囲みます。

@@13@@

$$
s(t) = \mathcal{A}\mathrm{sin}(2 \omega t)
$$

もっと便利なことに、ローマン体で組版されるよく使われる関数名の多くには、短縮形があります。そのため、上の式は次のように書けます。

@@14@@

$$
s(t) = \mathcal{A}\sin(2 \omega t)
$$

ここで、「s」と「t」はイタリック体（デフォルト）の変数、「sin」はローマン体、振幅「A」はカリグラフィー体です。上の例では、カリグラフィー体の`A`が`sin`に詰まっていることに注目してください。スペースのコマンドを使うと、あいだに少し空白を入れられます。

@@15@@

$$
s(t) = \mathcal{A}\,\sin(2 \omega t)
$$

Mathtextでは、DejaVu Sans（デフォルト）、DejaVu Serif、（La）TeXのComputer Modernフォント、（Timesとよくなじむように設計された）[STIX](http://www.stixfonts.org/)フォント、または自分で用意したUnicodeフォントを使えます。Mathtextのフォントは、[[rc:mathtext.fontset]]で選べます。

すべてのフォントで使える選択肢は次のとおりです。

| コマンド | 結果 |
| --- | --- |
| `\mathrm{Roman}` | [[math:dejavusans:\mathrm{Roman}]] |
| `\mathit{Italic}` | [[math:dejavusans:\mathit{Italic}]] |
| `\mathtt{Typewriter}` | [[math:dejavusans:\mathtt{Typewriter}]] |
| `\mathcal{CALLIGRAPHY}` | [[math:dejavusans:\mathcal{CALLIGRAPHY}]] |

[STIX](http://www.stixfonts.org/)フォントを使う場合は、次の選択肢もあります。

| コマンド | 結果 |
| --- | --- |
| `\mathbb{blackboard}` | [[math:stix:\mathbb{blackboard}]] |
| `\mathrm{\mathbb{blackboard}}` | [[math:stix:\mathrm{\mathbb{blackboard}}]] |
| `\mathfrak{Fraktur}` | [[math:stix:\mathfrak{Fraktur}]] |
| `\mathsf{sansserif}` | [[math:stix:\mathsf{sansserif}]] |
| `\mathrm{\mathsf{sansserif}}` | [[math:stix:\mathrm{\mathsf{sansserif}}]] |
| `\mathbfit{bolditalic}` | [[math:stix:\mathbfit{bolditalic}]] |

全体に適用される「フォントセット」も5つあり、[matplotlibrc](ref:matplotlibrc-sample)の`mathtext.fontset`パラメータで選びます。

`dejavusans`：DejaVu Sans

[[math:dejavusans:\mathcal{R} \prod_{i=\alpha}^{\infty} a_i \sin\left(2\pi fx_i\right)]]

`dejavuserif`：DejaVu Serif

[[math:dejavuserif:\mathcal{R} \prod_{i=\alpha}^{\infty} a_i \sin\left(2\pi fx_i\right)]]

`cm`：Computer Modern（TeX）

[[math:cm:\mathcal{R} \prod_{i=\alpha}^{\infty} a_i \sin\left(2\pi fx_i\right)]]

`stix`：STIX（Timesとよくなじむように設計されたもの）

[[math:stix:\mathcal{R} \prod_{i=\alpha}^{\infty} a_i \sin\left(2\pi fx_i\right)]]

`stixsans`：STIXのサンセリフ

[[math:stixsans:\mathcal{R} \prod_{i=\alpha}^{\infty} a_i \sin\left(2\pi fx_i\right)]]

さらに、`\mathdefault{...}`またはその別名`\mathregular{...}`を使うと、Mathtextの外の通常のテキストに使われているフォントを使えます。この方法にはいくつかの制限があり、特に、使える記号がはるかに少なくなります。それでも、数式をプロットのほかのテキストとなじませるのに役立つことがあります。

広く使われているパッケージとの互換性のために、`\text{...}`も使えます。これは`\mathrm{...}`のフォントを使いますが、空白を保持し、-を（マイナスではなく）ダッシュとして描画する点が異なります。

### 独自のフォント {#custom-fonts}

Mathtextには、数式に独自のフォントを使う方法もあります。この方法は使うのがかなり難しいため、忍耐強い利用者だけのための実験的な機能と考えてください。[[rc:mathtext.fontset]]を`custom`に設定すると、次のパラメータを設定できます。これらは、特定の種類の数式の文字にどのフォントファイルを使うかを制御します。

| パラメータ | 対応するもの |
| --- | --- |
| `mathtext.it` | `\mathit{}`またはデフォルトのイタリック |
| `mathtext.rm` | `\mathrm{}` ローマン（立体） |
| `mathtext.tt` | `\mathtt{}` タイプライター（等幅） |
| `mathtext.bf` | `\mathbf{}` 太字 |
| `mathtext.bfit` | `\mathbfit{}` 太字イタリック |
| `mathtext.cal` | `\mathcal{}` カリグラフィー |
| `mathtext.sf` | `\mathsf{}` サンセリフ |

各パラメータには、[Matplotlibのフォント](ref:fonts)で定義しているfontconfigのフォント記述子を設定します。ギリシャ文字などの非ラテン文字を見つけられるように、使うフォントにはUnicodeのマッピングが必要です。独自のフォントに入っていない数学記号を使いたい場合は、[[rc:mathtext.fallback]]を`'cm'`、`'stix'`、`'stixsans'`のいずれかに設定できます。こうすると、独自のフォントに特定の文字が見つからないときに、Mathtextのシステムが代わりのフォントの文字を使います。

Unicodeで定められた数学のグリフは時とともに変わってきたため、多くのフォントでは、Mathtextにとって正しい位置にグリフがない可能性があることに注意してください。

## アクセント記号 {#accents}

どの記号の前にも、アクセント記号のコマンドを置いて、その上にアクセント記号を付けられます。一部には長い形と短い形があります。

| コマンド | 結果 |
| --- | --- |
| `\acute a`または`\'a` | [[math:dejavusans:\acute a]] |
| `\bar a` | [[math:dejavusans:\bar a]] |
| `\breve a` | [[math:dejavusans:\breve a]] |
| `\dot a`または`\.a` | [[math:dejavusans:\dot a]] |
| `\ddot a`または`\''a` | [[math:dejavusans:\ddot a]] |
| `\dddot a` | [[math:dejavusans:\dddot a]] |
| `\ddddot a` | [[math:dejavusans:\ddddot a]] |
| `\grave a`または`` \`a `` | [[math:dejavusans:\grave a]] |
| `\hat a`または`\^a` | [[math:dejavusans:\hat a]] |
| `\tilde a`または`\~a` | [[math:dejavusans:\tilde a]] |
| `\vec a` | [[math:dejavusans:\vec a]] |
| `\overline{abc}` | [[math:dejavusans:\overline{abc}]] |

さらに、下の記号の幅に自動的に合わせる、特別なアクセント記号が2つあります。

| コマンド | 結果 |
| --- | --- |
| `\widehat{xyz}` | [[math:dejavusans:\widehat{xyz}]] |
| `\widetilde{xyz}` | [[math:dejavusans:\widetilde{xyz}]] |

小文字のiとjにアクセント記号を付けるときは注意が必要です。次の例では、iの上に余分な点が付かないように`\imath`を使っていることに注目してください。

@@16@@

$$
\hat i\ \ \hat \imath
$$

## 記号 {#symbols}

`\infty`、`\leftarrow`、`\sum`、`\int`のように、多数のTeXの記号も使えます。

**小文字のギリシャ文字**

[[symbols:Lower-case Greek]]

**大文字のギリシャ文字**

[[symbols:Upper-case Greek]]

**ヘブライ文字**

[[symbols:Hebrew]]

**名前の付いたラテン文字**

[[symbols:Latin named characters]]

**区切り記号**

[[symbols:Delimiters]]

**大きな記号**

[[symbols:Big symbols]]

**標準の関数名**

[[symbols:Standard function names]]

**二項演算の記号**

[[symbols:Binary operation symbols]]

**関係の記号**

[[symbols:Relation symbols]]

**矢印の記号**

[[symbols:Arrow symbols]]

**点の記号**

[[symbols:Dot symbols]]

**黒板太字**

[[symbols:Black-board characters]]

**スクリプト体**

[[symbols:Script characters]]

**フラクトゥール**

[[symbols:Fraktur characters]]

**そのほかの記号**

[[symbols:Miscellaneous symbols]]

特定の記号に名前がない場合は（STIXフォントの、あまり知られていない記号の多くがそうです）、Unicode文字も使えます。

@@17@@
