# 注釈

注釈（annotation）は、図に表したデータの一部を説明したり、文脈を加えたり、そのほかの形で目立たせたりするグラフィック要素で、多くの場合はテキストです。[[~Axes.annotate]]は、データと注釈の相対的な位置を柔軟に決めるためのさまざまな座標系と、テキストのスタイルを設定するためのさまざまなオプションをサポートしています。Axes.annotateでは、必要に応じてテキストからデータへの矢印も付けられ、矢印のスタイルもさまざまに設定できます。[[~Axes.text]]も単純なテキストの注釈に使えますが、位置やスタイルの設定は[[~Axes.annotate]]ほど柔軟ではありません。

## 基本的な注釈 {#basic-annotation}

注釈では、2つの点を考えます。注釈を付けるデータの位置*xy*と、注釈のテキストの位置*xytext*です。どちらの引数も`(x, y)`のタプルです。

@@1@@

この例では、*xy*（矢印の先端）と*xytext*（テキストの位置）は、どちらもデータ座標です。ほかにもさまざまな座標系を選べます。*xy*と*xytext*の座標系は、*xycoords*と*textcoords*に次の文字列のいずれかを指定して設定します（デフォルトは「data」）。

| 引数 | 座標系 |
| --- | --- |
| 'figure points' | 図の左下隅からのポイント数 |
| 'figure pixels' | 図の左下隅からのピクセル数 |
| 'figure fraction' | (0, 0)が図の左下、(1, 1)が図の右上 |
| 'axes points' | Axesの左下隅からのポイント数 |
| 'axes pixels' | Axesの左下隅からのピクセル数 |
| 'axes fraction' | (0, 0)がAxesの左下、(1, 1)がAxesの右上 |
| 'data' | Axesのデータ座標系を使う |

*textcoords*には、次の文字列も指定できます。

| 引数 | 座標系 |
| --- | --- |
| 'offset points' | xyの値からの（ポイント単位の）オフセット |
| 'offset pixels' | xyの値からの（ピクセル単位の）オフセット |

