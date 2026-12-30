# 変換のチュートリアル

ほかのグラフィックスのパッケージと同じように、Matplotlibは変換のフレームワークの上に作られており、座標系のあいだを簡単に行き来できます。座標系には、利用者が扱う*data*（データ）座標系、*axes*座標系、*figure*（図）座標系、*display*（表示）座標系があります。描画の95%では、これは裏側で行われるので、意識する必要はありません。しかし、独自の図の生成を突き詰めていくと、これらのオブジェクトを理解しておくことが役立ちます。Matplotlibが用意している既存の変換を再利用したり、独自の変換を作ったりできるからです（[[matplotlib.transforms]]を参照）。下の表は、便利な座標系と、それぞれの説明、それぞれの座標系から*display*座標へ移るための変換オブジェクトをまとめたものです。「変換オブジェクト」の列で、`ax`は[[~matplotlib.axes.Axes]]インスタンス、`fig`は[[~matplotlib.figure.Figure]]インスタンス、`subfigure`は[[~matplotlib.figure.SubFigure]]インスタンスです。

<Anchor id="coordinate-systems" />

| 座標系 | 説明 | その座標系からdisplayへの変換オブジェクト |
| --- | --- | --- |
| *data* | Axesの中のデータの座標系。 | `ax.transData` |
| *axes* | [[~matplotlib.axes.Axes]]の座標系。(0, 0)がAxesの左下、(1, 1)がAxesの右上。 | `ax.transAxes` |
| *subfigure* | [[~figure.SubFigure]]の座標系。(0, 0)がサブ図の左下、(1, 1)がサブ図の右上。図にサブ図がない場合は、`transFigure`と同じ。 | `subfigure.transSubfigure` |
| *figure* | [[~figure.Figure]]の座標系。(0, 0)が図の左下、(1, 1)が図の右上。 | `fig.transFigure` |
| *figure-inches* | インチ単位の[[~figure.Figure]]の座標系。(0, 0)が図の左下、(width, height)がインチ単位での図の右上。 | `fig.dpi_scale_trans` |
| *xaxis*、*yaxis* | 混合座標系。一方の方向にはデータ座標、もう一方の方向にはaxes座標を使う。 | `ax.get_xaxis_transform()`、`ax.get_yaxis_transform()` |
| *display* | 出力そのものの座標系。(0, 0)がウィンドウの左下、(width, height)が「表示単位」での出力の右上。「表示単位」はバックエンドによって異なる。たとえば、Aggはピクセル、SVG/PDFはポイントを使う。 | `None`または[[~transforms.IdentityTransform()]] |

[[~matplotlib.transforms.Transform]]オブジェクトは、変換元と変換先の座標系を知りません。しかし、上の表にあるオブジェクトは、それぞれの座標系の入力を受け取り、それを*display*座標系に変換するように作られています。*display*座標系の「変換オブジェクト」の列が`None`になっているのはこのためで、すでに*display*座標になっているからです。名前と変換先の付け方の決まりは、使える「標準」の座標系と変換を把握するのに役立ちます。

変換は、（[[transforms.Transform.inverted|Transform.inverted]]を使って）自分自身を反転させ、出力の座標系から入力の座標系に戻る変換を生成することもできます。たとえば、`ax.transData`はデータ座標の値をdisplay座標に変換し、`ax.transData.inverted()`は、display座標からデータ座標に変換する[[matplotlib.transforms.Transform]]です。これは、ユーザーインターフェイスからのイベントを処理するときに特に便利です。イベントは通常display空間で起こりますが、マウスのクリックやキーの押下が*data*座標系のどこで起きたかを知りたいからです。

*display*座標でArtistの位置を指定すると、図の`dpi`や大きさが変わったときに、相対的な位置が変わることがある点に注意してください。オブジェクトの位置や大きさが変わりうるので、印刷したり画面の解像度を変えたりするときに混乱のもとになることがあります。そのため、Axesや図に置くArtistの変換は、[[~transforms.IdentityTransform()]]*以外*に設定するのが最も一般的です。[[~axes.Axes.add_artist]]を使ってArtistをAxesに追加したときのデフォルトの変換は`ax.transData`なので、*data*座標で作業し、考えることができ、*display*への変換はMatplotlibに任せられます。

