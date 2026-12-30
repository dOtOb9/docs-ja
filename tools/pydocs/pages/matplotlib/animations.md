# Matplotlibを使ったアニメーション

Matplotlibは、その描画機能を基に、[[~matplotlib.animation]]モジュールを使ってアニメーションを生成するインターフェイスも提供しています。アニメーションはフレームの列で、各フレームは[[~matplotlib.figure.Figure]]上のプロットに対応します。このチュートリアルでは、このようなアニメーションの一般的な作り方と、使えるさまざまなオプションを説明します。詳しくは、APIの説明[[~matplotlib.animation]]を参照してください。

@@1@@

## アニメーションのクラス {#animation-classes}

Matplotlibのアニメーションの処理は、次の2つの方法で考えられます。

- [[~matplotlib.animation.FuncAnimation]]：最初のフレームのデータを生成し、そのデータをフレームごとに変更して、アニメーションするプロットを作る。

- [[~matplotlib.animation.ArtistAnimation]]：アニメーションの各フレームで描画するArtistのリスト（反復可能オブジェクト）を生成する。

[[~matplotlib.animation.FuncAnimation]]は、Artistを一度描いてから変更するので、速度とメモリの点でより効率的です。一方、[[~matplotlib.animation.ArtistAnimation]]は、Artistの任意の反復可能オブジェクトを順番にアニメーションさせられるので柔軟です。

### `FuncAnimation` {#funcanimation}

[[~matplotlib.animation.FuncAnimation]]クラスを使うと、プロットのデータを繰り返し変更する関数を渡して、アニメーションを作れます。これは、さまざまな[[~matplotlib.artist.Artist]]（例：[[~matplotlib.lines.Line2D]]、[[~matplotlib.collections.PathCollection]]など）の*セッター*メソッドを使って行います。通常、[[~matplotlib.animation.FuncAnimation]]オブジェクトは、アニメーションさせたい[[~matplotlib.figure.Figure]]と、図に描画されたデータを変更する関数*func*を受け取ります。アニメーションの長さは、*frames*パラメータで決まります。*interval*パラメータは、2つのフレームを描く間隔をミリ秒単位で指定します。[[FuncAnimation]]を使ったアニメーションでは、通常、次の手順が必要です。

1. 静的なプロットと同じように、最初の図を描画する。あとでアニメーションの関数の中でアクセスして変更できるように、描画関数が返す、作成されたすべてのArtistを変数に保存する。
2. 与えられたフレームに合わせてArtistを更新する、アニメーションの関数を作る。通常、この関数はArtistの`set_*`メソッドを呼び出す。
3. [[Figure]]とアニメーションの関数を渡して、[[FuncAnimation]]を作る。
4. 次のメソッドのいずれかを使って、アニメーションを保存または表示する。

   - [[pyplot.show]]：アニメーションをウィンドウに表示する
   - [[Animation.to_html5_video]]：HTMLの`<video>`タグを作る
   - [[Animation.to_jshtml]]：対話的なJavaScriptのアニメーションの操作部品が付いたHTMLコードを作る
   - [[Animation.save]]：アニメーションをファイルに保存する

次の表は、いくつかの描画メソッドと、それらが返すArtist、元になるデータを更新するのによく使う`set_*`メソッドを示しています。アニメーションではデータの更新が最も一般的な操作ですが、色やテキストの位置など、ほかの要素も更新できます。

| 描画メソッド | Artist | データを設定するメソッド |
| --- | --- | --- |
| [[Axes.plot]] | [[lines.Line2D]] | [[~Line2D.set_data]]、[[~Line2D.set_xdata]]、[[~Line2D.set_ydata]] |
| [[Axes.scatter]] | [[collections.PathCollection]] | [[~collections.PathCollection.set_offsets]] |
| [[Axes.imshow]] | [[image.AxesImage]] | `AxesImage.set_data` |
| [[Axes.annotate]] | [[text.Annotation]] | [[~text.Annotation.update_positions]] |
| [[Axes.barh]] | [[patches.Rectangle]] | [[~Rectangle.set_angle]]、[[~Rectangle.set_bounds]]、[[~Rectangle.set_height]]、[[~Rectangle.set_width]]、[[~Rectangle.set_x]]、[[~Rectangle.set_y]]、[[~Rectangle.set_xy]] |
| [[Axes.fill]] | [[patches.Polygon]] | [[~Polygon.set_xy]] |
| [[Axes.add_patch]]([[patches.Ellipse]]) | [[patches.Ellipse]] | [[~Ellipse.set_angle]]、[[~Ellipse.set_center]]、[[~Ellipse.set_height]]、[[~Ellipse.set_width]] |
| [[Axes.set_title]]、[[Axes.text]] | [[text.Text]] | [[~Text.set_text]] |