物理的な座標系（ポイントまたはピクセル）では、原点は図またはAxesの左下です。ポイントは[組版で使うポイント](https://en.wikipedia.org/wiki/Point_(typography))で、1/72インチを表す物理的な単位です。ポイントとピクセルについては、[物理座標でのプロット](ref:transforms-fig-scale-dpi)で詳しく説明しています。

### データに注釈を付ける {#annotating-data}

この例では、テキストの座標を、Axesに対する割合の座標で指定しています。

@@2@@

### Artistに注釈を付ける {#annotating-an-artist}

[[Artist]]インスタンスを*xycoords*に渡すと、そのArtistを基準に注釈の位置を決められます。この場合、*xy*は、Artistのバウンディングボックスに対する割合と解釈されます。

@@3@@

ここでは、注釈は矢印の左下隅を基準にした位置(.5,.5)に置かれ、縦と横の両方でその位置に合わせられます。縦方向では、ラベルが線の上に来るように、下端がその基準点に揃えられています。注釈のArtistを連鎖させる例は、「[注釈の座標系](ref:annotating_coordinate_systems)」の[Artistの節](ref:artist_annotation_coord)を参照してください。

### 矢印付きの注釈 {#annotating-with-arrows}

オプションのキーワード引数*arrowprops*に矢印のプロパティの辞書を指定すると、テキストから注釈を付ける点への矢印を描けます。

| *arrowprops*のキー | 説明 |
| --- | --- |
| width | ポイント単位の矢印の幅 |
| frac | 矢印の長さのうち、矢じりが占める割合 |
| headwidth | ポイント単位の矢じりの底辺の幅 |
| shrink | 先端と根元を、注釈を付ける点とテキストから何パーセントか離す |
| \*\*kwargs | [[matplotlib.patches.Polygon]]の任意のキー。例：`facecolor` |

下の例では、*xycoords*のデフォルトが「data」なので、*xy*の点はデータ座標系です。極座標のAxesでは、これは(theta, radius)の空間です。この例のテキストは、図に対する割合の座標系で配置しています。*horizontalalignment*、*verticalalignment*、*fontsize*などの[[matplotlib.text.Text]]のキーワード引数は、[[~matplotlib.axes.Axes.annotate]]から`Text`インスタンスに渡されます。

@@4@@

矢印を使ったプロットについて詳しくは、[注釈の矢印のカスタマイズ](ref:annotation_with_custom_arrow)を参照してください。

### データに対する相対位置にテキストの注釈を置く {#placing-text-annotations-relative-to-data}

キーワード引数*textcoords*を`'offset points'`または`'offset pixels'`に設定すると、注釈に渡した*xy*からの相対的なオフセットで、注釈の位置を決められます。

@@5@@

注釈は、*xy*の値から1.5ポイント（1.5\*1/72インチ）ずれています。

## 高度な注釈 {#advanced-annotation}

この節を読む前に、[基本的な注釈](ref:annotations-tutorial)、[[~matplotlib.pyplot.text]]、[[~matplotlib.pyplot.annotate]]を読むことをおすすめします。

### 枠で囲んだテキストによる注釈 {#annotating-with-boxed-text}

[[~Axes.text]]は、テキストの周りに枠を描くキーワード引数*bbox*を受け取ります。

@@6@@

引数は、枠のスタイルの名前と、その属性を表すキーワード引数です。現在、次の枠のスタイルが実装されています。

| クラス | 名前 | 属性 |
| --- | --- | --- |
| Circle | `circle` | pad=0.3 |
| DArrow | `darrow` | pad=0.3,head_width=1.5,head_angle=90 |
| Ellipse | `ellipse` | pad=0.3 |
| LArrow | `larrow` | pad=0.3,head_width=1.5,head_angle=90 |
| RArrow | `rarrow` | pad=0.3,head_width=1.5,head_angle=90 |
| Round | `round` | pad=0.3,rounding_size=None |
| Round4 | `round4` | pad=0.3,rounding_size=None |
| Roundtooth | `roundtooth` | pad=0.3,tooth_size=None |
| Sawtooth | `sawtooth` | pad=0.3,tooth_size=None |
| Square | `square` | pad=0.3 |

[![枠のスタイルの一覧](gallery:shapes_and_collections/fancybox_demo)](doc:gallery/shapes_and_collections/fancybox_demo.html)

テキストに関連付けられたパッチオブジェクト（枠）には、次のようにアクセスできます。

@@7@@

戻り値は[[FancyBboxPatch]]です。パッチのプロパティ（facecolor、edgewidthなど）には、通常どおりアクセスし、変更できます。[[FancyBboxPatch.set_boxstyle]]は、枠の形を設定します。

@@8@@

属性の引数は、スタイル名の中でカンマで区切って指定することもできます。

@@9@@

### 独自の枠のスタイルの定義 {#defining-custom-box-styles}

独自の枠のスタイルは、長方形の枠と「変形」の量の両方を指定する引数を受け取り、「変形した」パスを返す関数として実装できます。具体的なシグネチャは、下の`custom_box_style`のとおりです。

ここでは、枠の左側に「矢印」の形を加えた新しいパスを返します。

独自の枠のスタイルは、`bbox=dict(boxstyle=custom_box_style, ...)`を[[Axes.text]]に渡して使えます。

@@10@@

同様に、独自の枠のスタイルは、`__call__`を実装したクラスとして実装することもできます。

このクラスは、`BoxStyle._style_list`辞書に登録できます。登録すると、枠のスタイルを`bbox=dict(boxstyle="registered_name,param=value,...", ...)`のように文字列で指定できます。この登録は内部のAPIに依存しているため、公式にはサポートされていないことに注意してください。

@@11@@

同様に、独自の[[ConnectionStyle]]と独自の[[ArrowStyle]]も定義できます。各クラスがどのように定義されているかは、[[patches]]のソースコードを見てください。

### 注釈の矢印のカスタマイズ {#customizing-annotation-arrows}

*arrowprops*引数を指定すると、*xy*と*xytext*を結ぶ矢印を描けます。矢印だけを描くには、最初の引数に空の文字列を使います。

@@12@@

矢印は、次のように描かれます。

1. *connectionstyle*パラメータの指定に従って、2つの点を結ぶパスが作られる。
2. *patchA*と*patchB*が設定されていれば、それらのパッチを避けるようにパスが切り取られる。
3. パスが、さらに*shrinkA*と*shrinkB*だけ（ピクセル単位で）縮められる。
4. パスが、*arrowstyle*パラメータの指定に従って、矢印のパッチに変形される。

@@13@@

2つの点を結ぶパスの作り方は`connectionstyle`キーで制御し、次のスタイルを使えます。

| 名前 | 属性 |
| --- | --- |
| `angle` | angleA=90,angleB=0,rad=0.0 |
| `angle3` | angleA=90,angleB=0 |
| `arc` | angleA=0,angleB=0,armA=None,armB=None,rad=0.0 |
| `arc3` | rad=0.0 |
| `bar` | armA=0.0,armB=0.0,fraction=0.3,angle=None |

`angle3`と`arc3`の「3」は、できるパスが2次スプラインのセグメント（制御点が3つ）であることを示しています。あとで説明するように、一部の矢印のスタイルのオプションは、結ぶパスが2次スプラインの場合にだけ使えます。

それぞれの接続スタイルの動作を、（限定的に）下の例に示します。（警告：`bar`スタイルの動作は、現在はきちんと定義されておらず、将来変更される可能性があります。）

@@14@@

（切り取って縮めたあとの）結ぶパスは、指定した`arrowstyle`に従って、矢印のパッチに変形されます。

| 名前 | 属性 |
| --- | --- |
| `-` | None |
| `->` | head_length=0.4,head_width=0.2 |
| `-[` | widthB=1.0,lengthB=0.2,angleB=None |
| `\|-\|` | widthA=1.0,widthB=1.0 |
| `-\|>` | head_length=0.4,head_width=0.2 |
| `<-` | head_length=0.4,head_width=0.2 |
| `<->` | head_length=0.4,head_width=0.2 |
| `<\|-` | head_length=0.4,head_width=0.2 |
| `<\|-\|>` | head_length=0.4,head_width=0.2 |
| `fancy` | head_length=0.4,head_width=0.4,tail_width=0.4 |
| `simple` | head_length=0.5,head_width=0.5,tail_width=0.2 |
| `wedge` | tail_width=0.3,shrink_factor=0.5 |

[![矢印のスタイルの一覧](gallery:text_labels_and_annotations/fancyarrow_demo)](doc:gallery/text_labels_and_annotations/fancyarrow_demo.html)

一部の矢印のスタイルは、2次スプラインのセグメントを生成する接続スタイルでしか動作しません。`fancy`、`simple`、`wedge`です。これらの矢印のスタイルでは、接続スタイル「angle3」または「arc3」を使わなければなりません。

注釈の文字列を指定した場合、デフォルトでは、パッチはテキストのbboxパッチに設定されます。

@@15@@

[[~Axes.text]]と同様に、*bbox*引数を使うと、テキストの周りに枠を描けます。

@@16@@

デフォルトでは、始点はテキストの範囲の中央に設定されます。これは`relpos`キーの値で調整できます。値は、テキストの範囲に対して正規化されています。たとえば、(0, 0)は左下隅、(1, 1)は右上隅です。

@@17@@

### Axesの固定位置へのArtistの配置 {#placing-artist-at-anchored-axes-locations}

Artistのクラスには、Axesの固定位置（アンカー）に配置できるものがあります。よくある例は凡例です。この種類のArtistは、[[OffsetBox]]クラスを使って作れます。あらかじめ定義されたいくつかのクラスが、[[matplotlib.offsetbox]]と[[mpl_toolkits.axes_grid1.anchored_artists]]にあります。

@@18@@

キーワード*loc*の意味は、legendコマンドの場合と同じです。

簡単な応用例は、Artist（またはArtistの集まり）のピクセル単位の大きさが、作成するときに分かっている場合です。たとえば、大きさが20ピクセル x 20ピクセル（半径 = 10ピクセル）に固定された円を描きたい場合は、[[~mpl_toolkits.axes_grid1.anchored_artists.AnchoredDrawingArea]]を利用できます。インスタンスは描画領域の大きさを（ピクセル単位で）指定して作り、描画領域には任意のArtistを追加できます。描画領域に追加したArtistの範囲は、描画領域そのものの配置には関係しないことに注意してください。関係するのは、最初の大きさだけです。

描画領域に追加するArtistには、変換を設定しないでください（上書きされます）。また、これらのArtistの寸法はピクセル座標と解釈されます。つまり、下の例の円の半径は、それぞれ10ピクセルと5ピクセルです。

@@19@@

Artistをデータ座標（または、キャンバスのピクセル以外の座標）に合わせて拡大縮小したい場合もあります。その場合は、[[~mpl_toolkits.axes_grid1.anchored_artists.AnchoredAuxTransformBox]]クラスを使えます。これは[[~mpl_toolkits.axes_grid1.anchored_artists.AnchoredDrawingArea]]に似ていますが、Artistの範囲が、指定された変換に従って描画時に決まる点が異なります。

下の例の楕円の幅と高さは、データ座標の0.1と0.4に相当し、Axesの表示範囲が変わると自動的に拡大縮小されます。

@@20@@

親のAxesやアンカーの点を基準にArtistを固定するもう1つの方法は、[[AnchoredOffsetbox]]の*bbox_to_anchor*引数を使うことです。このArtistは、[[HPacker]]と[[VPacker]]を使って、別のArtistを基準に自動的に配置できます。

@@21@@

[[Legend]]とは異なり、`bbox_transform`のデフォルトは[[IdentityTransform]]であることに注意してください。

### 注釈としてのArtistの使用 {#using-an-artist-as-an-annotation}

[[AnnotationBbox]]は、[[OffsetBox]]コンテナのArtistを注釈として使います。これらの注釈の位置は、ほかの注釈の方法と同じ座標系を使って決められます。ほかの例は、[AnnotationBboxのデモ](doc:gallery/text_labels_and_annotations/demo_annotation_box.html)を参照してください。

@@22@@

## 注釈の座標系 {#coordinate-systems-for-annotations}

Matplotlibの注釈は、いくつかの種類の座標系をサポートしています。[基本的な注釈](ref:annotations-tutorial)の例では、`data`座標系を使いました。より高度な選択肢には、次のものがあります。

### [[Transform]]インスタンス {#transform-instance}

変換は、座標を別の座標系（通常はdisplay座標系）に対応付けます。詳しい説明は、[変換のチュートリアル](ref:transforms_tutorial)を参照してください。ここでは、Transformオブジェクトを、対応する点の座標系を識別するために使います。たとえば、`Axes.transAxes`変換は、Axes座標を基準に注釈の位置を決めます。したがって、これを使うことは、座標系を「axes fraction」に設定することと同じです。

@@23@@

よく使うもう1つの[[Transform]]インスタンスは、`Axes.transData`です。この変換は、Axesに描画されたデータの座標系です。この例では、2つのAxesの関連するデータ点のあいだに矢印を描くために使っています。この場合、注釈はデータ点を結ぶものなので、空のテキストを渡しています。

@@24@@

### [[Artist]]インスタンス {#artist-instance}

*xy*の値（または*xytext*）は、Artistのバウンディングボックス（bbox）に対する割合の座標と解釈されます。

@@25@@

*an2*が描画される前に、座標のArtist（この例の*an1*）の範囲が必ず決まっているようにしなければならないことに注意してください。通常これは、*an2*を*an1*よりあとに描画する必要があることを意味します。すべてのバウンディングボックスの基底クラスは、[[BboxBase]]です。

### [[BboxBase]]の[[Transform]]を返す呼び出し可能オブジェクト {#callable-that-returns-transform-of-bboxbase}

レンダラーのインスタンスを唯一の引数として受け取り、[[Transform]]または[[BboxBase]]を返す呼び出し可能オブジェクトです。たとえば、[[Artist.get_window_extent]]の戻り値はbboxなので、この方法は、（2）のArtistを渡す方法と同じです。

@@26@@

[[Artist.get_window_extent]]は、Axesオブジェクトのバウンディングボックスなので、座標系をaxes fractionに設定するのと同じです。

@@27@@

### 混合座標の指定 {#blended-coordinate-specification}

座標の指定を2つ組み合わせたものです。1つ目がx座標、2つ目がy座標に使われます。たとえば、次の例では、x=0.5はデータ座標、y=1は正規化されたAxes座標です。

@@28@@

混合座標の指定には、サポートしているどの座標系も使えます。たとえば、「Anchored to 1 & 2」というテキストは、2つの[[Text]] Artistを基準に配置されています。

@@29@@

### [[text.OffsetFrom]] {#text-offsetfrom}

注釈を付ける点ではなく、別の点やArtistからの「offset points」で注釈の位置を指定したい場合があります。[[text.OffsetFrom]]は、そのような場合のためのヘルパーです。

@@30@@

## テキスト以外の注釈 {#non-text-annotations}

### ConnectionPatchの使用 {#using-connectionpatch}

[[ConnectionPatch]]は、テキストのない注釈のようなものです。ほとんどの状況では[[~Axes.annotate]]で十分ですが、異なるAxesの点を結びたい場合は[[ConnectionPatch]]が便利です。たとえば、ここでは、`ax1`のデータ座標の点*xy*を、`ax2`のデータ座標の点*xy*に結びます。

@@31@@

ここでは、[[ConnectionPatch]]を、どちらかのAxesではなく、（[[~Figure.add_artist]]を使って）*図*に追加しました。こうすると、ConnectionPatchのArtistが必ず両方のAxesの上に描かれます。また、[constrained_layout](ref:constrainedlayout_guide)を使ってAxesを配置する場合にも必要です。

### Axes間のズーム効果 {#zoom-effect-between-axes}

[[mpl_toolkits.axes_grid1.inset_locator]]は、2つのAxesを互いに結ぶのに便利な、いくつかのパッチのクラスを定義しています。

[![2つのAxesを結ぶズーム効果](gallery:subplots_axes_and_figures/axes_zoom_effect)](doc:gallery/subplots_axes_and_figures/axes_zoom_effect.html)

この図のコードは[Axesのズーム効果](doc:gallery/subplots_axes_and_figures/axes_zoom_effect.html)にあります。[変換のチュートリアル](ref:transforms_tutorial)の内容をよく知っていることが望まれます。