## データ座標 {#data-coordinates}

最もよく使う座標である、*data*座標系から始めましょう。Axesにデータを追加すると、Matplotlibはデータ範囲を更新します。範囲は、[[~matplotlib.axes.Axes.set_xlim]]と[[~matplotlib.axes.Axes.set_ylim]]メソッドで更新するのが最も一般的です。たとえば下の図では、データ範囲は、x軸では0から10まで、y軸では-1から1までです。

@@1@@

`ax.transData`インスタンスを使うと、次のように、1つの点または点の列を、*data*座標系から*display*座標系に変換できます。

@@2@@

[[~matplotlib.transforms.Transform.inverted]]メソッドを使うと、*display*座標から*data*座標に変換する変換を作れます。

@@3@@

このチュートリアルに沿って入力している場合、ウィンドウの大きさやdpiの設定が異なると、*display*座標の正確な値は異なることがあります。同様に、下の図でdisplayとラベルを付けた点も、ドキュメントの図のデフォルトの大きさが違うため、おそらくIPythonのセッションの値とは同じになりません。

@@4@@

:::warning[警告]

上の例のソースコードをGUIバックエンドで実行すると、*data*と*display*の注釈の2つの矢印が、ちょうど同じ点を指していないことがあります。これは、displayの点を計算したのが図を表示する前で、GUIバックエンドが図を作るときに大きさを少し変えることがあるためです。自分で図の大きさを変えると、この影響はもっとはっきりします。*display*空間で作業したいことがめったにないのは、これが1つの大きな理由です。ただし、`'on_draw'`の[[~matplotlib.backend_bases.Event]]に接続すれば、図の描画のときに*figure*座標を更新できます。[イベント処理とピッキング](ref:event-handling)を参照してください。

:::

軸のx方向またはy方向の範囲を変更すると、データ範囲が更新され、変換は新しいdisplayの点を返すようになります。ylimだけを変更すると、変わるのはdisplayのy座標だけで、xlimも変更すると、両方が変わることに注意してください。これについては、あとで[[~matplotlib.transforms.Bbox]]の話をするときに詳しく説明します。

@@5@@

## Axes座標 {#axes-coordinates}

*data*座標系の次に便利な座標系は、おそらく*axes*です。ここでは、点(0, 0)がAxesまたはサブプロットの左下、(0.5, 0.5)が中央、(1.0, 1.0)が右上です。範囲の外の点も参照できるので、(-0.1, 1.1)はAxesの左上の外側にあります。この座標系は、Axesにテキストを置くときにとても便利です。テキストの吹き出しを、Axesの左上などの決まった位置に置き、パンやズームをしてもその位置を動かしたくないことがよくあるからです。次の簡単な例では、4つのパネルを作り、学術誌でよく見るように「A」、「B」、「C」、「D」のラベルを付けます。このようなラベル付けのもっと洗練された方法は、[サブプロットのラベル付け](doc:gallery/text_labels_and_annotations/label_subplots.html)で紹介しています。

@@6@@

*axes*座標系で線やパッチを作ることもできますが、私の経験では、`ax.transAxes`を使ってテキストを置くほうが役に立ちます。それでも、ちょっとした例を紹介します。データ空間にランダムな点をいくつかプロットし、その上に、Axesの中央を中心とし、半径がAxesの4分の1の、半透明の[[~matplotlib.patches.Circle]]を重ねます。Axesが縦横比を保っていない場合（[[~matplotlib.axes.Axes.set_aspect]]を参照）は、楕円に見えます。パンとズームのツールを使って動かすか、データのxlimとylimを手動で変更すると、データは動きますが、円は動きません。円は*data*座標にはなく、常にAxesの中央に留まるからです。

@@7@@

## 混合変換 {#blended-transformations}

