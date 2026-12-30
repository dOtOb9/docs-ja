# axes_grid1ツールキット

[[axes_grid1]]は、次の機能を提供します。

- ヘルパークラス（[ImageGrid](#imagegrid)、[RGBAxes](#rgbaxes)、[AxesDivider](#axesdivider)）。追加の制約（カラーバーと画像の高さを合わせる、画像のあいだのパディングを固定するなど）を満たしながら、縦横比を固定した画像を表示するAxesのレイアウトを簡単にする。
- [ParasiteAxes](#parasiteaxes)（twinx/twinyのような機能。同じAxesに、（yのスケールが違うなどの）異なるデータを描画できる）。
- [AnchoredArtists](#anchoredartists)（凡例のように、固定した位置に置かれる独自のArtist）。

[![AxesGridのデモ](gallery:axes_grid1/demo_axes_grid)](doc:gallery/axes_grid1/demo_axes_grid.html)

## axes_grid1 {#axes-grid1}

### ImageGrid {#imagegrid}

Matplotlibでは、Axesの位置と大きさは通常、正規化された図の座標（0 = 左下、1 = 右上）で指定します。そのため、画像のあいだに固定の（絶対的な）パディングを入れるのは困難です。[[~axes_grid1.axes_grid.ImageGrid]]を使うと、このようなパディングを実現できます。APIの詳しい情報は、そのドキュメントを参照してください。

[![ImageGridの簡単な例](gallery:axes_grid1/simple_axesgrid)](doc:gallery/axes_grid1/simple_axesgrid.html)

- 各Axesの位置は、（Axesのアスペクトのように）グリッド全体の大きさが指定した長方形に収まるように、描画時に決まります（[AxesDivider](#axesdivider)を参照）。この例では、図の大きさを変えても、Axesのあいだのパディングは固定されたままであることに注目してください。

- 同じ列のAxesはx軸を共有し、同じ行のAxesはy軸を共有します（[[~Axes.sharex]]、[[~Axes.sharey]]の意味で）。さらに、同じ列のAxesはすべて同じ幅、同じ行のAxesはすべて同じ高さになります。これらの幅と高さは、Axesの表示範囲（xlimまたはylim）に比例して拡大縮小されます。

  [![表示範囲に比例した大きさのImageGrid](gallery:axes_grid1/simple_axesgrid2)](doc:gallery/axes_grid1/simple_axesgrid2.html)

下の例は、ImageGridでできることを示しています。

[![ImageGridのさまざまな例](gallery:axes_grid1/demo_axes_grid)](doc:gallery/axes_grid1/demo_axes_grid.html)

### AxesDividerクラス {#axesdivider-class}

ImageGrid（と、下で説明するRGBAxes）は、裏側で[[~axes_grid1.axes_divider.AxesDivider]]を利用しています。その役割は、描画時にAxesの位置を計算することです。

通常、利用者が[[~axes_grid1.axes_divider.AxesDivider]]を呼び出して、dividerのインスタンスを直接作る必要はありません。代わりに[[~axes_grid1.axes_divider.make_axes_locatable]]を使うと、Axesのdividerを作れます。

@@1@@

そのあとは[[AxesDivider.append_axes]]を使って、元のAxesの指定した側（「left」、「right」、「top」、「bottom」）に新しいAxesを作れます。

### 高さ（または幅）がメインのAxesと連動するカラーバー {#colorbar-whose-height-or-width-is-in-sync-with-the-main-axes}

[![AxesDividerを使ったカラーバー](gallery:axes_grid1/demo_colorbar_with_axes_divider)](doc:gallery/axes_grid1/demo_colorbar_with_axes_divider.html)

#### AxesDividerを使ったscatter_hist.py {#scatter-hist-py-with-axesdivider}

[ヒストグラム付きの散布図](doc:gallery/lines_bars_and_markers/scatter_hist.html)の例は、[[~axes_grid1.axes_divider.make_axes_locatable]]を使って次のように書き直せます。

@@2@@

ソースコードの全体は、下の図のリンク先を参照してください。

[![位置を調整できるAxesを使った、ヒストグラム付きの散布図](gallery:axes_grid1/scatter_hist_locatable_axes)](doc:gallery/axes_grid1/scatter_hist_locatable_axes.html)

AxesDividerを使った[この例](doc:gallery/axes_grid1/scatter_hist_locatable_axes.html)には、Matplotlibの元の[ヒストグラム付きの散布図](doc:gallery/lines_bars_and_markers/scatter_hist.html)と比べて、いくつかの利点があります。たとえば、x軸やy軸を共有していても、散布図の縦横比を設定できます。

### ParasiteAxes {#parasiteaxes}

ParasiteAxesは、ホストのAxesと位置が同じAxesです。位置は描画時に調整されるので、（画像の場合など）ホストの位置が変わっても機能します。

ほとんどの場合、まずホストのAxesを作ります。ホストのAxesには、ParasiteAxesを作るために使えるメソッドがいくつかあります。`twinx`、`twiny`（matplotlibの`twinx`、`twiny`に似ています）、`twin`です。`twin`は、ホストのAxesとParasiteAxesのデータ座標のあいだを対応付ける、任意の変換を受け取ります。ParasiteAxesの`draw`メソッドが呼び出されることはありません。代わりに、ホストのAxesが、ParasiteAxesのArtistを集めて、ホストのAxesに属しているかのように描画します。つまり、ParasiteAxesのArtistはホストのAxesのArtistと統合され、zorderに従って描画されます。ホストのAxesとParasiteAxesは、Axesの動作の一部を変更します。たとえば、プロットの線のカラーサイクルは、ホストとParasiteAxesのあいだで共有されます。また、ホストでlegendコマンドを使うと、ParasiteAxesの線を含む凡例が作られます。ホストのAxesを作るには、`host_subplot`コマンドまたは`host_axes`コマンドを使えます。

#### 例1：twinx {#example-1-twinx}

[![twinxを使ったParasiteAxesの例](gallery:axes_grid1/parasite_simple)](doc:gallery/axes_grid1/parasite_simple.html)

#### 例2：twin {#example-2-twin}

変換の引数のない`twin`は、ParasiteAxesのデータの変換がホストと同じであると仮定します。これは、上（または右）の軸で、下（または左）の軸とは異なる目盛りの位置、目盛りラベル、目盛りのフォーマッターを使いたい場合に便利です。

@@3@@

[![上の軸に別の目盛りを付けた図](gallery:axes_grid1/simple_axisline4)](doc:gallery/axes_grid1/simple_axisline4.html)

twinを使った、より高度な例です。ホストのAxesのxの範囲を変えると、それに応じてParasiteAxesのxの範囲も変わることに注目してください。

[![変換を指定したtwinの例](gallery:axes_grid1/parasite_simple2)](doc:gallery/axes_grid1/parasite_simple2.html)

### AnchoredArtists {#anchoredartists}

[[axes_grid1.anchored_artists]]は、凡例のように、位置が（Axesの）bboxに固定されるArtistの集まりです。これらのArtistは[[offsetbox.OffsetBox]]から派生しており、Artistはキャンバス座標で描画する必要があります。任意の変換も限定的にサポートしています。たとえば、下の例の楕円の幅と高さは、データ座標での値です。

[![固定した位置に置いたArtistの例](gallery:axes_grid1/simple_anchored_artists)](doc:gallery/axes_grid1/simple_anchored_artists.html)

### InsetLocator {#insetlocator}

:::info[関連項目]
メインのライブラリの[[Axes.inset_axes]]と[[Axes.indicate_inset_zoom]]。
:::

[[axes_grid1.inset_locator]]は、AnchoredArtistと同じように、親のAxesの固定した位置に挿入図のAxesを置くための、ヘルパークラスと関数を提供します。

[[inset_locator.inset_axes]]は、大きさが固定か、親のAxesに対して一定の割合の、挿入図のAxesを作ります。

@@4@@

これは、幅が親のAxesの30%で、高さが1インチに固定された、挿入図のAxesを作ります。

[[inset_locator.zoomed_inset_axes]]は、データのスケールが親のAxesのスケールにある係数を掛けたものになる、挿入図のAxesを作ります。次に例を示します。

@@5@@

これは、データのスケールが親のAxesの半分の、挿入図のAxesを作ります。これは、拡大した領域を親のAxesの上に示すのに便利です。

[![挿入図のAxesの例](gallery:axes_grid1/inset_locator_demo)](doc:gallery/axes_grid1/inset_locator_demo.html)

[[inset_locator.mark_inset]]を使うと、挿入図のAxesが表す領域の位置に印を付けられます。

[![挿入図の領域に印を付けた例](gallery:axes_grid1/inset_locator_demo2)](doc:gallery/axes_grid1/inset_locator_demo2.html)

### RGBAxes {#rgbaxes}

RGBAxesは、RGBの合成画像を手軽に表示するためのヘルパークラスです。ImageGridと同じように、Axesの位置は、Axesの占める領域が指定した長方形に収まるように調整されます。また、各Axesのxaxisとyaxisは共有されます。

@@6@@

[![RGBの合成画像と各成分の画像](gallery:axes_grid1/demo_axes_rgb)](doc:gallery/axes_grid1/demo_axes_rgb.html)

## AxesDivider {#axesdivider}

[[mpl_toolkits.axes_grid1.axes_divider]]モジュールは、一連の画像のAxesの位置を描画時に調整するための、ヘルパークラスを提供します。

- [[~mpl_toolkits.axes_grid1.axes_size]]は、各Axesの大きさを決めるために使う、単位のクラスを提供します。たとえば、固定の大きさを指定できます。

- [[~mpl_toolkits.axes_grid1.axes_divider.Divider]]は、Axesの位置を計算するクラスです。指定された長方形の領域を、いくつかの領域に分割します。Dividerは、分割の基準になる横方向と縦方向の大きさのリストを設定して初期化します。そのあと、[[~mpl_toolkits.axes_grid1.axes_divider.Divider.new_locator]]を使います。これは、Axesのaxes_locatorの設定に使える呼び出し可能オブジェクトを返します。

ここでは、次のレイアウトを実現する方法を示します。Axesを3x4のグリッドに配置したいとします（[[Divider]]の行のインデックスは、グリッドの*下*（！）から始まることに注意してください）。

@@7@@

一番下の行の高さは2（インチ）に固定し、上の2行の高さの比は2（中央）対3（上）にします。（たとえば、グリッドの大きさが7インチなら、下の行は2インチ、中央の行も2インチ、上の行は3インチになります。）

これらの制約は、[[~mpl_toolkits.axes_grid1.axes_size]]モジュールのクラスを使って、次のように指定します。

@@8@@

（より一般的には、[[~mpl_toolkits.axes_grid1.axes_size]]のクラスは、相対的な大きさと絶対的な大きさという2つの浮動小数点数の組を返す`get_size(renderer)`メソッドを定義しています。`Fixed(2).get_size(renderer)`は`(0, 2)`を返し、`Scaled(2).get_size(renderer)`は`(2, 0)`を返します。）

これらの制約を使って、[[Divider]]オブジェクトを初期化します。

@@9@@

次に、[[Divider.new_locator]]を使って、グリッドの特定の項目に対する、Axesのロケーターの呼び出し可能オブジェクトを作ります。

@@10@@

そして、これがAxesの位置を決めるようにします。

@@11@@

このAxesのロケーターの呼び出し可能オブジェクトは、1列目、2行目のセルの位置と大きさを返します。

複数のセルにまたがるロケーターは、たとえば次のようにして作れます。

@@12@@

次の例を参照してください。

[![Dividerを使った簡単なレイアウト](gallery:axes_grid1/simple_axes_divider1)](doc:gallery/axes_grid1/simple_axes_divider1.html)

各Axesの大きさを、xまたはyのデータの範囲に応じて調整することもできます（AxesXとAxesY）。

[![データの範囲に応じて大きさを決めたレイアウト](gallery:axes_grid1/simple_axes_divider3)](doc:gallery/axes_grid1/simple_axes_divider3.html)
