# Figureの中の複数のAxesの配置

1つの図に複数のAxesを置きたいことはよくあり、通常は規則的なグリッドに並べます。Matplotlibには、Axesのグリッドを扱うためのさまざまなツールがあり、ライブラリの歴史の中で発展してきました。ここでは、最もよく使うべきだと考えるツールと、Axesの配置を支えるツールを説明し、古いツールにもいくつか触れます。

:::note

Matplotlibでは、データ、x軸とy軸、目盛り、ラベル、タイトルなどを含む描画領域を*Axes*と呼びます。詳しくは[図の構成要素](ref:figure_parts)を参照してください。よく使われるもう1つの用語「サブプロット」は、ほかのAxesオブジェクトとともにグリッドの中にあるAxesを指します。

:::

## 概要 {#overview}

### グリッド状のAxesの組み合わせの作成 {#create-grid-shaped-combinations-of-axes}

- [[pyplot.subplots|subplots]]：図とAxesのグリッドを作るための主要な関数です。すべてのAxesを一度に作って図に配置し、グリッドのAxesのハンドルを持つオブジェクトの配列を返します。[[Figure.subplots]]も参照してください。

または

- [[pyplot.subplot_mosaic|subplot_mosaic]]：図とAxesのグリッドを作る簡単な方法です。Axesが行や列にまたがることもできる柔軟性があります。Axesは、配列ではなくラベル付きの辞書で返ります。[[Figure.subplot_mosaic]]と[複雑で意味のある図の構成](ref:mosaic)も参照してください。

Axesのグリッドの、別々のグループを2つ以上持つのが自然な場合もあります。その場合のために、Matplotlibには[[figure.SubFigure|SubFigure]]の概念があります。

- [[figure.SubFigure|SubFigure]]：図の中の仮想的な図です。

### 基礎となるツール {#underlying-tools}

これらの基礎には、[[~gridspec.GridSpec]]と[[~gridspec.SubplotSpec]]の概念があります。

- [[gridspec.GridSpec|GridSpec]]：サブプロットを配置するグリッドの形状を指定します。グリッドの行数と列数を設定する必要があります。必要に応じて、サブプロットのレイアウトの引数（left、rightなど）を調整できます。
- [[gridspec.SubplotSpec|SubplotSpec]]：与えられた[[~gridspec.GridSpec]]の中での、サブプロットの位置を指定します。

### Axesを1つずつ追加する {#adding-single-axes-at-a-time}

上の関数は、1回の関数呼び出しですべてのAxesを作ります。Axesを1つずつ追加することもでき、もともとMatplotlibはこのように動作していました。一般に、この方法は簡潔さと柔軟性で劣りますが、対話的な作業や、Axesを独自の位置に配置するのに便利なことがあります。

- [[figure.Figure.add_axes|add_axes]]：図の幅や高さに対する比率の`[left, bottom, width, height]`で指定した位置に、1つのAxesを追加します。
- [[pyplot.subplot|subplot]]または[[Figure.add_subplot]]：図に1つのサブプロットを追加します。番号は1から始まります（Matlabから受け継いだものです）。グリッドのセルの範囲を指定すると、列と行にまたがらせることができます。
- [[pyplot.subplot2grid|subplot2grid]]：[[pyplot.subplot]]に似ていますが、0から始まる番号とPythonの2次元のスライスを使ってセルを選びます。

Axes *ax*を手動で追加する簡単な例として、4インチ×3インチの図に、3インチ×2インチのAxesを追加しましょう。サブプロットの位置は、図で正規化した単位の[left, bottom, width, height]で定義することに注意してください。

@@1@@

## グリッドを作る高レベルのメソッド {#high-level-methods-for-making-grids}

### 基本的な2x2のグリッド {#basic-2x2-grid}

[[~pyplot.subplots]]を使うと、2×2の基本的なAxesのグリッドを作れます。この関数は、[[~figure.Figure]]のインスタンスと、[[~axes.Axes]]オブジェクトの配列を返します。Axesオブジェクトのメソッドを使うと、AxesにArtistを配置できます。ここでは[[~axes.Axes.annotate]]を使いますが、ほかに[[~axes.Axes.plot]]や[[~axes.Axes.pcolormesh]]なども使えます。

@@2@@

多くのAxesに注釈を付けるので、必要になるたびに長い注釈のコードを書かなくて済むように、注釈の処理を関数にまとめましょう。

@@3@@

[[~pyplot.subplot_mosaic]]でも同じことができますが、戻り値の型は配列ではなく辞書で、キーに意味のある名前を付けられます。ここでは2つのリストを指定します。それぞれのリストが行を表し、リストの各要素が列を表すキーになります。

@@4@@

### 縦横比を固定したAxesのグリッド {#grids-of-fixed-aspect-ratio-axes}

画像や地図では、縦横比を固定したAxesがよく使われます。しかし、Axesの大きさに、図に収まることと、設定した縦横比を持つことの2組の制約が課されるので、レイアウトは難しくなります。デフォルトでは、Axesの間に大きな隙間ができます。

@@5@@

これに対処する1つの方法は、図の縦横比をAxesの縦横比に近づけることですが、それには試行錯誤が必要です。Matplotlibには`layout="compressed"`もあり、単純なグリッドであれば、Axesの間の隙間を減らせます。（`mpl_toolkits`にも、同じような効果を得るための[[~axes_grid1.axes_grid.ImageGrid]]がありますが、標準のAxesクラスは使いません）。

@@6@@

