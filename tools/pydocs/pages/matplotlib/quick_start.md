# クイックスタートガイド

このチュートリアルでは、Matplotlibを使い始めるのに役立つ、基本的な使い方とおすすめの書き方を説明します。

@@1@@

## 簡単な例 {#a-simple-example}

Matplotlibは、データを[[figure.Figure|Figure]]（ウィンドウやJupyterウィジェットなど）の上にグラフとして描きます。それぞれのFigureには、1つ以上の[[axes.Axes|Axes]]を含められます。Axesは、x-y座標（極座標プロットではθ-r、3Dプロットではx-y-zなど）で点を指定できる領域です。Axesを持つFigureを作る最も簡単な方法は、[[pyplot.subplots]]を使うことです。そのあと、[[axes.Axes.plot|Axes.plot]]でAxesにデータを描き、[[pyplot.show|show]]でFigureを表示します。

@@2@@

作業環境によっては、`plt.show()`を省略できます。たとえばJupyterノートブックでは、コードセルで作ったFigureがすべて自動的に表示されます。

## Figureの構成要素 {#parts-of-a-figure}

MatplotlibのFigureは、次の要素でできています。

![Figureの構成要素：タイトル、凡例、軸ラベル、目盛り、グリッド、スパインなどの名前を示した図](./img/anatomy.png)

### [[figure.Figure|Figure]] {#figure}

図**全体**です。Figureは、子となるすべての[[axes.Axes|Axes]]、いくつかの「特別な」Artist（タイトル、図の凡例、カラーバーなど）、さらに入れ子になったサブ図までを管理します。

通常は、次の関数のどれかで新しいFigureを作ります。

@@3@@

[[pyplot.subplots()|subplots()]]と[[pyplot.subplot_mosaic|subplot_mosaic]]は、Figureの中にAxesオブジェクトも一緒に作る便利な関数ですが、あとから手動でAxesを追加することもできます。

パンやズームなど、Figureについて詳しくは[Figure入門](doc:users/explain/figure/figure_intro.html)を参照してください。

### [[axes.Axes|Axes]] {#axes}

Axesは、Figureに付属するArtistで、データを描く領域を含みます。通常は2つ（3Dの場合は3つ）の[[axis.Axis|Axis]]オブジェクトを持ちます（**Axes**と**Axis**の違いに注意してください）。Axisは、Axes内のデータに尺度を与える目盛りと目盛りラベルを提供します。各[[axes.Axes|Axes]]は、タイトル（[[axes.Axes.set_title|set_title()]]で設定）、xラベル（[[axes.Axes.set_xlabel|set_xlabel()]]で設定）、yラベル（[[axes.Axes.set_ylabel|set_ylabel()]]で設定）も持ちます。

データの追加、軸のスケールや範囲の制御、ラベルの追加など、プロットのほとんどの部分は、主に[[axes.Axes|Axes]]のメソッドで設定します。

### [[axis.Axis|Axis]] {#axis}

このオブジェクトは、スケールと範囲を設定し、目盛り（Axis上の印）と目盛りラベル（目盛りに付ける文字列）を生成します。目盛りの位置は[[ticker.Locator|Locator]]オブジェクトが決め、目盛りラベルの文字列は[[ticker.Formatter|Formatter]]が整形します。適切な[[ticker.Locator|Locator]]と[[ticker.Formatter|Formatter]]を組み合わせると、目盛りの位置とラベルを非常に細かく制御できます。

### [[artist.Artist|Artist]] {#artist}

基本的に、Figure上に見えるものはすべてArtistです（[[figure.Figure|Figure]]、[[axes.Axes|Axes]]、[[axis.Axis|Axis]]オブジェクトも含みます）。[[text.Text|Text]]オブジェクト、[[lines.Line2D|Line2D]]オブジェクト、[collections](doc:api/collections_api.html)のオブジェクト、[[patches.Patch|Patch]]オブジェクトなども、すべてArtistです。Figureをレンダリングすると、すべてのArtistが**キャンバス**に描かれます。ほとんどのArtistは1つのAxesに結び付いていて、複数のAxesで共有したり、別のAxesに移したりすることはできません。

## プロット関数に渡すデータの型 {#types-of-inputs-to-plotting-functions}

