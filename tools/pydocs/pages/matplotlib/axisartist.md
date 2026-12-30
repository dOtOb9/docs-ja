# axisartistツールキット

:::warning[警告]
*axisartist*は、（Matplotlibの元のAxesクラスから派生した）独自のAxesクラスを使います。その副作用として、一部のコマンド（ほとんどは目盛り関係）が動作しません。
:::

*axisartist*には、曲線のグリッド（たとえば天文学の世界座標系）をサポートするための独自のAxesクラスが入っています。Matplotlibの元のAxesクラスは、Axes.xaxisとAxes.yaxisを使って目盛りや目盛り線などを描画します。それに対してaxisartistは、曲線座標系の目盛りや目盛り線などを扱える、特別なArtist（AxisArtist）を使います。

[![曲線座標系の中の浮動軸](gallery:axisartist/demo_floating_axis)](doc:gallery/axisartist/demo_floating_axis.html)

特別なArtistを使うため、Axes.xaxisとAxes.yaxisに対して動作するMatplotlibのコマンドの中には、動作しないものがあります。

## axisartist {#axisartist}

*axisartist*モジュールは、独自の（そして、とても実験的な）Axesクラスを提供します。このクラスでは、各軸（左、右、上、下）に、軸の線、目盛り、目盛りラベル、ラベルの描画を担当する別々のArtistが関連付けられています。独自の軸を作ることもできます。独自の軸は、Axes座標の固定した位置か、データ座標の固定した位置を通るようにできます（後者では、表示範囲が変わると軸が動きます）。

このAxesクラスでは、デフォルトでxaxisとyaxisが非表示になっており、「left」、「right」、「bottom」、「top」の4つの軸のスパインの描画を担当する、4つの追加のArtistがあります。これらには、ax.axis["left"]、ax.axis["right"]のようにアクセスします。つまり、ax.axisはArtistを格納した辞書です（ax.axisは引き続き呼び出し可能なメソッドでもあり、Matplotlibの元のAxes.axisメソッドとして動作することに注意してください）。

Axesを作るには、次のようにします。

@@1@@

サブプロットを作るには、次のようにします。

@@2@@

たとえば、次のようにすると、右と上のスパインを非表示にできます。

@@3@@

[![右と上のスパインを非表示にした図](gallery:axisartist/simple_axisline3)](doc:gallery/axisartist/simple_axisline3.html)

横軸を追加することもできます。たとえば、（データ座標で）y=0の位置に横軸を置けます。

@@4@@

[![y=0の位置に横軸を追加した図](gallery:axisartist/simple_axisartist1)](doc:gallery/axisartist/simple_axisartist1.html)

または、オフセットの付いた固定軸を追加できます。

@@5@@

### ParasiteAxesと組み合わせたaxisartist {#axisartist-with-parasiteaxes}

axes_grid1ツールキットのほとんどのコマンドは、キーワード引数axes_classを受け取ることができ、指定したクラスのAxesを作ります。たとえば、axisartist.Axesを使ってホストのサブプロットを作るには、次のようにします。

@@6@@

次に、ParasiteAxesを使った例を示します。

[![ParasiteAxesを使った、複数の縦軸のある図](gallery:axisartist/demo_parasite_axes2)](doc:gallery/axisartist/demo_parasite_axes2.html)

### 曲線のグリッド {#curvilinear-grid}

AxisArtistモジュールの動機は、曲線のグリッドと目盛りをサポートすることです。

[![曲線のグリッドの例](gallery:axisartist/demo_curvelinear_grid)](doc:gallery/axisartist/demo_curvelinear_grid.html)

### 浮動Axes {#floating-axes}

AxisArtistは、外側の軸が浮動軸として定義された、浮動Axes（Floating Axes）もサポートしています。

[![浮動Axesの例](gallery:axisartist/demo_floating_axes)](doc:gallery/axisartist/demo_floating_axes.html)

## axisartistの名前空間 {#axisartist-namespace}

*axisartist*の名前空間には、派生したAxesの実装が入っています。最も大きな違いは、軸の線、目盛り、目盛りラベル、軸ラベルの描画を担当するArtistが、MatplotlibのAxisクラスから分離されていることです。元のMatplotlibのAxisクラスは、Artistというよりはるかに多くのものです。この変更の強い動機は、曲線のグリッドをサポートすることでした。mpl_toolkits.axisartist.AxesがMatplotlibの元のAxesと異なる点を、いくつか次に示します。

