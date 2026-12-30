# Pyplotチュートリアル

pyplotインターフェースの入門です。Matplotlibの動作の概要は[クイックスタートガイド](ref:quick_start)を、利用できるユーザーAPIの長所と短所の説明は[Matplotlibのアプリケーションインターフェース](ref:api_interfaces)を参照してください。

## pyplot入門 {#introduction-to-pyplot}

[[pyplot|matplotlib.pyplot]]は、matplotlibをMATLABのように使えるようにする関数の集まりです。それぞれの`pyplot`関数は、図の作成、図の中のプロット領域の作成、プロット領域への線の描画、ラベルによる装飾など、図に何らかの変更を加えます。

[[pyplot|matplotlib.pyplot]]では、関数を呼び出しても各種の状態が保たれます。現在の図やプロット領域などが記録され、プロット関数は現在のAxesに作用します（大文字で始まるAxesは[[~axes.Axes]]の概念を指します。これは[図の構成要素](ref:figure_parts)の中心となるもので、単なる*axis*（軸）の複数形ではありません）。

:::note

暗黙的なpyplot APIは、一般に明示的なAPIより簡潔ですが、柔軟性では劣ります。ここで使う関数呼び出しのほとんどは、`Axes`オブジェクトのメソッドとしても呼び出せます。その方法については、チュートリアルと例を見てみることをおすすめします。利用できるユーザーAPIの長所と短所は[Matplotlibのアプリケーションインターフェース](ref:api_interfaces)を参照してください。

:::

pyplotを使うと、とても手早く可視化できます。

@@1@@

x軸の範囲が0～3で、y軸の範囲が1～4なのはなぜだろうと思うかもしれません。[[~pyplot.plot]]にリストや配列を1つだけ渡すと、matplotlibはそれをyの値の並びとみなし、xの値を自動的に作ります。Pythonの範囲は0から始まるので、デフォルトのxのベクトルは、yと同じ長さで0から始まります。そのため、xのデータは`[0, 1, 2, 3]`になります。

[[~pyplot.plot]]は用途の広い関数で、任意の数の引数を受け取ります。たとえば、xに対するyをプロットするには次のように書きます。

@@2@@

### プロットのスタイルの書式設定 {#formatting-the-style-of-your-plot}

xとyの引数の組ごとに、省略可能な3つ目の引数があります。これは、プロットの色と線の種類を示す書式文字列です。書式文字列の文字と記号はMATLABに由来し、色の文字列と線のスタイルの文字列をつなげて書きます。デフォルトの書式文字列は'b-'で、青い実線を表します。たとえば、上のデータを赤い円でプロットするには次のようにします。

@@3@@

線のスタイルと書式文字列の完全な一覧は、[[~pyplot.plot]]のドキュメントを参照してください。上の例の[[~pyplot.axis]]関数は、`[xmin, xmax, ymin, ymax]`のリストを受け取り、Axesの表示範囲を指定します。

