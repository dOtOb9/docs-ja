# グラフによる可視化

:::note

以下の例は、[Jupyter](https://jupyter.org/)を使っていることを前提としています。

:::

この節では、グラフによる可視化を紹介します。表形式のデータの可視化については、[表の可視化](doc:user_guide/style.html)の節を参照してください。

matplotlibのAPIを参照するときは、標準的な慣例を使います。

@@1@@

pandasには、見栄えのよいグラフを簡単に作るための基本的な機能があります。ここで説明する基本を超える可視化ライブラリについては、[エコシステムのページ](https://pandas.pydata.org/community/ecosystem.html)を参照してください。

:::note

`np.random`の呼び出しでは、すべてシードに123456を設定しています。

:::

## 基本的なグラフ：`plot` {#basic-plotting-plot}

ここでは基本を説明します。高度な使い方については、[クックブック](doc:user_guide/cookbook.html#cookbook-plotting)を参照してください。

SeriesとDataFrameの`plot`メソッドは、[`plt.plot()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html)を包む単純なラッパーです。

@@2@@

インデックスが日付からなる場合は、[`gcf().autofmt_xdate()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.autofmt_xdate.html)を呼び出し、上のようにx軸を見やすく書式化しようとします。

DataFrameの[[DataFrame.plot()|plot()]]は、すべての列をラベル付きで描く便利なメソッドです。

@@3@@

[[DataFrame.plot()|plot()]]の`x`キーワードと`y`キーワードを使うと、ある列を別の列に対して描けます。

@@4@@

:::note

書式とスタイルのほかのオプションは、下の[グラフの書式](#plot-formatting)を参照してください。

:::

## そのほかのグラフ {#other-plots}

描画のメソッドでは、デフォルトの折れ線グラフのほかにも、いくつかの種類のグラフを作れます。これらは、[[DataFrame.plot()|plot()]]の`kind`キーワード引数で指定でき、次のものがあります。

- 棒グラフの[`'bar'`](#bar-plots)と[`'barh'`](#bar-plots)
- ヒストグラムの[`'hist'`](#histograms)
- 箱ひげ図の[`'box'`](#box-plots)
- 密度プロットの[`'kde'`](#density-plot)と[`'density'`](#density-plot)
- 面グラフの[`'area'`](#area-plot)
- 散布図の[`'scatter'`](#scatter-plot)
- 六角形ビンのグラフの[`'hexbin'`](#hexagonal-bin-plot)
- 円グラフの[`'pie'`](#pie-plot)

たとえば、棒グラフは次のように作れます。

@@5@@

`kind`キーワード引数を指定する代わりに、`DataFrame.plot.<kind>`メソッドを使って、これらのグラフを作ることもできます。こうすると、描画のメソッドと、それぞれが使う引数を見つけやすくなります。

@@6@@

これらの`kind`のほかに、別のインターフェースを使う[DataFrame.hist()](#histograms)メソッドと[DataFrame.boxplot()](#box-plots)メソッドもあります。

最後に、`pandas.plotting`には、引数に[[Series]]や[[DataFrame]]を取る[描画関数](#plotting-tools)がいくつかあります。次のものです。

- [散布図行列](#scatter-matrix-plot)
- [アンドリュース曲線](#andrews-curves)
- [平行座標](#parallel-coordinates)
- [ラグプロット](#lag-plot)
- [自己相関プロット](#autocorrelation-plot)
- [ブートストラッププロット](#bootstrap-plot)
- [RadViz](#radviz)

グラフには、[誤差棒](#plotting-with-error-bars)や[表](#plotting-tables)を付けることもできます。

### 棒グラフ {#bar-plots}

ラベル付きの、時系列でないデータでは、棒グラフを作りたいことがあります。

@@7@@

DataFrameの[[DataFrame.plot.bar()|plot.bar()]]メソッドを呼び出すと、複数の系列の棒グラフができます。

@@8@@

積み上げ棒グラフを作るには、`stacked=True`を渡します。

@@9@@

横向きの棒グラフにするには、`barh`メソッドを使います。

@@10@@

### ヒストグラム {#histograms}

ヒストグラムは、[[DataFrame.plot.hist()]]メソッドと[[Series.plot.hist()]]メソッドで描けます。

@@11@@

`stacked=True`を使うと、ヒストグラムを積み上げられます。ビンの大きさは、`bins`キーワードで変えられます。

@@12@@

matplotlibの`hist`で使えるほかのキーワードも渡せます。たとえば、`orientation='horizontal'`と`cumulative=True`で、横向きの累積ヒストグラムを描けます。

@@13@@

詳しくは、[`hist`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.hist.html)メソッドと[matplotlibのhistのドキュメント](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.hist.html)を参照してください。

ヒストグラムを描く既存のインターフェース`DataFrame.hist`も、引き続き使えます。

@@14@@

[[DataFrame.hist()]]は、複数のサブプロットに各列のヒストグラムを描きます。

@@15@@

`by`キーワードを指定すると、グループごとのヒストグラムを描けます。

@@16@@

さらに、[[DataFrame.plot.hist()]]でも`by`キーワードを指定できます。

@@17@@

### 箱ひげ図 {#box-plots}

[[Series.plot.box()]]、[[DataFrame.plot.box()]]、[[DataFrame.boxplot()]]を呼び出して箱ひげ図を描くと、各列の値の分布を可視化できます。

たとえば、次の箱ひげ図は、[0,1)の一様乱数の10個の観測を5回試行したものを表します。

@@18@@

`color`キーワードを渡すと、箱ひげ図に色を付けられます。キーが`boxes`、`whiskers`、`medians`、`caps`の`dict`を渡せます。`dict`にないキーがある場合、対応するアーティストにはデフォルトの色が使われます。箱ひげ図には、外れ値のスタイルを指定する`sym`キーワードもあります。

`color`キーワードにほかの型の引数を渡すと、そのままmatplotlibに渡され、`boxes`、`whiskers`、`medians`、`caps`のすべての色付けに使われます。

色は、描かれるすべての箱に適用されます。もっと複雑な色付けをしたい場合は、[return_type](#visualization-box-return)を渡すと、描かれた各アーティストを取得できます。

@@19@@

matplotlibの`boxplot`で使えるほかのキーワードも渡せます。たとえば、`vert=False`と`positions`キーワードで、横向きで位置を指定した箱ひげ図を描けます。

@@20@@

詳しくは、[`boxplot`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.boxplot.html)メソッドと[matplotlibのboxplotのドキュメント](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.boxplot.html)を参照してください。

箱ひげ図を描く既存のインターフェース`DataFrame.boxplot`も、引き続き使えます。

@@21@@

`by`キーワード引数でグループを作ると、層別の箱ひげ図を作れます。例を示します。

@@22@@

描く列の一部を渡すことも、複数の列でグループ化することもできます。

@@23@@

[[DataFrame.plot.box()]]でもグループを作れます。例を示します。

@@24@@

<Anchor id="visualization-box-return" />

`boxplot`では、`return_type`キーワードで戻り値の型を制御できます。有効な選択肢は`{"axes", "dict", "both", None}`です。`DataFrame.boxplot`で`by`キーワードを使って作られる分割表示（ファセット）も、出力の型に影響します。

| `return_type` | 分割表示 | 出力の型 |
| --- | --- | --- |
| `None` | いいえ | axes |
| `None` | はい | axesの2次元ndarray |
| `'axes'` | いいえ | axes |
| `'axes'` | はい | axesのSeries |
| `'dict'` | いいえ | アーティストのdict |
| `'dict'` | はい | アーティストのdictのSeries |
| `'both'` | いいえ | 名前付きタプル |
| `'both'` | はい | 名前付きタプルのSeries |

`Groupby.boxplot`は、常に`return_type`の`Series`を返します。

@@25@@

上のサブプロットは、まず数値の列で分けられ、次に`g`列の値で分けられています。下のサブプロットは、まず`g`の値で分けられ、次に数値の列で分けられています。

@@26@@

### 面グラフ {#area-plot}

[[Series.plot.area()]]と[[DataFrame.plot.area()]]で、面グラフを作れます。面グラフは、デフォルトで積み上げられます。積み上げ面グラフを作るには、各列の値がすべて正か、すべて負でなければなりません。

入力データに`NaN`が含まれている場合は、自動的に0で埋められます。取り除いたり、別の値で埋めたりしたい場合は、`plot`を呼び出す前に[[DataFrame.dropna()|dataframe.dropna()]]か[[DataFrame.fillna()|dataframe.fillna()]]を使ってください。

@@27@@

積み上げないグラフを作るには、`stacked=False`を渡します。特に指定しない限り、アルファ値は0.5に設定されます。

@@28@@

### 散布図 {#scatter-plot}

[[DataFrame.plot.scatter()]]メソッドで、散布図を描けます。散布図では、x軸とy軸に数値の列が必要です。これらは`x`キーワードと`y`キーワードで指定できます。

@@29@@

1つのaxesに複数の列のグループを描くには、対象の`ax`を指定して`plot`メソッドを繰り返します。各グループを区別するために、`color`キーワードと`label`キーワードを指定することをおすすめします。

@@30@@

`c`キーワードに列の名前を指定すると、各点に色を付けられます。

@@31@@

`c`にカテゴリカルの列を渡すと、離散的なカラーバーが作られます。

@@32@@

matplotlibの[`scatter`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html)で使えるほかのキーワードも渡せます。次の例は、`DataFrame`の列をバブルの大きさとして使ったバブルチャートです。

@@33@@

詳しくは、[`scatter`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html)メソッドと[matplotlibのscatterのドキュメント](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html)を参照してください。

### 六角形ビンのグラフ {#hexagonal-bin-plot}

[[DataFrame.plot.hexbin()]]で、六角形ビンのグラフを作れます。データの密度が高すぎて各点を個別に描けない場合は、散布図の代わりにhexbinのグラフが役立ちます。

@@34@@

便利なキーワード引数に`gridsize`があります。これはx方向の六角形の数を制御し、デフォルトは100です。`gridsize`を大きくすると、ビンが小さくなり、数が増えます。

デフォルトでは、各`(x, y)`の点の周りの個数のヒストグラムが計算されます。`C`引数と`reduce_C_function`引数に値を渡すと、別の集約を指定できます。`C`は各`(x, y)`の点での値を指定します。`reduce_C_function`は、ビンの中のすべての値を1つの数にまとめる、引数が1つの関数です（例：`mean`、`max`、`sum`、`std`）。この例では、位置は列`a`と`b`で、値は列`z`で指定しています。ビンは、NumPyの`max`関数で集約されます。

@@35@@

詳しくは、[`hexbin`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.hexbin.html)メソッドと[matplotlibのhexbinのドキュメント](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.hexbin.html)を参照してください。

### 円グラフ {#pie-plot}

[[DataFrame.plot.pie()]]か[[Series.plot.pie()]]で、円グラフを作れます。データに`NaN`が含まれている場合は、自動的に0で埋められます。データに負の値がある場合は、`ValueError`が送出されます。

@@36@@

円グラフでは、正方形の図、つまり縦横比が1の図を使うのが最善です。幅と高さが等しい図を作るか、描いた後に、返された`axes`オブジェクトで`ax.set_aspect('equal')`を呼び出して、縦横比を等しくできます。

[[DataFrame]]の円グラフでは、`y`引数で対象の列を指定するか、`subplots=True`を指定する必要があることに注意してください。`y`を指定すると、選択した列の円グラフが描かれます。`subplots=True`を指定すると、各列の円グラフがサブプロットとして描かれます。デフォルトでは、各円グラフに凡例が描かれます。隠すには`legend=False`を指定します。

@@37@@

`labels`キーワードと`colors`キーワードを使って、各扇形のラベルと色を指定できます。

:::warning

pandasのほとんどのグラフでは、`label`引数と`color`引数を使います（「s」が付いていないことに注意してください）。[`matplotlib.pyplot.pie()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html)に合わせるために、ここでは`labels`と`colors`を使わなければなりません。

:::

扇形のラベルを隠したい場合は、`labels=None`を指定します。`fontsize`を指定すると、その値が扇形のラベルに適用されます。また、[`matplotlib.pyplot.pie()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html)で使えるほかのキーワードも使えます。

@@38@@

合計が1.0より小さい値を渡すと、合計が1になるように拡大されます。

@@39@@

詳しくは、[matplotlibのpieのドキュメント](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html)を参照してください。

## 欠損データのあるグラフ {#plotting-with-missing-data}

pandasは、欠損データを含む`DataFrame`や`Series`のグラフを、実用的に扱おうとします。欠損値は、グラフの種類によって、取り除かれるか、描かれずに残されるか、埋められます。

| グラフの種類 | NaNの扱い |
| --- | --- |
| 折れ線 | NaNのところを空ける |
| 折れ線（積み上げ） | 0で埋める |
| 棒 | 0で埋める |
| 散布図 | NaNを取り除く |
| ヒストグラム | NaNを（列ごとに）取り除く |
| 箱ひげ図 | NaNを（列ごとに）取り除く |
| 面 | 0で埋める |
| KDE | NaNを（列ごとに）取り除く |
| Hexbin | NaNを取り除く |
| 円 | 0で埋める |

これらのデフォルトが望むものでない場合や、欠損値の扱い方を明示したい場合は、グラフを描く前に[[DataFrame.fillna()|fillna()]]や[[DataFrame.dropna()|dropna()]]を使うことを検討してください。

## 描画ツール {#plotting-tools}

これらの関数は`pandas.plotting`からインポートでき、引数に[[Series]]や[[DataFrame]]を取ります。

### 散布図行列 {#scatter-matrix-plot}

`pandas.plotting`の`scatter_matrix`メソッドで、散布図行列を作れます。

@@40@@

### 密度プロット {#density-plot}

[[Series.plot.kde()]]メソッドと[[DataFrame.plot.kde()]]メソッドで、密度プロットを作れます。

@@41@@

### アンドリュース曲線 {#andrews-curves}

アンドリュース曲線を使うと、多変量データを多数の曲線として描けます。曲線は、標本の属性をフーリエ級数の係数として使って作られます。詳しくは[Wikipediaの項目](https://en.wikipedia.org/wiki/Andrews_plot)を参照してください。これらの曲線をクラスごとに異なる色で描くと、データのまとまり（クラスター）を可視化できます。同じクラスの標本に属する曲線は、普通は互いに近く、大きな構造を作ります。

**注意**：「Iris」データセットは[こちら](https://raw.githubusercontent.com/pandas-dev/pandas/main/pandas/tests/io/data/csv/iris.csv)で入手できます。

@@42@@

### 平行座標 {#parallel-coordinates}

平行座標は、多変量データを描く手法です。入門として[Wikipediaの項目](https://en.wikipedia.org/wiki/Parallel_coordinates)を参照してください。平行座標を使うと、データのクラスターを見たり、ほかの統計量を視覚的に推定したりできます。平行座標では、点はつながった線分で表されます。それぞれの縦線が1つの属性を表します。つながった線分の1組が、1つのデータ点を表します。クラスターになりやすい点は、近くに現れます。

@@43@@

### ラグプロット {#lag-plot}

ラグプロットは、データセットや時系列がランダムかどうかを調べるために使います。ランダムなデータなら、ラグプロットに構造は現れないはずです。ランダムでない構造は、基になるデータがランダムでないことを示唆します。`lag`引数を渡せます。`lag=1`の場合、このグラフは、実質的に`data[:-1]`と`data[1:]`の関係を描いたものです。

@@44@@

### 自己相関プロット {#autocorrelation-plot}

自己相関プロットは、時系列がランダムかどうかを調べるためによく使われます。さまざまな時間のラグで、データの値の自己相関を計算して行います。時系列がランダムなら、どの時間のラグでも自己相関は0に近くなるはずです。時系列がランダムでないなら、1つ以上の自己相関が、0から有意に離れます。グラフに表示される水平線は、95%と99%の信頼帯に対応します。破線が99%の信頼帯です。自己相関プロットについて詳しくは、[Wikipediaの項目](https://en.wikipedia.org/wiki/Correlogram)を参照してください。

@@45@@

### ブートストラッププロット {#bootstrap-plot}

ブートストラッププロットは、平均、中央値、中点などの統計量の不確かさを、視覚的に評価するために使います。データセットから、指定した大きさのランダムな部分集合を選び、その部分集合について対象の統計量を計算し、これを指定した回数だけ繰り返します。その結果のグラフとヒストグラムが、ブートストラッププロットになります。

@@46@@

### RadViz {#radviz}

RadVizは、多変量データを可視化する方法です。ばねの張力を最小化する単純なアルゴリズムに基づいています。基本的には、平面上にいくつかの点を配置します。ここでは、単位円上に等間隔で並べます。それぞれの点が、1つの属性を表します。次に、データセットの各標本が、これらの点のそれぞれにばねでつながれていると考えます。ばねの硬さは、その属性の数値に比例します（値は単位区間に正規化されます）。平面上で標本が落ち着く点（標本に働く力がつり合う点）に、標本を表す点が描かれます。標本が属するクラスによって、異なる色が付けられます。詳しくは、Rのパッケージ[Radviz](https://cran.r-project.org/web/packages/Radviz/index.html)を参照してください。

**注意**：「Iris」データセットは[こちら](https://raw.githubusercontent.com/pandas-dev/pandas/main/pandas/tests/io/data/csv/iris.csv)で入手できます。

@@47@@

## グラフの書式 {#plot-formatting}

### グラフのスタイルの設定 {#setting-the-plot-style}

バージョン1.5以降、matplotlibには、あらかじめ設定された描画のスタイルがいくつも用意されています。スタイルを設定すると、グラフを望む外観に簡単にできます。グラフを作る前に`matplotlib.style.use(my_plot_style)`を呼び出すだけで、スタイルを設定できます。たとえば、ggplotの形式のグラフにするには、`matplotlib.style.use('ggplot')`と書きます。

使えるスタイルの名前は`matplotlib.style.available`で確認でき、とても簡単に試せます。

### グラフのスタイルの一般的な引数 {#general-plot-style-arguments}

ほとんどの描画のメソッドには、返されるグラフのレイアウトと書式を制御する、一連のキーワード引数があります。

@@48@@

それぞれの種類のグラフ（例：`line`、`bar`、`scatter`）では、追加のキーワード引数が、対応するmatplotlibの関数（[`ax.plot()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.plot.html)、[`ax.bar()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.bar.html)、[`ax.scatter()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.scatter.html)）に渡されます。これらを使うと、pandasが提供する範囲を超えて、さらにスタイルを制御できます。

### 凡例の制御 {#controlling-the-legend}

凡例はデフォルトで表示されます。`legend`引数を`False`に設定すると、凡例を隠せます。

@@49@@

### ラベルの制御 {#controlling-the-labels}

`xlabel`引数と`ylabel`引数を設定すると、x軸とy軸に独自のラベルを付けられます。デフォルトでは、pandasはxlabelにインデックスの名前を使い、ylabelは空のままにします。

@@50@@

### 目盛 {#scales}

`logy`を渡すと、Y軸を対数目盛にできます。

@@51@@

キーワード引数`logx`と`loglog`も参照してください。

### 第2のy軸への描画 {#plotting-on-a-secondary-y-axis}

第2のy軸にデータを描くには、`secondary_y`キーワードを使います。

@@52@@

`DataFrame`の一部の列を第2のy軸に描くには、`secondary_y`キーワードに列名を指定します。

@@53@@

第2のy軸に描いた列には、凡例で自動的に「(right)」という印が付くことに注意してください。自動の印を付けないようにするには、`mark_right=False`キーワードを使います。

@@54@@

### 時系列のグラフの独自フォーマッター {#custom-formatters-for-timeseries-plots}

pandasには、時系列のグラフ用の独自フォーマッターがあります。これらは、日付と時刻の軸ラベルの書式を変えます。デフォルトでは、独自フォーマッターは、[[DataFrame.plot()]]か[[Series.plot()]]でpandasが作ったグラフだけに適用されます。matplotlibで作ったものを含む、すべてのグラフに適用するには、オプション`pd.options.plotting.matplotlib.register_converters = True`を設定するか、[[plotting.register_matplotlib_converters()|pandas.plotting.register_matplotlib_converters()]]を使います。

### 目盛の分解能の調整を抑える {#suppressing-tick-resolution-adjustment}

pandasには、頻度が規則的な時系列データについて、目盛の分解能を自動的に調整する機能があります。pandasが頻度の情報を推測できない限られた場合（たとえば、外部で作った`twinx`）には、位置をそろえるために、この動作を抑えることができます。

デフォルトの動作は次のとおりです。x軸の目盛ラベルの付き方に注目してください。

@@55@@

`x_compat`引数を使うと、この動作を抑えられます。

@@56@@

抑える必要のあるグラフが複数ある場合は、`pandas.plotting.plot_params`の`use`メソッドを`with`文で使えます。

@@57@@

### 日付の目盛の自動調整 {#automatic-date-tick-adjustment}

`TimedeltaIndex`は、matplotlibネイティブの目盛位置決めのメソッドを使うようになりました。目盛ラベルが重なる図では、matplotlibの日付の目盛の自動調整を呼び出すと便利です。

[`autofmt_xdate`](https://matplotlib.org/stable/api/_as_gen/matplotlib.figure.Figure.autofmt_xdate.html)メソッドを参照してください。

### サブプロット {#subplots}

`subplots`キーワードを使うと、`DataFrame`の各`Series`を別々の軸に描けます。

@@58@@

### レイアウトの使用と複数の軸の指定 {#using-layout-and-targeting-multiple-axes}

サブプロットのレイアウトは、`layout`キーワードで指定できます。`(行数, 列数)`を受け付けます。`layout`キーワードは、`hist`と`boxplot`でも使えます。入力が無効な場合は、`ValueError`が送出されます。

`layout`で指定した行数×列数に収まる軸の数は、必要なサブプロットの数以上でなければなりません。レイアウトに必要な数より多くの軸が収まる場合、空の軸は描かれません。NumPy配列の`reshape`メソッドと同じように、一方の次元に`-1`を使うと、もう一方から、必要な行数または列数が自動的に計算されます。

@@59@@

上の例は、次のようにするのと同じです。

@@60@@

必要な列の数（3）は、描く系列の数と、指定した行の数（2）から推測されます。

事前に作った複数の軸を、`ax`キーワードにリストのようなもので渡せます。これにより、もっと複雑なレイアウトにできます。渡す軸の数は、描くサブプロットの数と同じでなければなりません。

`ax`キーワードで複数の軸を渡した場合、`layout`、`sharex`、`sharey`キーワードは出力に影響しません。`sharex=False`と`sharey=False`を明示的に渡してください。渡さないと、警告が表示されます。

@@61@@

もう1つの方法は、[[Series.plot()]]に`ax`引数を渡して、特定の軸に描くことです。

@@62@@

@@63@@

### 誤差棒の付いたグラフ {#plotting-with-error-bars}

[[DataFrame.plot()]]と[[Series.plot()]]では、誤差棒の付いたグラフを描けます。

水平方向と垂直方向の誤差棒は、[[DataFrame.plot()|plot()]]のキーワード引数`xerr`と`yerr`に指定できます。誤差の値は、さまざまな形式で指定できます。

- 誤差の[[DataFrame]]または`dict`。列名が、描く[[DataFrame]]の`columns`属性か、[[Series]]の`name`属性に一致するもの
- `str`。描く[[DataFrame]]のどの列に誤差の値が含まれるかを示すもの
- そのままの値（`list`、`tuple`、`np.ndarray`）。描く[[DataFrame]]/[[Series]]と同じ長さでなければならない

生のデータから、グループの平均を標準偏差とともに簡単に描く方法の例を示します。

@@64@@

非対称の誤差棒にも対応していますが、この場合は誤差の値をそのまま指定しなければなりません。長さ`N`の[[Series]]では、下と上（または左と右）の誤差を示す`2xN`の配列を指定します。`MxN`の[[DataFrame]]では、非対称の誤差を`Mx2xN`の配列にします。

非対称の誤差棒を使って、最小と最大の範囲を描く方法の例を示します。

@@65@@

### 表の描画 {#plotting-tables}

[[DataFrame.plot()]]と[[Series.plot()]]は、`table`キーワードによるmatplotlibの表の描画に対応しています。`table`キーワードは、`bool`、[[DataFrame]]、[[Series]]を受け付けます。表を描く簡単な方法は、`table=True`を指定することです。データは、matplotlibのデフォルトのレイアウトに合わせて転置されます。

@@66@@

また、`table`キーワードに別の[[DataFrame]]や[[Series]]を渡せます。データは、printメソッドで表示されるとおりに描かれます（自動的に転置されません）。必要なら、次の例のように手動で転置してください。

@@67@@

[[DataFrame]]や[[Series]]から表を作り、`matplotlib.Axes`のインスタンスに追加する、補助関数`pandas.plotting.table`もあります。この関数では、matplotlibの[table](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.table.html)のキーワードを使えます。

@@68@@

**注意**：さらに装飾するために、`axes.tables`プロパティを使って、軸の上の表のインスタンスを取得できます。詳しくは、[matplotlibのtableのドキュメント](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.table.html)を参照してください。

### カラーマップ {#colormaps}

多数の列を描くときに起こりうる問題は、デフォルトの色が繰り返されるために、一部の系列を区別しにくくなることです。これを解決するために、`DataFrame`の描画では`colormap`引数を使えます。この引数は、Matplotlibの[カラーマップ](https://matplotlib.org/stable/api/cm_api.html)か、Matplotlibに登録されたカラーマップの名前の文字列を受け付けます。matplotlibのデフォルトのカラーマップの一覧は、[こちら](https://matplotlib.org/stable/gallery/color/colormap_reference.html)で見られます。

matplotlibは線のグラフでのカラーマップに直接対応していないので、色は、`DataFrame`の列の数で決まる均等な間隔に基づいて選ばれます。背景色は考慮されないので、カラーマップによっては、線が見えにくくなります。

cubehelixカラーマップを使うには、`colormap='cubehelix'`を渡します。

@@69@@

カラーマップそのものを渡すこともできます。

@@70@@

カラーマップは、棒グラフのような、ほかの種類のグラフでも使えます。

@@71@@

平行座標のグラフ：

@@72@@

アンドリュース曲線のグラフ：

@@73@@

## Matplotlibで直接描く {#plotting-directly-with-matplotlib}

場合によっては、matplotlibで直接グラフを作るほうがよいことや、そうする必要があることもあります。たとえば、ある種類のグラフやカスタマイズに、pandasが（まだ）対応していない場合です。`Series`と`DataFrame`オブジェクトは配列のように動作するので、明示的に変換しなくても、matplotlibの関数に直接渡せます。

pandasは、日付のインデックスを認識するフォーマッターとロケーターも自動的に登録します。これにより、matplotlibで使えるほぼすべての種類のグラフで、日付と時刻を扱えるようになります。この書式は、pandasで描いた場合ほど洗練されてはいませんが、多数の点を描くときはこちらのほうが高速なことがあります。

@@74@@

## 描画バックエンド {#plotting-backends}

pandasは、第三者の描画バックエンドで拡張できます。主な考え方は、Matplotlibに基づく標準のもの以外の描画バックエンドを、利用者が選べるようにすることです。

これは、`plot`関数の`backend`引数に「backend.module」を渡して行えます。例を示します。

@@75@@

また、このオプションを全体で設定することもでき、そうすると`plot`を呼び出すたびにキーワードを指定する必要がなくなります。例を示します。

@@76@@

または、次のようにします。

@@77@@

これは、おおよそ次と同じです。

@@78@@

これで、バックエンドのモジュールは、ほかの可視化ツール（Bokeh、Altair、hvplotなど）を使ってグラフを生成できます。pandasのバックエンドを実装しているライブラリの一部は、[エコシステムのページ](https://pandas.pydata.org/community/ecosystem.html)に載っています。

開発者向けのガイドは、[描画バックエンド](doc:development/extending.html#extending-plotting-backends)を参照してください。