*axes*座標と*data*座標を混ぜた*混合*座標空間での描画は、とても便利です。たとえば、yのデータのある領域を強調しながら、データ範囲やパン、ズームの程度などに関係なくx軸の全体にわたる、水平な帯を作れます。実際、このような混合座標の線や帯はとても便利なので、簡単にプロットするための関数が組み込まれています（[[~matplotlib.axes.Axes.axhline]]、[[~matplotlib.axes.Axes.axvline]]、[[~matplotlib.axes.Axes.axhspan]]、[[~matplotlib.axes.Axes.axvspan]]を参照）。ここでは説明のために、混合変換を使って水平な帯を実装します。この方法が使えるのは、通常の直交座標系で見られるような分離可能な変換だけで、[[~matplotlib.projections.polar.PolarAxes.PolarTransform]]のような分離できない変換では使えません。

@@8@@

:::note

xが*data*座標で、yが*axes*座標の混合変換はとても便利なので、Matplotlibが目盛りや目盛りラベルなどの描画のために内部で使っているものを返す補助メソッドがあります。[[matplotlib.axes.Axes.get_xaxis_transform]]と[[matplotlib.axes.Axes.get_yaxis_transform]]です。したがって、上の例の[[~matplotlib.transforms.blended_transform_factory]]の呼び出しは、`get_xaxis_transform`に置き換えられます。

@@9@@

:::

## 物理座標での描画 {#plotting-in-physical-coordinates}

オブジェクトを、プロット上で決まった物理的な大きさにしたいことがあります。ここでは、上と同じ円を物理座標で描きます。対話的に実行すると、図の大きさを変えても、図の左下の角からの円の位置も、円の大きさも変わらず、Axesの縦横比に関係なく円のままであることが分かります。

@@10@@

図の大きさを変えても、円の絶対的な位置は変わらず、円が切り取られます。

@@11@@

もう1つの用途は、物理的な大きさの決まったパッチを、Axesのデータの点の周りに置くことです。ここでは、2つの変換を足し合わせます。1つ目は楕円の大きさを決める拡大縮小を設定し、2つ目は位置を設定します。楕円を原点に置いてから、補助の変換[[~matplotlib.transforms.ScaledTranslation]]を使って、`ax.transData`座標系の正しい場所に移動します。この補助の変換は、次のようにインスタンス化します。

@@12@@

ここで、*xt*と*yt*は平行移動の量で、*scale_trans*は、変換を行うときに、移動量を適用する前に*xt*と*yt*を拡大縮小する変換です。

下の例で、変換にプラス演算子を使っていることに注目してください。このコードは次のことを表しています。まず、拡大縮小の変換`fig.dpi_scale_trans`を適用して、(0, 0)を中心としたまま楕円を適切な大きさにします。次に、データ空間の`xdata[0]`と`ydata[0]`に平行移動します。

対話的に使うと、ズームして軸の範囲を変えても、楕円の大きさは変わりません。

@@13@@

:::note

変換の順序は重要です。ここでは、*先に*display空間で楕円に正しい大きさを与え、それからデータ空間で正しい場所に移動しています。先に`ScaledTranslation`を行うと、`xdata[0]`と`ydata[0]`は、まず*display*座標（200dpiのモニターでは`[ 358.4  475.2]`）に変換され、次にその座標が`fig.dpi_scale_trans`で拡大されます。その結果、楕円の中心は画面のはるか外（つまり`[ 71680.  95040.]`）に出てしまいます。

:::

## オフセット変換を使って影の効果を作る {#using-offset-transforms-to-create-a-shadow-effect}

[[~matplotlib.transforms.ScaledTranslation]]のもう1つの用途は、別の変換から少しずらした新しい変換を作ることです。たとえば、あるオブジェクトを、別のオブジェクトに対して少しずらして置けます。通常、ずらす量は、*data*座標ではなく、ポイントやインチのような物理的な寸法にします。そうすれば、ずれの効果は、ズームの程度やdpiの設定が違っても一定になります。

オフセットの用途の1つは、影の効果を作ることです。1つ目のオブジェクトと同じものを、そのすぐ右下に描き、zorderを調整して、影が先に描かれ、その上に影の元になるオブジェクトが描かれるようにします。