- 軸の要素（軸の線（スパイン）、目盛り、目盛りラベル、軸ラベル）は、AxisArtistインスタンスが描画します。Axisとは異なり、左、右、上、下の軸は別々のArtistが描画します。それぞれの目盛りの位置と目盛りラベルは、異なっていてもかまいません。

- グリッド線は、Gridlinesインスタンスが描画します。この変更の動機は、曲線座標ではグリッド線が軸の線と交わらないことがある（つまり、関連する目盛りがない）ことです。元のAxesクラスでは、グリッド線は目盛りに結び付いています。

- 目盛り線は、必要なら（グリッド線に沿って）回転できます。

まとめると、これらの変更はすべて、次のものをサポートするためでした。

- 曲線のグリッド
- 浮動軸

[![曲線座標系の中の浮動軸](gallery:axisartist/demo_floating_axis)](doc:gallery/axisartist/demo_floating_axis.html)

*mpl_toolkits.axisartist.Axes*クラスは*axis*属性を定義しています。これは、AxisArtistインスタンスの辞書です。デフォルトでは、この辞書には4つのAxisArtistインスタンスがあり、左、右、下、上の軸の描画を担当します。

xaxis属性とyaxis属性も引き続き使えますが、非表示に設定されています。軸の描画には別のArtistが使われるので、Matplotlibの軸関係のメソッドの中には、効果がないものがあります。AxisArtistインスタンスに加えて、mpl_toolkits.axisartist.Axesには*gridlines*属性（Gridlines）があり、名前のとおりグリッド線を描画します。

AxisArtistとGridlinesはどちらも、目盛りとグリッドの位置の計算を、GridHelperクラスのインスタンスに任せています。mpl_toolkits.axisartist.Axesクラスは、グリッドヘルパーとしてGridHelperRectlinearを使います。GridHelperRectlinearクラスは、Matplotlibの元のAxesの*xaxis*と*yaxis*のラッパーで、Matplotlibの元のAxesと同じように動作することを意図しています。たとえば、set_ticksメソッドなどを使った目盛りの位置の変更は、期待どおりに動作するはずです。しかし、Artistのプロパティ（色など）の変更は、一般には動作しません。ただし、よく変更される一部の属性（色など）は反映されるように、ある程度の工夫がされています。

## AxisArtist {#axisartist-class}

AxisArtistは、次の属性を持ち、目盛りやラベルなどを描画する、コンテナのArtistと考えられます。

- line
- major_ticks、major_ticklabels
- minor_ticks、minor_ticklabels
- offsetText
- label

### line {#line}

Line2Dクラスから派生しています。スパインの線の描画を担当します。

### major_ticks、minor_ticks {#major-ticks-minor-ticks}

Line2Dクラスから派生しています。目盛りはマーカーであることに注意してください。

### major_ticklabels、minor_ticklabels {#major-ticklabels-minor-ticklabels}

Textから派生しています。Text Artistのリストではなく、（コレクションに似た）1つのArtistであることに注意してください。

### axislabel {#axislabel}

Textから派生しています。

## デフォルトのAxisArtist {#default-axisartists}

デフォルトでは、次の4つの軸のArtistが定義されています。

@@7@@

上と右の軸の目盛りラベルと軸ラベルは、非表示に設定されています。

たとえば、下のx軸のmajor_ticklabelsの色の属性を変えたい場合は、次のようにします。

@@8@@

同様に、目盛りラベルを非表示にするには、次のようにします。

@@9@@

AxisArtistには、目盛り、目盛りラベル、ラベルの表示を制御するヘルパーメソッドがあります。目盛りラベルを非表示にするには、次のようにします。

@@10@@

目盛り、目盛りラベル、（軸の）ラベルをすべて非表示にするには、次のようにします。

@@11@@

目盛り以外をすべて非表示にするには、次のようにします。

@@12@@

（軸の）ラベル以外をすべて表示するには、次のようにします。

@@13@@

ax.axisの\_\_getitem\_\_メソッドは、複数の軸の名前を受け取れます。たとえば、「top」と「right」の軸の目盛りラベルを表示するには、次のようにします。

@@14@@

`ax.axis["top", "right"]`は、上のコードを下のようなコードに置き換える、単純なプロキシオブジェクトを返すことに注意してください。

@@15@@

そのため、forループの中の戻り値はすべて無視されます。単純なメソッドの呼び出し以外には使わないでください。

リストのインデックスと同じように、「:」はすべての項目を意味します。たとえば、次のコードは、

@@16@@

すべての軸の目盛りの色を変えます。

