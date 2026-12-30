# Matplotlibのテキスト

Matplotlibはテキストを幅広くサポートしています。数式、ラスター出力とベクター出力でのTrueType、任意の角度に回転した改行区切りのテキスト、Unicodeを扱えます。

PostScriptやPDFなどの出力文書にフォントを直接埋め込むため、画面で見たものがそのまま印刷物になります。[FreeType](https://www.freetype.org/)のサポートによって、小さいラスターサイズでも見栄えのする、アンチエイリアスのかかったとてもきれいなフォントが得られます。Matplotlibは独自の[[matplotlib.font_manager]]（Paul Barrettに感謝します）を備えています。これは、[W3C](https://www.w3.org/)に準拠した、クロスプラットフォームのフォント検索アルゴリズムを実装したものです。

利用者は、テキストのプロパティ（フォントの大きさ、フォントの太さ、テキストの位置と色など）を細かく制御でき、[rcファイル](ref:customizing)には妥当なデフォルトが設定されています。さらに、数学や科学の図に関心がある人にとって重要なことに、Matplotlibは多数のTeXの数学記号とコマンドを実装しており、図のどこでも[数式](ref:mathtext)を使えます。

## 基本的なテキストコマンド {#basic-text-commands}

次のコマンドは、暗黙的なインターフェイスと明示的なインターフェイスでテキストを作るために使います（それぞれの長所と短所の説明は[Matplotlibのアプリケーションインターフェイス（API）](ref:api_interfaces)を参照）。

| 暗黙的なAPI | 明示的なAPI | 説明 |
| --- | --- | --- |
| [[~pyplot.text]] | [[~Axes.text]] | [[~matplotlib.axes.Axes]]の任意の位置にテキストを追加する。 |
| [[~pyplot.annotate]] | [[~Axes.annotate]] | [[~matplotlib.axes.Axes]]の任意の位置に、必要に応じて矢印の付いた注釈を追加する。 |
| [[~pyplot.xlabel]] | [[~Axes.set_xlabel]] | [[~matplotlib.axes.Axes]]のx軸にラベルを追加する。 |
| [[~pyplot.ylabel]] | [[~Axes.set_ylabel]] | [[~matplotlib.axes.Axes]]のy軸にラベルを追加する。 |
| [[~pyplot.title]] | [[~Axes.set_title]] | [[~matplotlib.axes.Axes]]にタイトルを追加する。 |
| [[~pyplot.figtext]] | [[~Figure.text]] | [[Figure]]の任意の位置にテキストを追加する。 |
| [[~pyplot.suptitle]] | [[~Figure.suptitle]] | [[Figure]]にタイトルを追加する。 |

これらの関数はすべて[[Text]]インスタンスを作って返します。このインスタンスには、フォントなどのさまざまなプロパティを設定できます。下の例は、これらのコマンドをすべて使ったものです。詳しくは、続く節で説明します。

@@1@@

## x軸とy軸のラベル {#labels-for-x-and-y-axis}

x軸とy軸のラベルは、[[~matplotlib.axes.Axes.set_xlabel]]メソッドと[[~matplotlib.axes.Axes.set_ylabel]]メソッドで簡単に指定できます。

@@2@@

xラベルとyラベルは、x軸とy軸の目盛りラベルに重ならないように自動的に配置されます。下のプロットを上のプロットと比べて、yラベルが上のものより左にあることに注目してください。

@@3@@

ラベルを移動したい場合は、キーワード引数*labelpad*を指定できます。値の単位はポイント（1/72インチ。フォントの大きさの指定に使うのと同じ単位）です。

@@4@@

または、ラベルは*position*を含む[[Text]]のすべてのキーワード引数を受け取るので、これを使ってラベルの位置を手動で指定できます。ここでは、xlabelを軸の左端に置いています。この位置のy座標には効果がないことに注意してください。yの位置を調整するには、キーワード引数*labelpad*を使う必要があります。

@@5@@

このチュートリアルのラベル付けはすべて、[[matplotlib.font_manager.FontProperties]]メソッドを操作するか、[[~matplotlib.axes.Axes.set_xlabel]]に名前付きのキーワード引数を渡すことで変更できます。

@@6@@

最後に、すべてのテキストオブジェクトでネイティブのTeXの描画を使うことができ、複数行にもできます。

@@7@@

## タイトル {#titles}

サブプロットのタイトルはラベルとほぼ同じ方法で設定しますが、位置と行揃えを変えられるキーワード引数*loc*があります（デフォルト値は「center」）。

@@8@@

タイトルの縦の間隔は、[[rc:axes.titlepad]]で制御します。別の値に設定すると、タイトルが移動します。

@@9@@

## 目盛りと目盛りラベル {#ticks-and-ticklabels}

目盛りと目盛りラベルの配置は、図の作成の中でもとても難しい部分です。Matplotlibはこの作業を自動的に行うよう最善を尽くしますが、目盛りの位置の選び方やラベルの付け方を決めるための、とても柔軟な枠組みも用意しています。

### 用語 {#terminology}

*Axes*は、`ax.xaxis`と`ax.yaxis`として[[matplotlib.axis.Axis]]オブジェクトを持ちます。このオブジェクトには、軸のラベルをどう配置するかについての情報が入っています。

axisのAPIは、[[~matplotlib.axis]]のドキュメントで詳しく説明しています。

Axisオブジェクトには、主目盛りと補助目盛りがあります。Axisには[[Axis.set_major_locator]]メソッドと[[Axis.set_minor_locator]]メソッドがあり、これらは描画するデータを使って主目盛りと補助目盛りの位置を決めます。また、[[Axis.set_major_formatter]]メソッドと[[Axis.set_minor_formatter]]メソッドもあり、これらは目盛りラベルを書式化します。

### 単純な目盛り {#simple-ticks}

デフォルトのロケーターとフォーマッターを上書きして、目盛りの値を（ときには目盛りラベルも）単純に定義すると便利なことがよくあります。しかし、これはプロットの対話的なナビゲーションを壊すため、おすすめしません。また、軸の範囲がリセットされることもあります。2つ目のプロットには、自動の表示範囲から大きく外れたものを含めて、指定した目盛りが付いていることに注目してください。

@@10@@

もちろんこれはあとから修正できますが、目盛りを決め打ちすることの弱点を示しています。この例では、目盛りの書式も変えています。

@@11@@

### 目盛りのロケーターとフォーマッター {#tick-locators-and-formatters}

目盛りラベルをすべて並べたリストを作る代わりに、[[matplotlib.ticker.StrMethodFormatter]]（新しい形式の`str.format()`の書式文字列）または[[matplotlib.ticker.FormatStrFormatter]]（古い形式の「%」の書式文字列）を使って、`ax.xaxis`に渡すこともできました。[[matplotlib.ticker.StrMethodFormatter]]は、フォーマッターを明示的に作らなくても、`str`を渡すだけで作れます。

@@12@@

そしてもちろん、デフォルトでないロケーターを使って目盛りの位置を設定することもできました。ここでも目盛りの値を渡していますが、上で使ったx軸の範囲の修正は*不要*であることに注目してください。

@@13@@

デフォルトのフォーマッターは、`ticker.MaxNLocator(self, nbins='auto', steps=[1, 2, 2.5, 5, 10])`として呼び出される[[matplotlib.ticker.MaxNLocator]]です。`steps`引数には、目盛りの値に使える倍数のリストを指定します。この場合、2、4、6は目盛りとして認められ、20、40、60や0.2、0.4、0.6も認められます。しかし、3、6、9は、stepsのリストに3がないので認められません。

:::note[訳注]
原文では「デフォルトのフォーマッター」となっていますが、`MaxNLocator`は目盛りの位置を決めるロケーターです。
:::

`nbins=auto`に設定すると、軸の長さに基づいて、目盛りをいくつまで付けられるかをアルゴリズムで決めます。目盛りラベルのフォントの大きさは考慮されますが、目盛りの文字列の長さは（まだ分からないため）考慮されません。下の行では目盛りラベルがかなり大きいので、右側のプロットにラベルが収まるように`nbins=4`に設定しています。

@@14@@

最後に、[[matplotlib.ticker.FuncFormatter]]を使うと、フォーマッターに関数を指定できます。さらに、[[matplotlib.ticker.StrMethodFormatter]]と同様に、関数を渡すと[[matplotlib.ticker.FuncFormatter]]が自動的に作られます。

@@15@@

### 日付の目盛り {#dateticks}

Matplotlibは、[datetime.datetime](https://docs.python.org/ja/3/library/datetime.html#datetime.datetime)オブジェクトと[numpy.datetime64](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.datetime64)オブジェクトを描画の引数として受け取れます。日付と時刻には特別な書式化が必要で、手動で調整したほうがよいこともよくあります。その助けになるように、日付には専用のロケーターとフォーマッターがあり、[[matplotlib.dates]]モジュールで定義されています。

次の簡単な例で、この考え方を示します。目盛りラベルが重ならないように回転していることに注目してください。

@@16@@

[[matplotlib.dates.DateFormatter]]には書式を渡せます。2つの目盛りラベルが近すぎる場合は、[[dates.DayLocator]]クラスを使うと、使用する日（その月の何日か）のリストを指定できます。同様のフォーマッターは、[[matplotlib.dates]]モジュールに一覧があります。

@@17@@

## 凡例と注釈 {#legends-and-annotations}

- [凡例ガイド](ref:legend_guide)
- [注釈](ref:annotations)