ここでは、上の[[~matplotlib.transforms.ScaledTranslation]]の使い方とは*逆*の順序で変換を適用します。プロットは、まずデータ座標（`ax.transData`）で作られ、次に`fig.dpi_scale_trans`を使って`dx`と`dy`ポイントだけずらされます。（タイポグラフィーでは、1[ポイント](https://en.wikipedia.org/wiki/Point_%28typography%29)は1/72インチです。オフセットをポイントで指定すると、どのdpiの解像度で保存しても、図の見た目は同じになります。）

@@14@@

:::note

dpiとインチによるオフセットはよく使われるので、それを作る特別な補助関数[[matplotlib.transforms.offset_copy]]があります。この関数は、オフセットを加えた新しい変換を返します。したがって、上の例は次のようにも書けます。

@@15@@

:::

## 変換のパイプライン {#the-transformation-pipeline}

このチュートリアルで使ってきた`ax.transData`変換は、*data*座標から*display*座標への変換のパイプラインを構成する、3つの異なる変換を合成したものです。変換のフレームワークはMichael Droettboomが実装しました。極座標や対数のプロットで起こる非線形の投影やスケールを、パンやズームのときに起こる線形のアフィン変換から分離した、きれいなAPIを提供するように配慮されています。これには効率の良さがあります。Axesでのパンやズームはアフィン変換に影響しますが、単純なナビゲーションのイベントでは、計算に時間がかかりうる非線形のスケールや投影を計算しなくて済むことがあるからです。また、アフィン変換の行列を掛け合わせてから、一度に座標に適用することもできます。これは、すべての変換でできるわけではありません。

基本的な分離可能な軸の[[~matplotlib.axes.Axes]]クラスでは、`ax.transData`インスタンスは次のように定義されています。

@@16@@

`transAxes`インスタンスは、上の[Axes座標](#axes-coordinates)で紹介しました。これは、Axesまたはサブプロットの境界ボックスの(0, 0)と(1, 1)の角を、*display*空間に対応付けます。残りの2つの部分を見てみましょう。

`self.transLimits`は、*data*座標から*axes*座標への変換です。つまり、表示範囲のxlimとylimを、Axesの単位空間に対応付けます（そのあと、`transAxes`がその単位空間をdisplay空間に変換します）。実際の動作は次のとおりです。

@@17@@

この変換を反転したものを使うと、単位*axes*座標から*data*座標に戻せます。

@@18@@

最後の部分は`self.transScale`属性で、対数軸など、必要に応じてデータに適用する非線形のスケーリングを担います。Matplotlibの基本的な軸は線形スケールなので、Axesを最初に準備したときは恒等変換に設定されます。しかし、[[~matplotlib.axes.Axes.semilogx]]のような対数スケーリングの関数を呼び出したり、[[~matplotlib.axes.Axes.set_xscale]]でスケールを明示的に対数に設定したりすると、非線形の投影を扱うように`ax.transScale`属性が設定されます。スケールの変換は、対応する`xaxis`と`yaxis`の[[~matplotlib.axis.Axis]]インスタンスのプロパティです。たとえば、`ax.set_xscale('log')`を呼び出すと、xaxisは自分のスケールを[[matplotlib.scale.LogScale]]インスタンスに更新します。

分離できないAxesでは、考慮すべき部分がもう少しあります。特に投影変換です。たとえば、[[matplotlib.projections.polar.PolarAxes]]の`transData`は、一般的な分離可能なAxesのものより複雑です。

@@19@@

`transProjection`は、データ座標（地図データの緯度と経度や、極座標データの半径とシータなど）から、分離可能な直交座標系への投影を扱います。[[matplotlib.projections]]パッケージには、投影の例がいくつもあります。もっと詳しく知る最も良い方法は、それらのパッケージのソースを開いて、自分で投影を作る方法を見ることです。Matplotlibは、拡張可能なAxesと投影をサポートしているからです。Michael Droettboomは、ハンメル図法のAxesを作る、親切なチュートリアルの例を提供しています。[独自の投影](doc:gallery/misc/custom_projection.html)を参照してください。