matplotlibがリストしか扱えないなら、数値処理にはあまり役に立たないでしょう。一般には[numpy](https://numpy.org/)の配列を使います。実際、すべてのシーケンスは内部でnumpy配列に変換されます。次の例では、配列を使い、1回の関数呼び出しで、異なる書式のスタイルの線を複数プロットします。

@@4@@

## キーワード文字列によるプロット {#plotting-with-keyword-strings}

データが、文字列で特定の変数にアクセスできる形式になっていることがあります。たとえば、[構造化配列](https://numpy.org/doc/stable/user/basics.rec.html#structured-arrays)や[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html)です。

Matplotlibでは、このようなオブジェクトを`data`キーワード引数で指定できます。指定すると、これらの変数に対応する文字列を使ってプロットを作れます。

@@5@@

## カテゴリカル変数によるプロット {#plotting-with-categorical-variables}

カテゴリカル変数を使ってプロットを作ることもできます。Matplotlibでは、多くのプロット関数にカテゴリカル変数を直接渡せます。例を示します。

@@6@@

## 線のプロパティの制御 {#controlling-line-properties}

線には、線の太さ、破線のスタイル、アンチエイリアスなど、設定できる属性がたくさんあります。[[lines.Line2D|matplotlib.lines.Line2D]]を参照してください。線のプロパティを設定する方法はいくつかあります。

- キーワード引数を使う

  @@7@@
- `Line2D`インスタンスのセッターメソッドを使う。`plot`は`Line2D`オブジェクトのリストを返します（例：`line1, line2 = plot(x1, y1, x2, y2)`）。次のコードでは線が1本だけとするので、返されるリストの長さは1です。`line,`によるタプルのアンパックで、そのリストの最初の要素を取り出します

  @@8@@
- [[~pyplot.setp]]を使う。次の例では、MATLAB風の関数で、線のリストに複数のプロパティを設定します。`setp`は、オブジェクトのリストでも1つのオブジェクトでも同じように使えます。引数には、Pythonのキーワード引数か、MATLAB風の文字列と値の組を使えます

  @@9@@

使える[[~lines.Line2D]]のプロパティを示します。

| プロパティ | 値の型 |
| --- | --- |
| alpha | float |
| animated | [True \| False] |
| antialiased または aa | [True \| False] |
| clip_box | matplotlib.transform.Bboxのインスタンス |
| clip_on | [True \| False] |
| clip_path | PathのインスタンスとTransformのインスタンス、またはPatch |
| color または c | matplotlibの任意の色 |
| contains | 当たり判定の関数 |
| dash_capstyle | [`'butt'` \| `'round'` \| `'projecting'`] |
| dash_joinstyle | [`'miter'` \| `'round'` \| `'bevel'`] |
| dashes | 描く部分と描かない部分の長さ（ポイント単位）のシーケンス |
| data | (np.array xdata, np.array ydata) |
| figure | matplotlib.figure.Figureのインスタンス |
| label | 任意の文字列 |
| linestyle または ls | [ `'-'` \| `'--'` \| `'-.'` \| `':'` \| `'steps'` \| ...] |
| linewidth または lw | ポイント単位のfloatの値 |
| marker | [ `'+'` \| `','` \| `'.'` \| `'1'` \| `'2'` \| `'3'` \| `'4'` ] |
| markeredgecolor または mec | matplotlibの任意の色 |
| markeredgewidth または mew | ポイント単位のfloatの値 |
| markerfacecolor または mfc | matplotlibの任意の色 |
| markersize または ms | float |
| markevery | [ None \| 整数 \| (startind, stride) ] |
| picker | 対話的な線の選択で使う |
| pickradius | 線を選択する半径 |
| solid_capstyle | [`'butt'` \| `'round'` \| `'projecting'`] |
| solid_joinstyle | [`'miter'` \| `'round'` \| `'bevel'`] |
| transform | matplotlib.transforms.Transformのインスタンス |
| visible | [True \| False] |
| xdata | np.array |
| ydata | np.array |
| zorder | 任意の数 |

線に設定できるプロパティの一覧を得るには、1本または複数の線を引数として[[~pyplot.setp]]関数を呼び出します。

@@10@@

## 複数の図とAxesの扱い {#working-with-multiple-figures-and-axes}

MATLABと[[~pyplot]]には、現在の図と現在のAxesという概念があります。すべてのプロット関数は現在のAxesに作用します。[[~pyplot.gca]]関数は現在のAxes（[[axes.Axes|matplotlib.axes.Axes]]のインスタンス）を返し、[[~pyplot.gcf]]は現在の図（[[figure.Figure|matplotlib.figure.Figure]]のインスタンス）を返します。通常、これを気にする必要はありません。すべて裏側で処理されるからです。次は、2つのサブプロットを作るスクリプトです。

@@11@@

ここでの[[~pyplot.figure]]の呼び出しは省略できます。図がなければ、自動的に作られるからです。同じように、Axesがなければ、明示的に`subplot()`を呼び出した場合と同じAxesが作られます。[[~pyplot.subplot]]の呼び出しでは`numrows, numcols, plot_number`を指定します。`plot_number`は1から`numrows*numcols`までの値です。`numrows*numcols<10`の場合、`subplot`の呼び出しのコンマは省略できます。つまり、`subplot(211)`は`subplot(2, 1, 1)`と同じです。

サブプロットとAxesはいくつでも作れます。長方形のグリッド上ではない位置に、Axesを手動で配置したい場合は[[~pyplot.axes]]を使います。この関数では、`axes([left, bottom, width, height])`のように位置を指定できます。値はすべて0から1の比率の座標です。Axesを手動で配置する例は[Axes Demo](doc:gallery/subplots_axes_and_figures/axes_demo.html)を、多くのサブプロットを使う例は[複数のサブプロット](doc:gallery/subplots_axes_and_figures/subplot.html)を参照してください。

[[~pyplot.figure]]を、図の番号を増やしながら複数回呼び出すと、複数の図を作れます。もちろん、それぞれの図には、好きなだけAxesとサブプロットを含められます。

@@12@@

現在の図は[[~pyplot.clf]]で、現在のAxesは[[~pyplot.cla]]で消去できます。状態（特に現在の画像、図、Axes）が裏側で管理されているのをわずらわしく感じても、心配はいりません。これはオブジェクト指向APIの、状態を持つ薄いラッパーにすぎず、代わりにオブジェクト指向APIを使えます（[Artistチュートリアル](ref:artists_tutorial)を参照）。

図をたくさん作る場合は、もう1つ注意することがあります。図に必要なメモリは、[[~pyplot.close]]で図を明示的に閉じるまで、完全には解放されません。図への参照をすべて削除したり、ウィンドウマネージャーを使って画面上の図のウィンドウを終了したりするだけでは不十分です。[[~pyplot.close]]が呼び出されるまで、pyplotが内部で参照を保持しているからです。

## テキストの扱い {#working-with-text}

[[~pyplot.text]]を使うと、任意の位置にテキストを追加できます。[[~pyplot.xlabel]]、[[~pyplot.ylabel]]、[[~pyplot.title]]は、それぞれ決まった位置にテキストを追加するために使います（詳しい例は[Matplotlibのテキスト](ref:text_intro)を参照）。

@@13@@

[[~pyplot.text]]系の関数は、すべて[[text.Text|matplotlib.text.Text]]のインスタンスを返します。上の線の場合と同じように、テキストの関数にキーワード引数を渡すか、[[~pyplot.setp]]を使うと、プロパティをカスタマイズできます。

@@14@@

これらのプロパティについては、[テキストのプロパティとレイアウト](ref:text_props)で詳しく説明しています。

### テキストでの数式の使用 {#using-mathematical-expressions-in-text}

Matplotlibは、どのテキスト式でもTeXの数式を受け付けます。たとえば、タイトルに数式$$\sigma_i=15$$を書くには、ドル記号で囲んだTeXの式を書きます。

@@15@@

タイトルの文字列の前の`r`は重要です。これは、文字列が*raw*文字列であり、バックスラッシュをPythonのエスケープとして扱わないことを示します。matplotlibには、TeXの式の解析器とレイアウトエンジンが組み込まれていて、独自の数式フォントも付属しています。詳しくは[数式を書く](ref:mathtext)を参照してください。そのため、TeXをインストールしなくても、どのプラットフォームでも数式のテキストを使えます。LaTeXとdvipngをインストールしている場合は、LaTeXを使ってテキストを整形し、その出力を表示する図や保存するPostScriptに直接組み込むこともできます。[LaTeXによるテキストのレンダリング](ref:usetex)を参照してください。

### テキストの注釈 {#annotating-text}

上の基本的な[[~pyplot.text]]関数は、Axes上の任意の位置にテキストを配置します。テキストは、プロットの特徴に注釈を付けるためによく使われます。[[~pyplot.annotate]]メソッドは、注釈を簡単にする補助機能を提供します。注釈では、考慮する点が2つあります。引数`xy`で表す注釈の対象の位置と、テキストの位置`xytext`です。どちらの引数も`(x, y)`のタプルです。

@@16@@

この基本的な例では、`xy`（矢印の先端）と`xytext`（テキストの位置）の両方がデータ座標です。ほかにもさまざまな座標系を選べます。詳しくは[基本的な注釈](ref:annotations-tutorial)と[高度な注釈](ref:plotting-guide-annotation)を参照してください。そのほかの例は[Annotate plots](doc:gallery/text_labels_and_annotations/annotation_demo.html)にあります。

## 対数軸とそのほかの非線形軸 {#logarithmic-and-other-nonlinear-axes}

[[pyplot|matplotlib.pyplot]]では、線形の軸のスケールだけでなく、対数スケールとロジットスケールも使えます。データが何桁にもわたる場合によく使われます。軸のスケールは簡単に変更できます。

@@17@@

次の例は、データが同じでy軸のスケールが異なる4つのプロットです。

@@18@@

独自のスケールを追加することもできます。詳しくは[[scale|matplotlib.scale]]を参照してください。