## ハウツー {#howto}

1. 目盛りの位置とラベルを変更する。

   Matplotlibの元のAxesと同じです。

   @@17@@

2. 色などの軸のプロパティを変更する。

   対応するArtistのプロパティを変更します。たとえば、目盛りラベルの色を変えるには、次のようにします。

   @@18@@

3. 複数の軸の属性を変更するには、次のようにします。

   @@19@@

   すべての軸の属性を変更するには、次のようにします。

   @@20@@

4. 目盛りの大きさ（長さ）を変えるには、`axis.major_ticks.set_ticksize`を使います。

   目盛りの向きを変えるには、`axis.major_ticks.set_tick_direction`を使います。

   目盛りと目盛りラベルのあいだのパディングを変えるには、`axis.major_ticklabels.set_pad`を使います。

   目盛りラベルと軸ラベルのあいだのパディングを変えるには、`axis.label.set_pad`を使います。

## TickLabelsの回転と配置 {#rotation-and-alignment-of-ticklabels}

これも標準のMatplotlibとはかなり異なり、混乱することがあります。目盛りラベルを回転したいときは、まず「set_axis_direction」メソッドの使用を検討してください。

@@21@@

[![set_axis_directionで目盛りラベルの向きを変えた図](gallery:axisartist/simple_axis_direction01)](doc:gallery/axisartist/simple_axis_direction01.html)

set_axis_directionのパラメータは、["left", "right", "bottom", "top"]のいずれかです。

向きについて、背景にある考え方をいくつか理解しておく必要があります。

- 基準の向きがあり、座標が増える軸の線の向きとして定義されます。たとえば、左のx軸の基準の向きは、下から上です。

  目盛り、目盛りラベル、軸ラベルの向き、テキストの角度、配置は、基準の向きに対して決まります。

- *label_direction*と*ticklabel_direction*は、基準の向きの右側（+）か左側（-）のどちらかです。

- 目盛りは、デフォルトで、目盛りラベルと反対の向きに描かれます。

- 目盛りラベルとラベルのテキストの回転は、それぞれ*ticklabel_direction*と*label_direction*を基準に決まります。目盛りラベルとラベルの回転は、アンカーに固定されます。

[![軸の向きと、ラベルの向きの関係](gallery:axisartist/axis_direction)](doc:gallery/axisartist/axis_direction.html)

一方、「axis_direction」という考え方もあります。これは、「bottom」、「left」、「top」、「right」のそれぞれの軸に対する、上のプロパティのデフォルト設定です。

`axislabel`のプロパティのデフォルト

| 基準の向き | ラベルの向き | ラベルの回転 | 横の配置 | 縦の配置 |
| --- | --- | --- | --- | --- |
| left | '-' | 180 | right | center |
| bottom | '+' | 0 | center | top |
| right | '+' | 0 | right | center |
| top | '-' | 180 | center | bottom |

`ticklabel`のプロパティのデフォルト

| 基準の向き | ラベルの向き | ラベルの回転 | 横の配置 | 縦の配置 |
| --- | --- | --- | --- | --- |
| left | '-' | 90 | right | center |
| bottom | '+' | 0 | center | baseline |
| right | '+' | -90 | right | center |
| top | '-' | 180 | center | baseline |

そして、「set_axis_direction("top")」は、テキストの回転などを、「top」の軸に適した設定に調整することを意味します。軸の向きの考え方は、曲線の軸を見るとより分かりやすくなります。

[![曲線の軸での軸の向き](gallery:axisartist/demo_axis_direction)](doc:gallery/axisartist/demo_axis_direction.html)

axis_directionは、AxisArtistのレベルでも、その子のArtist（目盛り、目盛りラベル、軸ラベル）のレベルでも調整できます。次のコードは、

@@22@@

「left」の軸に関連付けられたすべてのArtistのaxis_directionを変えます。それに対して、次のコードは、

@@23@@

major_ticklabelsのaxis_directionだけを変えます。AxisArtistのレベルでのset_axis_directionは、ticklabel_directionとlabel_directionを変えますが、目盛り、目盛りラベル、軸ラベルのaxis_directionを変えても、それらには影響しないことに注意してください。

目盛りをAxesの外側に、目盛りラベルを内側に置きたい場合は、[[AxisArtist.invert_ticklabel_direction]]を使います。

@@24@@

関連するメソッドに[[Ticks.set_tick_direction]]があります。これは、目盛りの向きを「in」（内向き）、「out」（外向き）、「inout」（中央で軸と交わる）にできます。

