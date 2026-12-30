# Artist入門

Matplotlibのプロットで扱うオブジェクトのほとんどすべては「Artist」と呼ばれます（[[~artist.Artist]]クラスのサブクラスです）。[Figure](doc:users/explain/figure/index.html)と[Axes](doc:users/explain/axes/index.html)はArtistで、通常は[[~axis.Axis]]のArtistと、データや注釈の情報を含むArtistを含んでいます。

## Artistの作成 {#creating-artists}

通常は、Artistを直接インスタンス化せず、[[~axes.Axes]]の描画メソッドを使います。描画メソッドと、それが作るArtistオブジェクトの例を次に示します。

| Axesの補助メソッド | Artist |
| --- | --- |
| [[~axes.Axes.annotate]]：テキストの注釈 | [[~text.Annotation]] |
| [[~axes.Axes.bar]]：棒グラフ | [[~patches.Rectangle]] |
| [[~axes.Axes.errorbar]]：エラーバー付きのプロット | [[~lines.Line2D]]と[[~patches.Rectangle]] |
| [[~axes.Axes.fill]]：塗りつぶした領域 | [[~patches.Polygon]] |
| [[~axes.Axes.hist]]：ヒストグラム | [[~patches.Rectangle]] |
| [[~axes.Axes.imshow]]：画像データ | [[~image.AxesImage]] |
| [[~axes.Axes.legend]]：Axesの凡例 | [[~legend.Legend]] |
| [[~axes.Axes.plot]]：xyプロット | [[~lines.Line2D]] |
| [[~axes.Axes.scatter]]：散布図 | [[~collections.PolyCollection]] |
| [[~axes.Axes.text]]：テキスト | [[~text.Text]] |

例として、[[axes.Axes.plot]]が返すLine2DのArtistを保存してみます。

@@1@@

`plot`にはx、yの組を複数渡せるので、線の*リスト*を返すことに注意してください。線はすでにAxesに追加されており、[[~axes.Axes.get_lines()]]でArtistを取得できます。

@@2@@

## Artistのプロパティの変更 {#changing-artist-properties}

`lines`オブジェクトを取得すると、Line2Dオブジェクトのすべてのプロパティにアクセスできます。したがって、あとから*linewidth*を変更したい場合は、[[artist.Artist.set|Artist.set]]を使います。

@@3@@

設定できるプロパティの全一覧は、[[matplotlib.artist.getp]]で調べられます。

@@4@@

ほとんどのArtistには、[[lines.Line2D.set_color|Line2D.set_color]]や[[lines.Line2D.set_linewidth|Line2D.set_linewidth]]のような、個別のセッターもあります。

## Artistのデータの変更 {#changing-artist-data}

*color*や*linewidth*のようなスタイルのプロパティに加えて、Line2Dオブジェクトには*data*プロパティがあります。線を作ったあとでも、[[lines.Line2D.set_data|Line2D.set_data]]を使ってデータを設定できます。これは、同じ線が時間とともに変化する様子を見せるアニメーションでよく使われます（[アニメーション](doc:users/explain/animations/index.html)を参照）。

@@5@@

## Artistの手動での追加 {#manually-adding-artists}

すべてのArtistに補助メソッドがあるわけではなく、何らかの理由で低レベルのメソッドを使いたいこともあります。たとえば、[[patches.Circle]]のArtistには補助メソッドがありませんが、[[axes.Axes.add_artist]]メソッドを使えば、自分で作ってAxesに追加できます。

@@6@@

Circleは、円の中心と半径をコンストラクターの引数として受け取ります。省略可能な引数は、キーワード引数として渡します。

このように手動でArtistを追加する場合、ほとんどの補助メソッドとは違って、軸の範囲が調整されるとは限らないことに注意してください。そのため、上の`clipped_circle`パッチのように、Artistが切り取られることがあります。

ほかのパッチについては、[Artistのリファレンス](ref:artist_reference)を参照してください。

## Artistの削除 {#removing-artists}

図全体を最初から指定し直さずに、図からArtistを削除したいことがあります。ほとんどのArtistには*remove*メソッドがあり、これを使うと、ArtistがAxesのリストから削除されます。たとえば、`lines[0].remove()`は、上の例で作った*Line2D*のArtistを削除します。
