# Artistチュートリアル

Artistオブジェクトを使ってキャンバスに描画する方法を説明します。

MatplotlibのAPIには3つの層があります。

- `matplotlib.backend_bases.FigureCanvas`は、図が描かれる領域です
- `matplotlib.backend_bases.Renderer`は、`FigureCanvas`への描き方を知っているオブジェクトです
- [[matplotlib.artist.Artist]]は、レンダラーを使ってキャンバスに描く方法を知っているオブジェクトです

`FigureCanvas`と`Renderer`は、[wxPython](https://www.wxpython.org)のようなユーザーインターフェイスツールキットや、PostScript®のような描画言語とのやり取りの細部をすべて処理します。`Artist`は、図、テキスト、線の表現やレイアウトなど、高レベルの構成要素をすべて扱います。一般的な利用者は、作業時間の95%を`Artist`とともに過ごすことになります。

`Artist`には、プリミティブとコンテナーの2種類があります。プリミティブは、[[~matplotlib.lines.Line2D]]、[[~matplotlib.patches.Rectangle]]、[[~matplotlib.text.Text]]、[[~matplotlib.image.AxesImage]]など、キャンバスに描きたい標準的なグラフィックオブジェクトを表します。コンテナーは、それらを置く場所です（[[~matplotlib.axis.Axis]]、[[~matplotlib.axes.Axes]]、[[~matplotlib.figure.Figure]]）。標準的な使い方では、[[~matplotlib.figure.Figure]]のインスタンスを作り、その`Figure`を使って1つ以上の[[~matplotlib.axes.Axes]]インスタンスを作り、`Axes`インスタンスの補助メソッドを使ってプリミティブを作ります。下の例では、[[matplotlib.pyplot.figure]]を使って`Figure`インスタンスを作ります。これは、`Figure`インスタンスを作ってGUIフレームワークに結び付け、画面上のウィンドウに表示できるようにする便利なメソッドです。

@@1@@

[[~matplotlib.axes.Axes]]は、おそらくMatplotlibのAPIで最も重要なクラスで、ほとんどの時間はこれを扱うことになります。`Axes`は、ほとんどのオブジェクトが入る描画領域だからです。また、`Axes`には、最もよく使うグラフィックのプリミティブ（それぞれ[[~matplotlib.lines.Line2D]]、[[~matplotlib.text.Text]]、[[~matplotlib.patches.Rectangle]]、[[~matplotlib.image.AxesImage]]）を作るための特別な補助メソッド（[[~matplotlib.axes.Axes.plot]]、[[~matplotlib.axes.Axes.text]]、[[~matplotlib.axes.Axes.hist]]、[[~matplotlib.axes.Axes.imshow]]）がたくさんあります。これらの補助メソッドは、データ（`numpy`の配列や文字列など）を受け取り、必要に応じてプリミティブの`Artist`インスタンス（`Line2D`など）を作り、対応するコンテナーに追加し、要求されたときに描画します。任意の位置に`Axes`を作りたい場合は、[[~matplotlib.figure.Figure.add_axes]]メソッドを使います。このメソッドは、`[left, bottom, width, height]`の値のリストを、0〜1の図に対する相対座標で受け取ります。

@@2@@

先ほどの例の続きです。

@@3@@

この例では、`ax`は上の`fig.add_subplot`の呼び出しで作られた`Axes`インスタンスです。`ax.plot`を呼び出すと、`Line2D`インスタンスを作り、`Axes`に追加します。下の[IPython](https://ipython.org/)の対話セッションでは、`Axes.lines`リストの長さが1で、`line, = ax.plot...`の呼び出しが返したのと同じ線を含んでいることが分かります。

@@4@@

このあとも`ax.plot`を呼び出すと、リストに線が追加されます。あとで線を削除するには、その`remove`メソッドを呼び出します。

@@5@@

Axesには、x軸とy軸の目盛り、目盛りラベル、軸ラベルを設定したり装飾したりする補助メソッドもあります。

@@6@@

[[matplotlib.axes.Axes.set_xlabel|ax.set_xlabel]]を呼び出すと、その情報が[[~matplotlib.axis.XAxis]]の[[~matplotlib.text.Text]]インスタンスに渡されます。それぞれの`Axes`インスタンスは、[[~matplotlib.axis.XAxis]]と[[~matplotlib.axis.YAxis]]のインスタンスを含んでおり、これらが目盛り、目盛りラベル、軸ラベルのレイアウトと描画を扱います。

下の図を作ってみてください。

@@7@@

## オブジェクトのカスタマイズ {#customizing-your-objects}

図の中のすべての要素は、Matplotlibの[[~matplotlib.artist.Artist]]で表されます。それぞれに、外観を設定するためのプロパティが数多くあります。図そのものは、図とちょうど同じ大きさの[[~matplotlib.patches.Rectangle]]を含んでおり、これを使って図の背景色と透明度を設定できます。同様に、それぞれの[[~matplotlib.axes.Axes]]の境界ボックス（一般的なMatplotlibのプロットにある、黒い縁の標準的な白い箱）にも、Axesの色、透明度、そのほかのプロパティを決める`Rectangle`インスタンスがあります。これらのインスタンスは、メンバー変数`Figure.patch`と`Axes.patch`に保存されています（「Patch」はMATLABから受け継いだ名前で、長方形、円、多角形など、図の上の2次元の色の「継ぎ当て」のことです）。Matplotlibのすべての`Artist`には、次のプロパティがあります。

| プロパティ | 説明 |
| --- | --- |
| alpha | 透明度。0〜1のスカラー |
| animated | アニメーションの描画を助けるために使うブール値 |
| axes | Artistが置かれているAxes。Noneのこともある |
| clip_box | Artistを切り抜く境界ボックス |
| clip_on | 切り抜きが有効かどうか |
| clip_path | Artistを切り抜くパス |
| contains | Artistがピックされた点を含むかどうかを調べるピッキング関数 |
| figure | Artistが置かれている図のインスタンス。Noneのこともある |
| label | テキストのラベル（自動ラベル付けなどに使う） |
| picker | オブジェクトのピッキングを制御するPythonオブジェクト |
| transform | 変換 |
| visible | Artistを描画するかどうかを表すブール値 |
| zorder | 描画の順序を決める数値 |
| rasterized | ブール値。ベクターをラスターグラフィックスに変える（圧縮とEPSの透明度のため） |

それぞれのプロパティには、昔ながらのセッターまたはゲッターでアクセスします（これがPythonの愛好家をいらいらさせることは分かっています。プロパティやtraitsによる直接アクセスに対応する計画はありますが、まだ実現していません）。たとえば、現在のアルファを半分にするには、次のようにします。

@@8@@

一度に複数のプロパティを設定したい場合は、キーワード引数を付けて`set`メソッドを使うこともできます。例：

@@9@@

Pythonのシェルで対話的に作業している場合、`Artist`のプロパティを調べるには、[[matplotlib.artist.getp]]関数（pyplotでは単に[[~matplotlib.pyplot.getp]]）が便利です。この関数は、プロパティとその値の一覧を表示します。`Figure`や`Rectangle`のように、`Artist`から派生したクラスでも使えます。上で触れた`Figure`の長方形のプロパティは次のとおりです。

@@10@@

すべてのクラスのdocstringにも`Artist`のプロパティが載っているので、あるオブジェクトのプロパティの一覧は、対話的な「help」や[matplotlib.artist](ref:artist-api)でも調べられます。

## オブジェクトのコンテナー {#object-containers}

設定したいオブジェクトのプロパティを調べて設定する方法が分かったので、次は、そのオブジェクトを取得する方法を知る必要があります。冒頭で述べたように、オブジェクトにはプリミティブとコンテナーの2種類があります。設定したいのはふつうプリミティブ（[[~matplotlib.text.Text]]インスタンスのフォントや、[[~matplotlib.lines.Line2D]]の幅）ですが、コンテナーにもいくつかプロパティがあります。たとえば、[[~matplotlib.axes.Axes]]の[[~matplotlib.artist.Artist]]は、プロットのプリミティブの多くを含むコンテナーですが、x軸が「linear」か「log」かを制御する`xscale`のようなプロパティも持っています。この節では、取得したい`Artist`を、それぞれのコンテナーオブジェクトがどこに保存しているかを見ていきます。

### Figureコンテナー {#figure-container}

最上位のコンテナーの`Artist`は[[matplotlib.figure.Figure]]で、図の中のすべてのものを含みます。図の背景は[[~matplotlib.patches.Rectangle]]で、`Figure.patch`に保存されています。図にサブプロット（[[~matplotlib.figure.Figure.add_subplot]]）やAxes（[[~matplotlib.figure.Figure.add_axes]]）を追加すると、それらは[[matplotlib.figure.Figure.axes|Figure.axes]]に追加されます。これらは、作成するメソッドの戻り値としても返されます。

@@11@@

図は、pylab/pyplotの状態機械を支えるために「現在のAxes」という概念を保持しています（[[matplotlib.figure.Figure.gca|Figure.gca]]と[[matplotlib.figure.Figure.sca|Figure.sca]]を参照）。そのため、Axesのリストに直接Axesを挿入したり、リストから直接削除したりしてはいけません。代わりに、挿入には[[~matplotlib.figure.Figure.add_subplot]]と[[~matplotlib.figure.Figure.add_axes]]メソッドを、削除には[[matplotlib.artist.Artist.remove|Axes.remove]]メソッドを使ってください。ただし、カスタマイズしたい`Axes`インスタンスを取得するために、Axesのリストを反復処理したり、インデックスを指定したりするのは自由です。次は、すべてのAxesのグリッドを表示する例です。

@@12@@

図には、それ自身の`images`、`lines`、`patches`、`text`属性もあり、これらを使ってプリミティブを直接追加できます。このとき、`Figure`のデフォルトの座標系は単なるピクセルになります（これはふつう、望むものではありません）。代わりにFigureレベルのメソッドを使ってArtistを追加した場合（たとえば、[[Figure.text]]でテキストを追加した場合）、デフォルトの座標系は「図の座標」になります。(0, 0)が図の左下、(1, 1)が図の右上です。

すべての`Artist`と同じように、transformプロパティを設定すれば、この座標系を制御できます。`Artist`の変換を`fig.transFigure`に設定すると、「図の座標」を明示的に使えます。

@@13@@

Figureが含むArtistのまとめは次のとおりです。

| Figureの属性 | 説明 |
| --- | --- |
| axes | [[~axes.Axes]]インスタンスのリスト |
| patch | 背景の[[~patches.Rectangle]] |
| images | [[~image.FigureImage]]パッチのリスト。生のピクセルの表示に便利 |
| legends | Figureの[[~legend.Legend]]インスタンスのリスト（`Axes.get_legend()`とは別） |
| lines | Figureの[[~lines.Line2D]]インスタンスのリスト（めったに使わない。`Axes.lines`を参照） |
| patches | Figureの[[~patches.Patch]]のリスト（めったに使わない。`Axes.patches`を参照） |
| texts | Figureの[[~text.Text]]インスタンスのリスト |

### Axesコンテナー {#axes-container}

[[matplotlib.axes.Axes]]は、Matplotlibの世界の中心です。図で使うすべての`Artist`の大部分を含み、これらの`Artist`を作って自分自身に追加するための補助メソッドや、含んでいる`Artist`にアクセスしてカスタマイズするための補助メソッドを数多く備えています。[[~matplotlib.figure.Figure]]と同じように、[[~matplotlib.patches.Patch]]の`matplotlib.axes.Axes.patch`を含みます。これは、直交座標では[[~matplotlib.patches.Rectangle]]、極座標では[[~matplotlib.patches.Circle]]です。このパッチが、描画領域の形、背景、境界線を決めます。

@@14@@

プロットのメソッド（代表的なのは[[~matplotlib.axes.Axes.plot]]）を呼び出して、値の配列やリストを渡すと、メソッドは[[matplotlib.lines.Line2D]]インスタンスを作り、キーワード引数として渡された`Line2D`のプロパティをすべて反映し、その線を`Axes`に追加して返します。

@@15@@

`plot`に渡せるx、yの組は複数あるので、戻り値は線のリストです。ここでは、長さ1のリストの最初の要素を変数lineに取り出しています。線は`Axes.lines`リストに追加されています。

@@16@@

同様に、長方形のリストを作る[[~matplotlib.axes.Axes.bar]]など、パッチを作るメソッドは、パッチを`Axes.patches`リストに追加します。

@@17@@

オブジェクトを`Axes.lines`や`Axes.patches`のリストに直接追加してはいけません。`Axes`がオブジェクトを作って追加するときには、次の処理が必要だからです。

- `Artist`の`figure`と`axes`プロパティを設定します。
- デフォルトの`Axes`の変換を設定します（すでに設定されている場合を除く）。
- `Artist`に含まれるデータを調べて、自動スケーリングを制御するデータ構造を更新します。これにより、プロットしたデータが収まるように表示範囲を調整できます。

それでも、オブジェクトを自分で作り、[[~matplotlib.axes.Axes.add_line]]や[[~matplotlib.axes.Axes.add_patch]]のような補助メソッドを使って`Axes`に直接追加することはできます。次は、何が起きているかを示す、注釈付きの対話セッションです。

@@18@@

プリミティブの`Artist`を作って、それぞれのコンテナーに追加する`Axes`の補助メソッドは、とてもたくさんあります。下の表は、そのうちのいくつかについて、作る`Artist`の種類と保存先をまとめたものです。

| Axesの補助メソッド | Artist | コンテナー |
| --- | --- | --- |
| [[~axes.Axes.annotate]]：テキストの注釈 | [[~text.Annotation]] | ax.texts |
| [[~axes.Axes.bar]]：棒グラフ | [[~patches.Rectangle]] | ax.patches |
| [[~axes.Axes.errorbar]]：エラーバー付きのプロット | [[~lines.Line2D]]と[[~patches.Rectangle]] | ax.linesとax.patches |
| [[~axes.Axes.fill]]：塗りつぶした領域 | [[~patches.Polygon]] | ax.patches |
| [[~axes.Axes.hist]]：ヒストグラム | [[~patches.Rectangle]] | ax.patches |
| [[~axes.Axes.imshow]]：画像データ | [[~image.AxesImage]] | ax.images |
| [[~axes.Axes.legend]]：Axesの凡例 | [[~legend.Legend]] | ax.get_legend() |
| [[~axes.Axes.plot]]：xyプロット | [[~lines.Line2D]] | ax.lines |
| [[~axes.Axes.scatter]]：散布図 | [[~collections.PolyCollection]] | ax.collections |
| [[~axes.Axes.text]]：テキスト | [[~text.Text]] | ax.texts |

これらの`Artist`に加えて、`Axes`は、目盛りとラベルの描画を扱う2つの重要な`Artist`コンテナー、[[~matplotlib.axis.XAxis]]と[[~matplotlib.axis.YAxis]]を含みます。これらは、インスタンス変数`matplotlib.axes.Axes.xaxis`と`matplotlib.axes.Axes.yaxis`に保存されています。`XAxis`と`YAxis`のコンテナーについては下で詳しく説明しますが、`Axes`には、呼び出しを[[~matplotlib.axis.Axis]]インスタンスに渡す補助メソッドが数多くあります。そのため、直接扱いたい場合を除いて、これらを直接扱う必要はあまりありません。たとえば、`XAxis`の目盛りラベルの文字色は、`Axes`の補助メソッドを使って設定できます。

@@19@@

[[~axes.Axes]]が含むArtistのまとめは次のとおりです。

| Axesの属性 | 説明 |
| --- | --- |
| artists | [[~artist.Artist]]インスタンスの`ArtistList` |
| patch | Axesの背景の[[~patches.Rectangle]]インスタンス |
| collections | [[~collections.Collection]]インスタンスの`ArtistList` |
| images | [[~image.AxesImage]]の`ArtistList` |
| lines | [[~lines.Line2D]]インスタンスの`ArtistList` |
| patches | [[~patches.Patch]]インスタンスの`ArtistList` |
| texts | [[~text.Text]]インスタンスの`ArtistList` |
| xaxis | [[matplotlib.axis.XAxis]]インスタンス |
| yaxis | [[matplotlib.axis.YAxis]]インスタンス |

凡例には、[[~axes.Axes.get_legend]]でアクセスできます。

### Axisコンテナー {#axis-containers}

[[matplotlib.axis.Axis]]インスタンスは、目盛り線、グリッド線、目盛りラベル、軸ラベルの描画を扱います。y軸では左右の目盛りを、x軸では上下の目盛りを、別々に設定できます。`Axis`は、自動スケーリング、パン、ズームで使うデータの範囲と表示範囲も保存しています。また、目盛りを置く場所を制御する[[~matplotlib.ticker.Locator]]と、目盛りを文字列としてどう表すかを制御する[[~matplotlib.ticker.Formatter]]のインスタンスも保存しています。

それぞれの`Axis`オブジェクトは、[[~matplotlib.axis.Axis.label]]属性（[[~axes.Axes.set_xlabel]]や[[~axes.Axes.set_ylabel]]が内部で変更するもの）と、主目盛りと補助目盛りのリストを含みます。目盛りは[[axis.XTick]]と[[axis.YTick]]のインスタンスで、目盛りと目盛りラベルを描く実際の線とテキストのプリミティブを含みます。目盛りは、（パンやズームのときなど）必要に応じて動的に作られたり変更されたりするので、目盛りやその部品（目盛り線、目盛りラベル、グリッド線）を直接扱うことはおすすめしません。代わりに、高レベルの概念である目盛りロケーターと目盛りフォーマッター、それに[[~axes.Axes.tick_params]]によるスタイルの設定を使ってください。詳しくは[軸の目盛り](ref:user_axes_ticks)を参照してください。

`Axis`の便利なアクセサーメソッドのいくつかを、次にまとめます（[[~matplotlib.axis.Axis.set_major_formatter]]のように、役に立つ場合は対応するセッターもあります）。

| Axisのアクセサーメソッド | 説明 |
| --- | --- |
| [[~axis.Axis.get_scale]] | 「log」や「linear」など、Axisのスケール |
| [[~axis.Axis.get_view_interval]] | Axisの表示範囲を表す区間のインスタンス |
| [[~axis.Axis.get_data_interval]] | Axisのデータの範囲を表す区間のインスタンス |
| [[~axis.Axis.get_label]] | Axisのラベル。[[~text.Text]]インスタンス |
| [[~axis.Axis.get_major_locator]] | 主目盛りの[[ticker.Locator]]インスタンス |
| [[~axis.Axis.get_major_formatter]] | 主目盛りの[[ticker.Formatter]]インスタンス |
| [[~axis.Axis.get_minor_locator]] | 補助目盛りの[[ticker.Locator]]インスタンス |
| [[~axis.Axis.get_minor_formatter]] | 補助目盛りの[[ticker.Formatter]]インスタンス |
| [[~axis.Axis.get_tick_params]] | 目盛り、目盛りラベル、グリッド線のスタイル |
| [[~axis.Axis.grid]] | 主目盛りまたは補助目盛りのグリッドの表示を切り替える |

AxisのすべてのAPIは[matplotlib.axis](doc:api/axis_api.html)にあります。