すべての種類のArtistのセッターメソッドを説明することは、このチュートリアルの範囲を超えますが、それぞれのドキュメントで確認できます。次に、[[Axes.scatter]]と[[Axes.plot]]で、このような更新メソッドを使う例を示します。

@@2@@

### `ArtistAnimation` {#artistanimation}

[[~matplotlib.animation.ArtistAnimation]]は、データがさまざまなArtistに格納されている場合に、アニメーションを生成するために使えます。このArtistのリストが、フレームごとにアニメーションに変換されます。たとえば、[[Axes.barh]]を使って棒グラフを描くと、棒やエラーバーのそれぞれに対して多数のArtistが作られます。プロットを更新するには、コンテナから棒を1本ずつ個別に更新し、再描画する必要があります。代わりに[[animation.ArtistAnimation]]を使うと、各フレームを個別に描画し、それらをつなぎ合わせてアニメーションにできます。棒グラフのレースは、その簡単な例です。

@@3@@

## アニメーションのライター {#animation-writers}

アニメーションオブジェクトは、さまざまなマルチメディアライター（例：Pillow、*ffmpeg*、*imagemagick*）を使ってディスクに保存できます。すべてのライターがすべての動画形式をサポートしているわけではありません。ライターは、大きく4つの種類に分けられます。

- [[~matplotlib.animation.PillowWriter]]：Pillowライブラリを使ってアニメーションを作る。

- [[~matplotlib.animation.HTMLWriter]]：JavaScriptを使ったアニメーションを作る。

- パイプに基づくライター：[[~matplotlib.animation.FFMpegWriter]]と[[~matplotlib.animation.ImageMagickWriter]]は、パイプに基づくライターである。これらのライターは、各フレームをパイプでユーティリティ（*ffmpeg* / *imagemagick*）に渡し、ユーティリティがすべてをつなぎ合わせてアニメーションを作る。

- ファイルに基づくライター：[[~matplotlib.animation.FFMpegFileWriter]]と[[~matplotlib.animation.ImageMagickFileWriter]]は、ファイルに基づくライターの例である。これらのライターは、パイプに基づくものより遅いが、フレームをつなぎ合わせてアニメーションにする前に各フレームをファイルに保存するため、デバッグに役立つ。

### アニメーションの保存 {#saving-animations}

| ライター | サポートする形式 |
| --- | --- |
| [[~matplotlib.animation.PillowWriter]] | .gif、.apng、.webp |
| [[~matplotlib.animation.HTMLWriter]] | .htm、.html、.png |
| [[~matplotlib.animation.FFMpegWriter]]<br/>[[~matplotlib.animation.FFMpegFileWriter]] | [*ffmpeg*](https://www.ffmpeg.org/general.html#Supported-File-Formats_002c-Codecs-or-Features)がサポートするすべての形式：`ffmpeg -formats` |
| [[~matplotlib.animation.ImageMagickWriter]]<br/>[[~matplotlib.animation.ImageMagickFileWriter]] | [*imagemagick*](https://imagemagick.org/script/formats.php#supported)がサポートするすべての形式：`magick -list format` |

いずれかのライターを使ってアニメーションを保存するには、[[animation.Animation.save]]メソッドを使います。このメソッドは、アニメーションを保存する*filename*（ファイル名）と*writer*を受け取ります。*writer*は、文字列かライターオブジェクトです。*fps*引数も受け取ります。この引数は、[[~animation.FuncAnimation]]や[[~animation.ArtistAnimation]]が使う*interval*引数とは異なります。*fps*は**保存する**アニメーションのフレームレートを決め、*interval*は**表示する**アニメーションのフレームレートを決めます。

次に、さまざまなライターでアニメーションを保存する例をいくつか示します。

Pillowのライター：

@@4@@

HTMLのライター：

@@5@@

FFMpegWriter：

@@6@@

Imagemagickのライター：

@@7@@

（*apng*の`extra_args`は、ファイルの大きさを約10分の1に減らすために必要です。）

*ffmpeg*と*imagemagick*は別にインストールする必要があることに注意してください。*ffmpeg*を入手するクロスプラットフォームな方法は、PyPIパッケージ`imageio_ffmpeg`をインストールし、`rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()`と設定することです。