### グリッドの行や列にまたがるAxes {#axes-spanning-rows-or-columns-in-a-grid}

Axesをグリッドの行や列にまたがらせたいことがあります。これにはいくつかの方法がありますが、最も便利なのはおそらく、[[~pyplot.subplot_mosaic]]でキーの1つを繰り返すことです。

@@7@@

[[~gridspec.GridSpec]]や[[~pyplot.subplot2grid]]を使って同じことをする方法は、下の説明を参照してください。

### グリッドの幅や高さの変更 {#variable-widths-or-heights-in-a-grid}

[[~pyplot.subplots]]と[[~pyplot.subplot_mosaic]]では、どちらも*gridspec_kw*キーワード引数を使って、グリッドの行ごとに高さを変えたり、列ごとに幅を変えたりできます。[[~gridspec.GridSpec]]が受け付ける間隔の引数は、[[~pyplot.subplots]]と[[~pyplot.subplot_mosaic]]にも渡せます。

@@8@@

### 入れ子のAxesのレイアウト {#nested-axes-layouts}

互いに関係している必要のない、2つ以上のAxesのグリッドを持つと便利な場合があります。最も簡単な方法は、[[Figure.subfigures]]を使うことです。サブ図のレイアウトは独立しているので、各サブ図のAxesのスパインがそろうとは限らないことに注意してください。[[~gridspec.GridSpecFromSubplotSpec]]を使って同じ効果を得る、もっと冗長な方法は下で説明します。

@@9@@

[[~pyplot.subplot_mosaic]]で入れ子のリストを使って、Axesを入れ子にすることもできます。この方法は、上のようなサブ図を使わないので、サブ図ごとの`suptitle`や`supxlabel`などは追加できません。これは、下で説明する[[~gridspec.SubplotSpec.subgridspec]]メソッドの便利なラッパーです。

@@10@@

## グリッドの低レベルで高度なメソッド {#low-level-and-advanced-grid-methods}

内部では、Axesのグリッドの配置は、[[~gridspec.GridSpec]]と[[~gridspec.SubplotSpec]]のインスタンスを作ることで制御されています。*GridSpec*は、セルの（均一でなくてもよい）グリッドを定義します。*GridSpec*にインデックスを指定すると、1つ以上のグリッドのセルを占めるSubplotSpecが返り、Axesの位置を指定するために使えます。

次の例では、低レベルのメソッドで*GridSpec*オブジェクトを使ってAxesを配置する方法を示します。

### 基本的な2x2のグリッド {#basic-2x2-grid-1}

`plt.subplots(2, 2)`と同じように、2x2のグリッドを作れます。

@@11@@

### グリッドの行や列にまたがるAxes {#axes-spanning-rows-or-grids-in-a-grid}

[NumPyのスライスの構文](https://numpy.org/doc/stable/user/basics.indexing.html)を使って*spec*配列にインデックスを指定すると、新しいAxesがそのスライスにまたがります。これは、`fig, axd = plt.subplot_mosaic([['ax0', 'ax0'], ['ax1', 'ax2']], ...)`と同じです。

@@12@@

### *GridSpec*のレイアウトの手動調整 {#manual-adjustments-to-a-gridspec-layout}

*GridSpec*を明示的に使う場合、*GridSpec*から作ったサブプロットのレイアウトの引数を調整できます。このオプションは、*constrained layout*や[[Figure.tight_layout]]とは互換性がないことに注意してください。どちらも*left*と*right*を無視し、図を埋めるようにサブプロットの大きさを調整します。通常、このような手動の配置では、Axesの目盛りラベルがAxesに重ならないようにするために、試行を繰り返す必要があります。

これらの間隔の引数は、*gridspec_kw*引数として[[~pyplot.subplots]]と[[~pyplot.subplot_mosaic]]に渡すこともできます。

@@13@@

### SubplotSpecによる入れ子のレイアウト {#nested-layouts-with-subplotspec}

[[~gridspec.SubplotSpec.subgridspec]]を使うと、[[~Figure.subfigures]]と似た入れ子のレイアウトを作れます。この場合、Axesのスパインは*そろいます*。

もっと冗長な[[gridspec.GridSpecFromSubplotSpec]]でも同じことができます。

@@14@@

次は、入れ子の*GridSpec*のもっと高度な例です。4x4の外側のグリッドを作り、その各セルに、Axesの3x3の内側のグリッドを入れます。内側の各3x3のグリッドで適切なスパインを隠して、4x4の外側のグリッドの輪郭を描きます。

@@15@@

## さらに詳しく {#more-reading}

- [サブプロットのモザイク](ref:mosaic)についての詳細。
- [constrained layout](ref:constrainedlayout_guide)についての詳細。ここでの例のほとんどで、間隔をそろえるために使っています。

:::info[参照]

この例では、次の関数、メソッド、クラス、モジュールの使い方を示しています。

- [[pyplot.subplots|matplotlib.pyplot.subplots]]
- [[pyplot.subplot_mosaic|matplotlib.pyplot.subplot_mosaic]]
- [[figure.Figure.add_gridspec|matplotlib.figure.Figure.add_gridspec]]
- [[figure.Figure.add_subplot|matplotlib.figure.Figure.add_subplot]]
- [[gridspec.GridSpec|matplotlib.gridspec.GridSpec]]
- [[gridspec.SubplotSpec.subgridspec|matplotlib.gridspec.SubplotSpec.subgridspec]]
- [[gridspec.GridSpecFromSubplotSpec|matplotlib.gridspec.GridSpecFromSubplotSpec]]

:::
