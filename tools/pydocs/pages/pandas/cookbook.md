# クックブック

ここには、便利なpandasのレシピの、*短くて親しみやすい*例とリンクを集めています。

Stack OverflowとGitHubへのリンクを補うために、できるだけ、単純化して短くまとめた、初心者にわかりやすい例を入れています。リンク先の多くには、ここにある例より詳しい情報があります。

pandas（pd）とNumPy（np）だけは、省略名でインポートしています。それ以外は、新しい利用者のために明示的にインポートしています。

## イディオム {#idioms}

pandasの気の利いた`イディオム`を紹介します。

[1つの列でのif-then/if-then-elseと、別の1つ以上の列への代入](https://stackoverflow.com/questions/17128302/python-pandas-idiom-for-if-then-else)

@@1@@

### if-then… {#if-then}

1つの列でのif-then

@@2@@

2つの列に代入するif-then

@@3@@

異なる条件の行をもう1つ加えて、elseの処理を行う

@@4@@

または、マスクを用意してからpandasのwhereを使う

@@5@@

[NumPyのwhere()を使ったif-then-else](https://stackoverflow.com/questions/19913659/pandas-conditional-creation-of-a-series-dataframe-column)

@@6@@

### 分割 {#splitting}

[ブール値の条件でフレームを分割する](https://stackoverflow.com/questions/14957116/how-to-split-a-dataframe-according-to-a-boolean-criterion)

@@7@@

### 条件の組み立て {#building-criteria}

[複数の列の条件で選択する](https://stackoverflow.com/questions/15315452/selecting-with-complex-criteria-from-pandas-dataframe)

@@8@@

……and（代入しなければSeriesを返す）

@@9@@

……or（代入しなければSeriesを返す）

@@10@@

……or（代入するとDataFrameを変更する）

@@11@@

[argsortを使って、特定の値に最も近いデータの行を選択する](https://stackoverflow.com/questions/17758023/return-rows-in-a-dataframe-closest-to-a-user-defined-number)

@@12@@

[二項演算子を使って、条件のリストを動的にまとめる](https://stackoverflow.com/questions/21058254/pandas-boolean-operation-in-a-python-list/21058331)

@@13@@

直接書くこともできます。

@@14@@

……または、動的に組み立てた条件のリストを使って行えます。

@@15@@

### 行や列の繰り返し {#repeating-rows-or-columns}

[[Series.repeat()]]とは違って、`DataFrame`には`repeat`メソッドがありません。行（または列）のラベルを繰り返して[[DataFrame.reindex()]]に渡すと、同じ結果が得られます。この方法では、繰り返す軸のラベルに重複がないことが必要です。（[#42943](https://github.com/pandas-dev/pandas/issues/42943)）

@@16@@

代わりに[[DataFrame.iloc]]で位置を繰り返すと、ラベルに重複があるかどうかに関係なく動作します。

@@17@@

### 範囲を行に展開する {#expanding-ranges-into-rows}

`start`と`stop`の値の列があるとき、各行を、`range(start, stop)`の値ごとに1行になるように展開します。行ごとに`range`を適用して[[Series.explode()]]を呼び出す方法は単純ですが、入力が大きいと遅くなります。[`numpy.repeat()`](https://numpy.org/doc/stable/reference/generated/numpy.repeat.html)を使うベクトル化した方法のほうが、特に展開する行が多い場合にずっと高速です。（[#39630](https://github.com/pandas-dev/pandas/issues/39630)）

@@18@@

## 選択 {#selection}

### DataFrame {#dataframes}

[インデックス操作](doc:user_guide/indexing.html#indexing)のドキュメント。

[行のラベルと値の条件の両方を使う](https://stackoverflow.com/questions/14725068/pandas-using-row-labels-in-boolean-indexing)

@@19@@

ラベルに基づくスライスにはlocを、位置によるスライスにはilocを使う（[#2904](https://github.com/pandas-dev/pandas/issues/2904)）

@@20@@

明示的なスライスの方法が2つと、3つ目の一般的な場合があります。

1. 位置に基づく（Pythonのスライスの形式：終わりを含まない）
2. ラベルに基づく（Pythonとは異なるスライスの形式：終わりを含む）
3. 一般（どちらのスライスの形式にもなる：スライスに含まれるのがラベルか位置かによる）

@@21@@

インデックスが、0以外から始まる整数や、増分が1でない整数からなる場合は、曖昧さが生じます。

@@22@@

[反転演算子（~）を使って、マスクの補集合を取る](https://stackoverflow.com/q/14986510)

@@23@@

[pandasのDataFrameから、連続するn行をランダムに取り出すには？](https://stackoverflow.com/questions/67349588/how-to-randomly-extract-n-contiguous-rows-in-a-pandas-dataframe)

@@24@@

### 新しい列 {#new-columns}

[DataFrame.map（以前の名前はapplymap）を使って、新しい列を効率的かつ動的に作る](https://stackoverflow.com/questions/16575868/efficiently-creating-additional-columns-in-a-pandas-dataframe-using-map)

@@25@@

[groupbyでmin()を使うときに、ほかの列を残す](https://stackoverflow.com/q/23394476)

@@26@@

方法1：idxmin()で最小値のインデックスを取得する

@@27@@

方法2：ソートしてから、それぞれの最初のものを取る

@@28@@

インデックスを除いて、結果が同じであることに注目してください。

## マルチインデックス {#multiindexing}

[マルチインデックス](doc:user_guide/advanced.html#advanced-hierarchical)のドキュメント。

[ラベル付きのフレームからMultiIndexを作る](https://stackoverflow.com/questions/14916358/reshaping-dataframes-in-pandas-based-on-column-labels)

@@29@@

### 算術演算 {#arithmetic}

[ブロードキャストが必要なMultiIndexで算術演算を行う](https://stackoverflow.com/questions/19501510/divide-entire-pandas-multiindex-dataframe-by-dataframe-variable/19502176#19502176)

@@30@@

### スライス {#slicing}

[xsでMultiIndexをスライスする](https://stackoverflow.com/questions/12590131/how-to-slice-multindex-columns-in-pandas-dataframes)

@@31@@

1番目のレベルと、1番目の軸（インデックス）の断面を取るには、次のようにします。

@@32@@

……次は、1番目の軸の2番目のレベルです。

@@33@@

[xsでMultiIndexをスライスする：方法2](https://stackoverflow.com/questions/14964493/multiindex-based-indexing-in-pandas)

@@34@@

[xsでMultiIndexの一部を設定する](https://stackoverflow.com/questions/19319432/pandas-selecting-a-lower-level-in-a-dataframe-to-do-a-ffill)

### ソート {#sorting}

[MultiIndexで、特定の列、または順序付きの列のリストでソートする](https://stackoverflow.com/q/14733871)

@@35@@

部分選択と、ソートされている必要性（[#2995](https://github.com/pandas-dev/pandas/issues/2995)）

### レベル {#levels}

[マルチインデックスの先頭にレベルを加える](https://stackoverflow.com/questions/14744068/prepend-a-level-to-a-pandas-multiindex)

@@36@@

`pd.concat`の`keys`引数を使って、既存の行のMultiIndexの先頭に、一定のラベルを加えます。

@@37@@

[階層的な列を平らにする](https://stackoverflow.com/q/14507794)

@@38@@

ジェネレーター式を使って、つなぐ前に空文字列の2番目のレベルを取り除きます。これにより、`("USAF", "")`は`"USAF_"`ではなく`"USAF"`になります。実際の集約のラベルを持つ列は、普通につながれます。つまり、`("tempf", "max")`は`"tempf_max"`に、`("s_PC", "sum")`は`"s_PC_sum"`になります。

@@39@@

## 欠損データ {#missing-data}

[欠損データ](doc:user_guide/missing_data.html#missing-data)のドキュメント。

逆順にした時系列を前方に穴埋めする

@@40@@

[NaNの値でcumsumをリセットする](https://stackoverflow.com/questions/18196811/cumsum-reset-at-nan)

### 置き換え {#replace}

[後方参照を使ったreplace](https://stackoverflow.com/questions/16818871/extracting-value-and-creating-new-column-out-of-it)

## グループ化 {#grouping}

[グループ化](doc:user_guide/groupby.html#groupby)のドキュメント。

[applyを使った基本的なグループ化](https://stackoverflow.com/questions/15322632/python-pandas-df-groupy-agg-column-reference-in-agg)

aggとは違って、applyの呼び出し可能オブジェクトには、すべての列にアクセスできる部分的なDataFrameが渡されます。

@@41@@

[get_groupの使用](https://stackoverflow.com/questions/14734533/how-to-access-pandas-groupby-dataframe-by-key)

@@42@@

[グループの異なる項目に適用する](https://stackoverflow.com/questions/15262134/apply-different-functions-to-different-items-in-group-object-python-pandas)

@@43@@

[拡張ウィンドウのapply](https://stackoverflow.com/questions/14542145/reductions-down-a-column-in-pandas)

@@44@@

[一部の値を、グループの残りの平均で置き換える](https://stackoverflow.com/questions/14760757/replacing-values-with-groupby-means)

@@45@@

[集約したデータでグループをソートする](https://stackoverflow.com/questions/14941366/pandas-sort-by-group-aggregate-and-column)

@@46@@

[複数の集約した列を作る](https://stackoverflow.com/questions/14897100/create-multiple-columns-in-pandas-aggregation-function)

@@47@@

[値の個数の列を作り、DataFrameに代入し直す](https://stackoverflow.com/q/17709270)

@@48@@

[インデックスに基づいて、列の値をグループごとにずらす](https://stackoverflow.com/q/23198053/190597)

@@49@@

[各グループから最大値の行を選択する](https://stackoverflow.com/q/26701849/190597)

@@50@@

[Pythonのitertools.groupbyのようなグループ化](https://stackoverflow.com/q/29142487/846892)

@@51@@

### 拡張するデータ {#expanding-data}

[位置合わせと現在までの累計](https://stackoverflow.com/questions/15489011/python-time-series-alignment-and-to-date-functions)

[個数ではなく値に基づくローリング計算のウィンドウ](https://stackoverflow.com/questions/14300768/pandas-rolling-computation-with-window-based-on-values-instead-of-counts)

[時間の間隔によるローリング平均](https://stackoverflow.com/questions/15771472/pandas-rolling-mean-by-time-interval)

### フレームの分割 {#splitting-1}

[フレームの分割](https://stackoverflow.com/questions/13353233/best-way-to-split-a-dataframe-given-an-edge/15449992#15449992)

行に含まれる条件に基づく区切りで分割した、データフレームのリストを作ります。

@@52@@

### ピボット {#pivot}

[ピボット](doc:user_guide/reshaping.html#reshaping-pivot)のドキュメント。

[部分和と小計](https://stackoverflow.com/a/15574875)

@@53@@

[Rのplyrのような度数表](https://stackoverflow.com/questions/15589354/frequency-tables-in-pandas-like-plyr-in-r)

@@54@@

[前年比のデータでpandasのDataFrameを描く](https://stackoverflow.com/questions/30379789/plot-pandas-data-frame-with-year-over-year-data)

年と月のクロス集計を作るには、次のようにします。

@@55@@

### 適用（apply） {#apply}

[applyによる整理：埋め込まれたリストをMultiIndexのフレームにする](https://stackoverflow.com/questions/17349981/converting-pandas-dataframe-with-categorical-values-into-binary-values)

@@56@@

[DataFrameのローリングapplyでSeriesを返す](https://stackoverflow.com/questions/19121854/using-rolling-apply-on-a-dataframe-object)

複数の列へのローリングapplyで、関数がSeriesを計算してから、そのSeriesのスカラーを返す場合

@@57@@

[DataFrameのローリングapplyでスカラーを返す](https://stackoverflow.com/questions/21040766/python-pandas-rolling-apply-two-column-input-into-function/21045831#21045831)

複数の列へのローリングapplyで、関数がスカラーを返す場合（出来高加重平均価格）

@@58@@

## 時系列 {#timeseries}

### 時間の距離で重み付けしたローリングの集約 {#time-distance-weighted-rolling-aggregations}

時間に基づくローリングウィンドウの中で、減衰する重みを付けた集約を適用できます。重みは、ウィンドウの中の最も新しいタイムスタンプから、各観測がどれだけ離れているかで決まります。これは、ローリングの統計量に、古い値より新しい値を大きく反映させたい場合に役立ちます。特に、観測の時間の間隔が均等でない場合に便利です。

この方法は`rolling.apply`を使い、ウィンドウごとに重みを計算し直すので、大きなデータセットでは遅くなることがあります。

@@59@@

[時刻の間](https://stackoverflow.com/questions/14539992/pandas-drop-rows-outside-of-time-range)

[between_timeのインデクサーの使用](https://stackoverflow.com/questions/17559885/pandas-dataframe-mask-based-on-index)

[週末を除き、特定の時刻だけを含む日時の範囲を作る](https://stackoverflow.com/a/24014440)

[ベクトル化された参照](https://stackoverflow.com/questions/13893227/vectorized-look-up-of-values-in-pandas-dataframe)

[時系列の集約とグラフ](https://nipunbatra.github.io/blog/posts/2013-05-01-aggregation-timeseries.html)

列が時刻で行が日の行列を、時系列の形の連続した行の並びにする。[PythonのpandasのDataFrameを並べ替えるには？](https://stackoverflow.com/questions/15432659/how-to-rearrange-a-python-pandas-dataframe)

[指定した頻度に時系列を再インデックスするときの重複への対処](https://stackoverflow.com/questions/22244383/pandas-df-refill-adding-two-columns-of-different-shape)

DatetimeIndexの各要素について、その月の最初の日を計算する

@@60@@

開始時刻と終了時刻を持つ出来事を表す行を複数の行に分割し、各行が固定の頻度の1つの区間に収まるようにします。追加の列は分割した各行に複製され、元の行ラベルによって、それぞれがどの出来事から来たかがわかります。（[#34836](https://github.com/pandas-dev/pandas/issues/34836)）

@@61@@

### リサンプリング {#resampling}

[リサンプリング](doc:user_guide/timeseries.html#timeseries-resampling)のドキュメント。

[値の時間によるグループ化に、TimeGrouperの代わりにGrouperを使う](https://stackoverflow.com/questions/15297053/how-can-i-divide-single-values-of-a-dataframe-by-monthly-averages)

[欠損値のある、時間によるグループ化](https://stackoverflow.com/questions/33637312/pandas-grouper-by-frequency-with-completeness-requirement)

Grouperの有効な頻度の引数：[時系列](doc:user_guide/timeseries.html#timeseries-offset-aliases)

[MultiIndexを使ったグループ化](https://stackoverflow.com/questions/41483763/pandas-timegrouper-on-multiindex)

TimeGrouperと別のグループ化を使って部分グループを作り、独自の関数を適用する（[#3791](https://github.com/pandas-dev/pandas/issues/3791)）

[独自の期間でのリサンプリング](https://stackoverflow.com/questions/15408156/resampling-with-custom-periods)

[新しい日を加えずに、日中のフレームをリサンプリングする](https://stackoverflow.com/questions/14898574/resample-intraday-pandas-dataframe-without-add-new-days)

[分単位のデータをリサンプリングする](https://stackoverflow.com/questions/14861023/resampling-minute-data)

[groupbyを使ったリサンプリング](https://stackoverflow.com/q/18677271/564538)

## マージ {#merge}

[結合](doc:user_guide/merging.html#merging-join)のドキュメント。

[インデックスが重なる2つのデータフレームを連結する（Rのrbindの再現）](https://stackoverflow.com/questions/14988480/pandas-version-of-rbind)

@@62@@

dfの作り方によっては、`ignore_index`が必要なことがあります。

@@63@@

DataFrameの自己結合（[#2996](https://github.com/pandas-dev/pandas/issues/2996)）

@@64@@

[インデックスを設定して結合する方法](https://stackoverflow.com/questions/14341805/pandas-merge-pd-merge-how-to-set-the-index-and-join)

[KDBのようなasof結合](https://stackoverflow.com/questions/12322289/kdb-like-asof-join-for-timeseries-data-in-pandas/12336039#12336039)

[値に基づく条件での結合](https://stackoverflow.com/questions/15581829/how-to-perform-an-inner-or-outer-join-of-dataframes-with-pandas-on-non-simplisti)

[searchsortedを使って、範囲の中の値に基づいてマージする](https://stackoverflow.com/questions/25125626/pandas-merge-with-logic/2512764)

## 描画 {#plotting}

[描画](doc:user_guide/visualization.html#visualization)のドキュメント。

[MatplotlibをRのような見た目にする](https://stackoverflow.com/questions/14349055/making-matplotlib-graphs-look-like-r-by-default)

[x軸の主目盛と補助目盛のラベルを設定する](https://stackoverflow.com/questions/12945971/pandas-timeseries-plot-setting-x-axis-major-and-minor-ticks-and-labels)

[IPythonのJupyterノートブックで複数のグラフを描く](https://stackoverflow.com/questions/16392921/make-more-than-one-chart-in-same-ipython-notebook-cell)

[複数の線のグラフを作る](https://stackoverflow.com/questions/16568964/make-a-multiline-plot-from-csv-file-in-matplotlib)

[ヒートマップを描く](https://stackoverflow.com/questions/17050202/plot-timeseries-of-histograms-in-python)

[時系列のグラフに注釈を付ける](https://stackoverflow.com/questions/11067368/annotate-time-series-plot-in-matplotlib)

[時系列のグラフに注釈を付ける：その2](https://stackoverflow.com/questions/17891493/annotating-points-from-a-pandas-dataframe-in-matplotlib-plot)

[Pandas、Vincent、xlsxwriterを使って、Excelファイルに埋め込みのグラフを生成する](https://pandas-xlsxwriter-charts.readthedocs.io/)

[層別の変数の四分位ごとの箱ひげ図](https://stackoverflow.com/questions/23232989/boxplot-stratified-by-column-in-python-pandas)

@@65@@

## データの入出力 {#data-in-out}

[SQLとHDF5の性能の比較](https://stackoverflow.com/q/16628329)

### CSV {#csv}

[CSV](doc:user_guide/io.html#io-read-csv-table)のドキュメント

[read_csvの実際](https://www.datacamp.com/tutorial/pandas-read-csv)

[csvに追記する](https://stackoverflow.com/questions/17134942/pandas-dataframe-output-end-of-csv)

[csvをチャンクごとに読み込む](https://stackoverflow.com/questions/11622652/large-persistent-dataframe-in-pandas/12193309#12193309)

条件に一致する行だけを、チャンクごとに読み込みます。ファイル全体ではなく、一度に`chunksize`の行だけが読み込まれます。（[#32072](https://github.com/pandas-dev/pandas/issues/32072)）

@@66@@

[フレームの最初の数行を読み込む](https://stackoverflow.com/questions/15008970/way-to-read-first-few-lines-for-pandas-dataframe)

`gzip/bz2`（`read_csv`が直接扱える圧縮形式）以外で圧縮されたファイルを読み込みます。この例は`WinZip`で圧縮されたファイルのものですが、コンテキストマネージャーの中でファイルを開き、そのハンドルを使って読み込むという一般的な方法です。[こちらを参照](https://stackoverflow.com/questions/17789907/pandas-convert-winzipped-csv-file-to-data-frame)

[ファイルからdtypeを推測する](https://stackoverflow.com/questions/15555005/get-inferred-dataframe-types-iteratively-using-chunksize)

不正な行への対処（[#2886](https://github.com/pandas-dev/pandas/issues/2886)）

`read_csv`のコメントの文字を含むフィールドは、引用符で囲まれていないと、読み込むときに途中で切られます。`quoting=csv.QUOTE_NONNUMERIC`を指定して書き込むと、すべての文字列が引用符で囲まれます。読み込むときに引用符を考慮するのは、デフォルトのCエンジンだけであることに注意してください。`engine="python"`では、引用符に関係なくコメントが取り除かれます。（[#27637](https://github.com/pandas-dev/pandas/issues/27637)）

@@67@@

[複数行のインデックスのCSVを、重複を書き込まずに出力する](https://stackoverflow.com/questions/17349574/pandas-write-multiindex-rows-with-to-csv)

#### 複数のファイルを読み込んで1つのDataFrameを作る {#reading-multiple-files-to-create-a-single-dataframe}

複数のファイルを1つのDataFrameにまとめる最善の方法は、個々のフレームを1つずつ読み込み、すべてをリストに入れてから、[[concat()|pd.concat()]]を使ってリストの中のフレームをまとめることです。

@@68@@

同じ方法で、パターンに一致するすべてのファイルを読み込めます。`glob`を使う例を示します。

@@69@@

最後に、この方法は、[ioのドキュメント](doc:user_guide/io.html#io)で説明しているほかの`pd.read_*(...)`関数でも使えます。

#### 複数の列にある日付の成分の解析 {#parsing-date-components-in-multi-columns}

複数の列にある日付の成分の解析は、formatを指定すると高速になります。

@@70@@

#### ヘッダーとデータの間の行を飛ばす {#skip-row-between-header-and-data}

@@71@@

##### 方法1：飛ばす行を明示的に渡す {#option-1-pass-rows-explicitly-to-skip-rows}

@@72@@

##### 方法2：列名を読み込んでからデータを読み込む {#option-2-read-column-names-and-then-data}

@@73@@

### SQL {#sql}

[SQL](doc:user_guide/io.html#io-sql)のドキュメント

[SQLを使ってデータベースから読み込む](https://stackoverflow.com/questions/10065051/python-pandas-and-databases-like-mysql)

### Excel {#excel}

[Excel](doc:user_guide/io.html#io-excel)のドキュメント

[ファイルのようなハンドルから読み込む](https://stackoverflow.com/questions/15588713/sheets-of-excel-workbook-from-a-url-into-a-pandas-dataframe)

[XlsxWriterの出力の書式を変更する](https://pbpython.com/improve-pandas-excel-output.html)

表示されているシートだけを読み込む（[#19842](https://github.com/pandas-dev/pandas/issues/19842#issuecomment-892150745)）

### HTML {#html}

[デフォルトのリクエストヘッダーを処理できないサーバーから、HTMLの表を読み込む](https://stackoverflow.com/a/18939272/564538)

### HDFStore {#hdfstore}

[HDFStore](doc:user_guide/io.html#io-hdf5)のドキュメント

[タイムスタンプのインデックスを使った単純なクエリ](https://stackoverflow.com/questions/13926089/selecting-columns-from-pandas-hdfstore-table)

リンクした複数の表の階層を使って、種類の異なるデータを管理する（[#3032](https://github.com/pandas-dev/pandas/issues/3032)）

[数百万行のディスク上の表をマージする](https://stackoverflow.com/questions/14614512/merging-two-tables-with-millions-of-rows-in-python/14617925#14617925)

[複数のプロセスやスレッドからストアに書き込むときの不整合を避ける](https://stackoverflow.com/a/29014295/2858145)

大きなストアの重複をチャンクごとに取り除く。実質的には再帰的な集約の操作です。csvファイルからデータを受け取り、日付を解析しながらチャンクごとにストアを作る関数を示しています。[こちらを参照](https://stackoverflow.com/questions/16110252/need-to-compare-very-large-files-around-1-5gb-in-python/16110391#16110391)

[csvファイルからチャンクごとにストアを作る](https://stackoverflow.com/questions/20428355/appending-column-to-frame-of-hdf-file-in-pandas/20428786#20428786)

[重複のないインデックスを作りながらストアに追記する](https://stackoverflow.com/questions/16997048/how-does-one-append-large-amounts-of-data-to-a-pandas-hdfstore-and-get-a-natural/16999397#16999397)

[大規模なデータの処理の流れ](https://stackoverflow.com/q/14262433)

[一連のファイルを読み込み、追記しながらストアに全体で重複のないインデックスを付ける](https://stackoverflow.com/questions/16997048/how-does-one-append-large-amounts-of-data-to-a-pandas-hdfstore-and-get-a-natural)

[グループの密度が低いHDFStoreでのgroupby](https://stackoverflow.com/questions/15798209/pandas-group-by-query-on-large-data-in-hdfstore)

[グループの密度が高いHDFStoreでのgroupby](https://stackoverflow.com/questions/25459982/trouble-with-grouby-on-millions-of-keys-on-a-chunked-file-in-python-pandas/25471765#25471765)

[HDFStoreでの階層的なクエリ](https://stackoverflow.com/questions/22777284/improve-query-performance-from-a-large-hdfstore-table-with-pandas/22820780#22820780)

[HDFStoreを使った計数](https://stackoverflow.com/questions/20497897/converting-dict-of-dicts-into-pandas-dataframe-memory-issues)

[HDFStoreの例外の問題を解決する](https://stackoverflow.com/questions/15488809/how-to-trouble-shoot-hdfstore-exception-cannot-find-the-correct-atom-type)

[文字列でmin_itemsizeを設定する](https://stackoverflow.com/questions/15988871/hdfstore-appendstring-dataframe-fails-when-string-column-contents-are-longer)

[ptrepackを使って、ストアに完全にソートされたインデックスを作る](https://stackoverflow.com/questions/17893370/ptrepack-sortby-needs-full-index)

グループノードに属性を保存する

@@74@@

PyTablesに`driver`引数を渡すと、HDFStoreをメモリ内に作ったり読み込んだりできます。変更がディスクに書き込まれるのは、HDFStoreを閉じたときだけです。

@@75@@

### バイナリファイル {#binary-files}

Cの構造体の配列からなるバイナリファイルを読み込む必要がある場合のために、pandasはNumPyのレコード配列をそのまま受け付けます。たとえば、64ビットマシンで`gcc main.c -std=gnu99`によりコンパイルした、`main.c`というファイルの次のCプログラムがあるとします。

@@76@@

次のPythonコードは、バイナリファイル`'binary.dat'`をpandasの`DataFrame`に読み込みます。構造体の各要素が、フレームの列に対応します。

@@77@@

:::note

構造体の要素のオフセットは、ファイルを作ったマシンのアーキテクチャによって異なることがあります。このような生のバイナリファイルの形式は、プラットフォームをまたいで使えないので、一般的なデータの保存に使うことはおすすめしません。pandasのIO機能で使えるHDF5かparquetをおすすめします。

:::

## 計算 {#computation}

[時系列の数値積分（標本に基づく）](https://nbviewer.ipython.org/gist/metakermit/5720498)

### 相関 {#correlation}

[[DataFrame.corr()]]で計算した相関行列の、下（または上）三角の形を得ると便利なことがよくあります。次のように、`where`にブール値のマスクを渡して行えます。

@@78@@

それぞれの組を1回だけ、相関の強さの順に並べるには、マスクした行列をスタックしてSeriesにし、絶対値でソートします。（[#24728](https://github.com/pandas-dev/pandas/issues/24728)）

@@79@@

`DataFrame.corr`の`method`引数は、名前の付いた相関の種類のほかに、呼び出し可能オブジェクトも受け付けます。ここでは、`DataFrame`オブジェクトの[距離相関](https://en.wikipedia.org/wiki/Distance_correlation)の行列を計算します。

@@80@@

## 時間差 {#timedeltas}

[時間差](doc:user_guide/timedeltas.html#timedeltas-timedeltas)のドキュメント。

[時間差の使用](https://github.com/pandas-dev/pandas/pull/2899)

@@81@@

[時間差と日付の足し算と引き算](https://stackoverflow.com/questions/16385785/add-days-to-dates-in-dataframe)

@@82@@

[別の例](https://stackoverflow.com/questions/15683588/iterating-through-a-pandas-dataframe)

日時と同じように、np.nanを使って値をNaTに設定できます。

@@83@@

## 例のデータの作成 {#creating-example-data}

Rの`expand.grid()`関数のように、指定した値のすべての組み合わせからデータフレームを作るには、キーが列名で、値がデータの値のリストである辞書を作ります。

@@84@@

## 一定の値のSeries {#constant-series}

系列の値が一定かどうかを調べるには、`series.nunique() <= 1`かどうかを確認できます。しかし、最初に重複しない値をすべて数えることをしない、より性能の良い方法があります。

@@85@@

この方法は、系列に欠損値がないことを前提としています。NAの値を取り除く場合は、先に取り除いておけば済みます。

@@86@@

欠損値を、ほかのどの値とも異なるものとみなす場合は、次のようにできます。

@@87@@

（この例では、`np.nan`、`pd.NA`、`None`は区別されないことに注意してください）