プロット関数は、入力として[`numpy.array`](https://numpy.org/doc/stable/reference/generated/numpy.array.html)や`numpy.ma.masked_array`、または[`numpy.asarray`](https://numpy.org/doc/stable/reference/generated/numpy.asarray.html)に渡せるオブジェクトを想定しています。`pandas`のデータオブジェクトや`numpy.matrix`のように配列に似たクラス（「array-like」）は、意図どおりに動かないことがあります。プロットの前に`numpy.array`オブジェクトへ変換するのが一般的な慣例です。たとえば、`numpy.matrix`は次のように変換します。

@@4@@

ほとんどのメソッドは、*dict*、[NumPyの構造化配列](https://numpy.org/doc/stable/user/basics.rec.html#structured-arrays)、[`pandas.DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html)のように、文字列でインデックス指定できるオブジェクトも解釈します。Matplotlibでは、キーワード引数`data`を指定し、*x*と*y*の変数に対応する文字列を渡してプロットを生成できます。

@@5@@

## コーディングスタイル {#coding-styles}

### 明示的なインターフェースと暗黙的なインターフェース {#the-explicit-and-the-implicit-interfaces}

上で述べたように、Matplotlibの使い方は大きく分けて2つあります。

- FigureとAxesを明示的に作り、そのメソッドを呼び出す（「オブジェクト指向（OO）スタイル」）。
- FigureとAxesの作成と管理をpyplotに暗黙的に任せ、pyplotの関数でプロットする。

暗黙的なインターフェースと明示的なインターフェースの長所と短所は、[Matplotlibのアプリケーションインターフェース](doc:users/explain/figure/api_interfaces.html)で説明しています。

OOスタイルでは次のように書きます。

@@6@@

pyplotスタイルでは次のように書きます。

@@7@@

（このほかに3つ目の方法もあります。MatplotlibをGUIアプリケーションに組み込む場合の方法で、Figureの作成も含めてpyplotをまったく使いません。詳しくは、ギャラリーの[GUIアプリケーションへの組み込み](doc:gallery/user_interfaces/index.html)を参照してください。）

Matplotlibのドキュメントと例では、OOスタイルとpyplotスタイルの両方を使っています。一般には、OOスタイルをおすすめします。複雑なプロットや、大きなプロジェクトの一部として再利用する関数やスクリプトには、特に適しています。一方pyplotスタイルは、手早く対話的に作業するときにとても便利です。

:::note

古い例では、`from pylab import *`によって`pylab`インターフェースを使っていることがあります。この方法は強く非推奨とされています。

:::

### ヘルパー関数を作る {#making-a-helper-functions}

データセットを変えながら同じプロットを何度も作る場合や、Matplotlibのメソッドを簡単にラップしたい場合は、次の形の関数がおすすめです。

@@8@@

この関数を2回使って、2つのサブプロットを描きます。

@@9@@

こうした関数やそのほかのカスタマイズをPythonパッケージとしてインストールしたい場合は、ウェブ上にある多くのテンプレートのどれかを使えます。Matplotlibも[mpl-cookiecutter](https://github.com/matplotlib/matplotlib-extension-cookiecutter)を用意しています。

## Artistのスタイル設定 {#styling-artists}

ほとんどのプロットメソッドには、Artistのスタイルを設定するオプションがあります。プロットメソッドを呼び出すときに指定するか、Artistの「セッター」で指定します。次のプロットでは、[[axes.Axes.plot|plot]]が作るArtistの*color*、*linewidth*、*linestyle*を手動で設定し、2本目の線の線種は、あとから[[lines.Line2D|set_linestyle]]で設定しています。

@@10@@

### 色 {#colors}

Matplotlibでは、ほとんどのArtistに対して、とても柔軟に色を指定できます。指定方法の一覧は[使用できる色の定義](doc:users/explain/colors/colors.html)を参照してください。複数の色を受け取るArtistもあります。たとえば[[axes.Axes.scatter|scatter]]プロットでは、マーカーの縁の色を内側と違う色にできます。

@@11@@

### 線の太さ、線種、マーカーのサイズ {#linewidths-linestyles-and-markersizes}

線の太さは通常、タイポグラフィのポイント（1 pt = 1/72インチ）で指定し、線を描くArtistで使えます。同様に、線には線種も指定できます。[線種の例](doc:gallery/lines_bars_and_markers/linestyles.html)を参照してください。

マーカーのサイズの意味は、使うメソッドによって異なります。[[axes.Axes.plot|plot]]では、マーカーのサイズをポイントで指定し、一般にマーカーの「直径」または幅を表します。[[axes.Axes.scatter|scatter]]では、マーカーの見た目の面積におおよそ比例する値を指定します。文字列コードで指定できるマーカーのスタイルが多数用意されています（[markers](doc:api/markers_api.html)を参照）。独自の[[markers.MarkerStyle|MarkerStyle]]を定義することもできます（[マーカーのリファレンス](doc:gallery/lines_bars_and_markers/marker_reference.html)を参照）。

@@12@@

## プロットのラベル付け {#labelling-plots}

### 軸ラベルとテキスト {#axes-labels-and-text}

[[axes.Axes.set_xlabel|set_xlabel]]、[[axes.Axes.set_ylabel|set_ylabel]]、[[axes.Axes.set_title|set_title]]は、それぞれ決まった位置にテキストを追加します（詳しくは[Matplotlibのテキスト](doc:users/explain/text/text_intro.html)を参照）。[[axes.Axes.text|text]]を使うと、プロットに直接テキストを追加できます。

@@13@@

[[axes.Axes.text|text]]系の関数は、どれも[[text.Text|matplotlib.text.Text]]のインスタンスを返します。上の線の例と同じように、テキスト関数にキーワード引数を渡して属性をカスタマイズできます。

@@14@@

これらの属性は、[テキストの属性とレイアウト](doc:users/explain/text/text_props.html)で詳しく説明しています。

### テキストで数式を使う {#using-mathematical-expressions-in-text}

Matplotlibでは、どのテキストでもTeXの数式を使えます。たとえば、タイトルに*σ*<sub>*i*</sub> = 15という式を書くには、TeXの式をドル記号で囲みます。

@@15@@

タイトルの文字列の前にある`r`は、これが*raw*文字列であり、バックスラッシュをPythonのエスケープとして扱わないことを示します。Matplotlibには、TeXの数式のパーサーとレイアウトエンジンが組み込まれていて、独自の数式フォントも付属しています。詳しくは[数式の記述](doc:users/explain/text/mathtext.html)を参照してください。LaTeXを直接使ってテキストを整形し、その出力を画面上の図や保存したPostScriptに取り込むこともできます。[LaTeXによるテキストのレンダリング](doc:users/explain/text/usetex.html)を参照してください。

### 注釈 {#annotations}

プロット上の点に注釈を付けることもできます。多くの場合、*xy*を指す矢印を、*xytext*に置いたテキストとつなぎます。

@@16@@

この基本的な例では、*xy*も*xytext*もデータ座標で指定しています。ほかにもさまざまな座標系を選べます。詳しくは[注釈のチュートリアル](doc:users/explain/text/annotations.html)を参照してください。そのほかの例は[注釈のデモ](doc:gallery/text_labels_and_annotations/annotation_demo.html)にあります。

### 凡例 {#legends}

線やマーカーが何を表すかを示したいときは、[[axes.Axes.legend|Axes.legend]]を使います。

@@17@@

Matplotlibの凡例は、レイアウト、配置、表せるArtistの種類の面で、とても柔軟です。詳しくは[凡例ガイド](doc:users/explain/axes/legend_guide.html)で説明しています。

## 軸のスケールと目盛り {#axis-scales-and-ticks}

各Axesには、x軸とy軸を表す2つ（または3つ）の[[axis.Axis|Axis]]オブジェクトがあります。Axisは、軸の*スケール*、目盛りの*ロケーター*、目盛りの*フォーマッター*を制御します。Axesを追加して、さらに別のAxisオブジェクトを表示することもできます。

### スケール {#scales}

Matplotlibには、線形スケールのほかに、対数スケールなどの非線形スケールがあります。対数スケールは特によく使われるため、[[axes.Axes.loglog|loglog]]、[[axes.Axes.semilogx|semilogx]]、[[axes.Axes.semilogy|semilogy]]のような専用のメソッドも用意されています。スケールにはいくつもの種類があります（ほかの例は[スケール](doc:gallery/scales/scales.html)を参照）。ここではスケールを手動で設定します。

@@18@@

スケールは、データの値から軸に沿った間隔への対応付けを決めます。この対応付けは両方向に働き、*変換*（transform）にまとめられます。Matplotlibは変換を使って、データ座標をAxes座標、Figure座標、画面座標に対応付けます。[変換のチュートリアル](doc:users/explain/artists/transforms_tutorial.html)を参照してください。

### 目盛りのロケーターとフォーマッター {#tick-locators-and-formatters}

各Axisには目盛りの*ロケーター*と*フォーマッター*があり、軸のどこに目盛りを置くかを決めます。これを簡単に設定するには[[axes.Axes.set_xticks|set_xticks]]を使います。

@@19@@

スケールが違えば、ロケーターとフォーマッターも違うことがあります。たとえば上の対数スケールでは、[[ticker.LogLocator|LogLocator]]と[[ticker.LogFormatter|LogFormatter]]を使っています。ほかのロケーターとフォーマッターや、自作の方法については、[目盛りのロケーター](doc:gallery/ticks/tick-locators.html)と[目盛りのフォーマッター](doc:gallery/ticks/tick-formatters.html)を参照してください。

### 日付と文字列のプロット {#plotting-dates-and-strings}

Matplotlibは、浮動小数点数だけでなく、日付の配列や文字列の配列もプロットできます。それぞれに応じて、専用のロケーターとフォーマッターが使われます。日付の場合は次のとおりです。

@@20@@

詳しくは、日付の例（[日付の目盛りラベル](doc:gallery/ticks/date.html)など）を参照してください。

文字列の場合は、カテゴリカルなプロットになります（[カテゴリカル変数のプロット](doc:gallery/lines_bars_and_markers/categorical_variables.html)を参照）。

@@21@@

カテゴリカルなプロットには、注意点が1つあります。テキストファイルを読み込む方法によっては、すべてが数値や日付を表していても、文字列のリストが返されます。1000個の文字列を渡すと、Matplotlibは1000個のカテゴリだと解釈し、プロットに1000個の目盛りを追加してしまいます。

### Axisオブジェクトの追加 {#additional-axis-objects}

大きさの違うデータを1つのグラフに描くには、y軸を追加する必要があるかもしれません。このような軸は[[axes.Axes.twinx|twinx]]で作れます。x軸が見えず、y軸が右側にある新しいAxesが追加されます（[[axes.Axes.twiny|twiny]]も同様です）。別の例は[スケールの異なるプロット](doc:gallery/subplots_axes_and_figures/two_scales.html)にあります。

同様に、[[axes.Axes.secondary_xaxis|secondary_xaxis]]や[[axes.Axes.secondary_yaxis|secondary_yaxis]]を使うと、主軸と異なるスケールの軸を追加し、データを別のスケールや単位で表せます。ほかの例は[第2軸](doc:gallery/subplots_axes_and_figures/secondary_axis.html)を参照してください。

@@22@@

## 色で表すデータ {#color-mapped-data}

プロットの3つ目の次元を、カラーマップの色で表したいことがよくあります。Matplotlibには、これを行うプロットの種類がいくつもあります。

@@23@@

### カラーマップ {#colormaps}

これらはすべて、[[cm.ScalarMappable|ScalarMappable]]オブジェクトから派生したArtistの例です。どれも、*vmin*から*vmax*までの値を、*cmap*で指定したカラーマップに線形に対応付けられます。Matplotlibには多くのカラーマップがあり（[カラーマップの選び方](doc:users/explain/colors/colormaps.html)）、自作することも（[カラーマップの作成](doc:users/explain/colors/colormap-manipulation.html)）、[サードパーティのパッケージ](https://matplotlib.org/mpl-third-party/#colormaps-and-styles)として入手することもできます。

### 正規化 {#normalizations}

上の`LogNorm`の例のように、データをカラーマップに非線形に対応付けたいことがあります。その場合は、ScalarMappableに*vmin*と*vmax*の代わりに引数*norm*を渡します。ほかの正規化は[カラーマップの正規化](doc:users/explain/colors/colormapnorms.html)で紹介しています。

### カラーバー {#colorbars}

[[figure.Figure.colorbar|colorbar]]を追加すると、色と元データの対応を示す目印になります。カラーバーはFigureレベルのArtistです。ScalarMappableに結び付けられ（正規化とカラーマップの情報はそこから得ます）、通常は親のAxesの領域を一部使います。カラーバーの配置は複雑になることがあります。詳しくは[カラーバーの配置](doc:users/explain/axes/colorbar_placement.html)を参照してください。キーワード引数*extend*で両端に矢印を付けたり、*shrink*と*aspect*で大きさを調整したりして、見た目を変えることもできます。カラーバーには、正規化に応じたデフォルトのロケーターとフォーマッターが設定されます。これらは、ほかのAxisオブジェクトと同じように変更できます。

## 複数のFigureとAxesを使う {#working-with-multiple-figures-and-axes}

`fig = plt.figure()`や`fig2, ax = plt.subplots()`を複数回呼び出すと、複数のFigureを開けます。オブジェクトへの参照を保持しておけば、どのFigureにもArtistを追加できます。

複数のAxesを追加する方法はいくつかありますが、最も基本的なのは、上で使った`plt.subplots()`です。Axesが複数の列や行にまたがるような複雑なレイアウトは、[[pyplot.subplot_mosaic|subplot_mosaic]]で作れます。

@@24@@

Matplotlibには、Axesを配置するための高度なツールがあります。[複数のAxesの配置](doc:users/explain/axes/arranging_axes.html)と[複雑なFigureの構成](doc:users/explain/axes/mosaic.html)を参照してください。

## さらに読む {#more-reading}

ほかのプロットの種類は[プロットの種類](doc:plot_types/index.html)に、詳しい仕様は[APIリファレンス](doc:api/index.html)、特に[Axes API](doc:api/axes_api.html)にあります。
