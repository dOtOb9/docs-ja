# Axes（またはサブプロット）入門

Matplotlibの[[~axes.Axes]]は、データを可視化するための入り口です。Axesを図に配置すると、多くのメソッドを使ってAxesにデータを追加できます。Axesには、通常、データの座標系を定める2つの[[~axis.Axis]]のArtistがあります。また、xラベルやyラベル、タイトル、凡例などの注釈を追加するメソッドもあります。

<Anchor id="anatomy-local" />

![Figureの構成要素：タイトル、凡例、軸ラベル、目盛り、グリッド、スパインなどの名前を示した図](./img/anatomy.png)

*Figureの構成要素*

上の図のAxesオブジェクトは、`ax = fig.subplots()`で作られました。図の上のほかのものは、すべてこの`ax`オブジェクトのメソッドで作られたか、`ax`からアクセスできます。x軸のラベルを変えるには`ax.set_xlabel('New Label')`を、データをプロットするには`ax.plot(x, y)`を呼び出します。実際、上の図で、Axesの一部でないArtistはFigure自体だけです。つまり、[[axes.Axes]]クラスは、Matplotlibの機能の大部分への入り口です。

AxesはMatplotlibの動作の根幹となるものなので、ここでの内容の多くは[クイックスタートガイド](ref:quick_start)と重複しています。

## Axesの作成 {#creating-axes}

@@1@@

Axesは、[[~figure.Figure]]オブジェクトのメソッドか、[[~pyplot]]インターフェースを使って追加します。これらのメソッドについては、[Figureの作成](ref:creating_figures)と[Figureの中の複数のAxesの配置](ref:arranging_axes)で詳しく説明しています。たとえば、[[~Figure.add_axes]]はページ上に手動でAxesを配置します。上の例では、[[~pyplot.subplots]]が図にサブプロットのグリッドを置いています。`axs`は(2, 2)のAxesの配列で、それぞれにデータを追加できます。

AxesをFigureに追加するメソッドは、ほかにもいくつもあります。

- [[Figure.add_axes]]：手動でAxesを配置します。`fig.add_axes((0, 0, 1, 1))`は、図全体を占めるAxesを作ります。
- [[pyplot.subplots]]と[[Figure.subplots]]：上の例のように、Axesのグリッドを追加します。pyplotのほうは、FigureオブジェクトとAxesの配列の両方を返します。`fig, ax = plt.subplots()`は、1つのAxesをFigureに追加することに注意してください。
- [[pyplot.subplot_mosaic]]と[[Figure.subplot_mosaic]]：名前付きのAxesのグリッドを追加し、Axesの辞書を返します。`fig, axs = plt.subplot_mosaic([['left', 'right'], ['bottom', 'bottom']])`の場合、`axs['left']`は上の行の左側のAxesで、`axs['bottom']`は下の行の両方の列にまたがるAxesです。

FigureにAxesのグリッドを配置する方法について、詳しくは[Figureの中の複数のAxesの配置](ref:arranging_axes)を参照してください。

## Axesのプロットメソッド {#axes-plotting-methods}

高レベルのプロットメソッドのほとんどは、[[axes.Axes]]クラスから使います。整理された完全な一覧はAPIドキュメントを、例は[プロットの種類](ref:plot_types)を参照してください。基本的な例は[[axes.Axes.plot]]です。

@@2@@

`plot`が*線*のArtistのリストを返すことに注意してください。[Artist入門](ref:users_artists)で説明しているように、これらは後から操作できます。

次は、プロットメソッドのごく一部の一覧です。例は[プロットの種類](ref:plot_types)に、メソッドの完全な一覧は[[axes.Axes]]にあります。

| 種類 | メソッド |
| --- | --- |
| [2つ組のデータ](ref:basic_plots) | [[~axes.Axes.plot]]、[[~axes.Axes.scatter]]、[[~axes.Axes.bar]]、[[~axes.Axes.step]] |
| [格子状のデータ](ref:array_plots) | [[~axes.Axes.pcolormesh]]、[[~axes.Axes.contour]]、[[~axes.Axes.quiver]]、[[~axes.Axes.streamplot]]、[[~axes.Axes.imshow]] |
| [統計的な分布](ref:stats_plots) | [[~axes.Axes.hist]]、[[~axes.Axes.errorbar]]、[[~axes.Axes.hist2d]]、[[~axes.Axes.pie]]、[[~axes.Axes.boxplot]]、[[~axes.Axes.violinplot]] |
| [不規則な格子のデータ](ref:unstructured_plots) | [[~axes.Axes.tricontour]]、[[~axes.Axes.tripcolor]] |

## Axesのラベルと注釈 {#axes-labelling-and-annotation}

通常は、Axesにxラベル、yラベル、タイトルを付けます。プロットの要素を区別するために、凡例を付けることもよくあります。[[~axes.Axes]]クラスには、これらの注釈を作るメソッドがいくつもあります。

@@3@@

これらのメソッドの使い方は比較的単純ですが、テキストオブジェクトには、*fontsize*、*fontname*、*horizontalalignment*など、多くの[テキストのプロパティ](ref:text_props)を設定できます。凡例はもっと複雑になることがあります。詳しくは[凡例ガイド](ref:legend_guide)を参照してください。

[[~axes.Axes.text]]と[[~axes.Axes.annotate]]を使って、Axesにテキストを追加することもできます。これはかなり高度なものにできます。詳しくは[テキストのプロパティ](ref:text_props)と[注釈](ref:annotations)を参照してください。

## Axesの範囲、スケール、目盛り {#axes-limits-scales-and-ticking}

それぞれのAxesには、2つ（以上）の[[~axis.Axis]]オブジェクトがあり、`matplotlib.axes.Axes.xaxis`プロパティと`matplotlib.axes.Axes.yaxis`プロパティでアクセスできます。これらには非常に多くのメソッドがあるので、Axisを細かくカスタマイズする場合は、[[~axis.Axis]]のAPIを読むと役に立ちます。ただし、Axesクラスには、これらのメソッドのうち最もよく使うもののための補助メソッドがいくつもあります。実際、上で説明した[[~axes.Axes.set_xlabel]]は、[[~Axis.set_label_text]]のための補助メソッドです。

そのほかの重要なメソッドは、軸の範囲（[[~axes.Axes.set_xlim]]、[[~axes.Axes.set_ylim]]）や、もっと基本的な軸のスケールを設定します。たとえば、Axisを対数スケールにし、データの一部を拡大できます。

@@4@@

Axesクラスには、Axisの目盛りとそのラベルを扱う補助メソッドもあります。最も単純なのは[[~axes.Axes.set_xticks]]と[[~axes.Axes.set_yticks]]で、目盛りの位置と、必要ならラベルを手動で設定します。補助目盛りは、[[~axes.Axes.minorticks_on]]と[[~axes.Axes.minorticks_off]]で切り替えられます。

Axesの目盛りと目盛りラベルの多くの点は、[[~axes.Axes.tick_params]]を使って調整できます。たとえば、Axesの下ではなく上にラベルを付け、目盛りを赤、目盛りラベルを緑にするには、次のようにします。

@@5@@

目盛り、スケールの設定、Axisは、これらのAxesのレベルの補助メソッドを超えて、もっと細かくカスタマイズできます。

## Axesのレイアウト {#axes-layout}

データ空間でのプロットの縦横比を設定することが重要な場合があります。これには[[~axes.Axes.set_aspect]]を使います。

@@6@@