@@25@@

[![目盛りの向きを変えた図](gallery:axisartist/simple_axis_direction03)](doc:gallery/axisartist/simple_axis_direction03.html)

まとめると、次のようになります。

- AxisArtistのメソッド

  - [[~AxisArtist.set_axis_direction]]：「left」、「right」、「bottom」、「top」のいずれか
  - [[~AxisArtist.set_ticklabel_direction]]：「+」または「-」
  - [[~AxisArtist.set_axislabel_direction]]：「+」または「-」
  - [[~AxisArtist.invert_ticklabel_direction]]

- Ticksのメソッド（major_ticksとminor_ticks）

  - [[~Ticks.set_tick_direction]]：「in」、「out」、「inout」のいずれか
  - [[~Ticks.set_ticksize]]：ポイント単位の大きさ

- TickLabelsのメソッド（major_ticklabelsとminor_ticklabels）

  - [[~TickLabels.set_axis_direction]]：「left」、「right」、「bottom」、「top」のいずれか
  - [[~Text.set_rotation]]：基準の向きに対する角度
  - [[~Text.set_horizontalalignment]]と[[~Text.set_verticalalignment]]：下を参照

- AxisLabelのメソッド（label）

  - [[~AxisLabel.set_axis_direction]]：「left」、「right」、「bottom」、「top」のいずれか
  - [[~Text.set_rotation]]：基準の向きに対する角度
  - [[~Text.set_horizontalalignment]]と[[~Text.set_verticalalignment]]

### 目盛りラベルの配置の調整 {#adjusting-ticklabels-alignment}

TickLabelsの配置は、特別に扱われます。下の図を参照してください。

[![目盛りラベルの配置の例](gallery:axisartist/demo_ticklabel_alignment)](doc:gallery/axisartist/demo_ticklabel_alignment.html)

### パディングの調整 {#adjusting-pad}

目盛りと目盛りラベルのあいだのパディングを変えるには、次のようにします。

@@26@@

目盛りラベルと軸ラベルのあいだのパディングを変えるには、次のようにします。

@@27@@

[![パディングを変えた図](gallery:axisartist/simple_axis_pad)](doc:gallery/axisartist/simple_axis_pad.html)

## GridHelper {#gridhelper}

曲線座標を実際に定義するには、独自のグリッドヘルパーを使う必要があります。グリッドヘルパークラスの汎用版が用意されており、ほとんどの場合はこのクラスで十分なはずです。利用者は、曲線座標から（直線の）画像座標への変換と、その逆変換を定義する、2つの関数を用意できます。目盛りとグリッドは曲線座標に対して描かれますが、Axesそのもののデータの変換（ax.transData）は、引き続き直線の（画像の）座標であることに注意してください。

@@28@@

代わりに、MatplotlibのTransformインスタンスを使うこともできます（ただし、逆変換が定義されていなければなりません）。曲線座標系の座標の範囲は、制限されていたり、周期があったりすることがよくあります。そのような場合は、さらにカスタマイズしたグリッドヘルパーが必要です。

@@29@@

ここでも、Axesの*transData*は引き続き直線の座標（画像座標）です。2つの座標の変換を手動で行うことも、便利なParasiteAxesを使うこともできます。

@@30@@

[![曲線のグリッドの例](gallery:axisartist/demo_curvelinear_grid)](doc:gallery/axisartist/demo_curvelinear_grid.html)

## FloatingAxis {#floatingaxis}

浮動軸（floating axis）は、データ座標の1つが固定された軸です。つまり、その位置はAxes座標では固定されておらず、Axesのデータの範囲が変わると変わります。浮動軸は*new_floating_axis*メソッドで作れます。ただし、できたAxisArtistをAxesに適切に追加するのは、利用者の責任です。おすすめの方法は、Axesのaxis属性の項目として追加することです。

@@31@@

このページの最初の例を参照してください。

## 現在の制限と今後の課題 {#current-limitations-and-todo-s}

コードには、さらに改良が必要です。次に、問題と今後の課題の一覧を示します（すべてではありません）。

- （曲線のグリッドで）利用者が目盛りの位置をカスタマイズするのをサポートする、簡単な方法がない。新しいLocatorクラスを作る必要がある。

- FloatingAxisに座標の範囲があることがある。例：x = 0の浮動軸だが、yは0から1までにしか及ばない。

- FloatingAxisのaxislabelの位置を、必要に応じて座標の値で指定できるようにする必要がある。例：x=0の浮動軸で、ラベルがy=1にある。
