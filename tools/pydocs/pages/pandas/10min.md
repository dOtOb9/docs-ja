# pandas 10分間入門

主に初めての方に向けた、pandasの短い入門です。より複雑な例は[クックブック](doc:user_guide/cookbook.html#cookbook)にあります。

慣例として、次のようにインポートします。

@@1@@

## pandasの基本的なデータ構造 {#basic-data-structures-in-pandas}

pandasには、データを扱うためのクラスが2種類あります。

1. [[Series]]：整数、文字列、Pythonオブジェクトなど、任意の型のデータを保持する、ラベル付きの1次元配列
2. [[DataFrame]]：2次元配列や、行と列を持つ表のようにデータを保持する、2次元のデータ構造

## オブジェクトの作成 {#object-creation}

[データ構造入門](doc:user_guide/dsintro.html#dsintro)も参照してください。

値のリストを渡して[[Series]]を作成します。インデックスには、pandasがデフォルトの[[RangeIndex]]を作ります。

@@2@@

[[date_range()]]で作った日時のインデックスとラベル付きの列を指定し、NumPy配列を渡して[[DataFrame]]を作成します。

@@3@@

キーを列のラベル、値を列の値とする、オブジェクトの辞書を渡して[[DataFrame]]を作成します。

@@4@@

できあがった[[DataFrame]]の列は、それぞれ異なる[dtype](doc:user_guide/basics.html#basics-dtypes)を持ちます。

@@5@@

IPythonを使っている場合は、列名（と公開属性）のタブ補完が自動的に有効になります。補完される属性の一部を示します。

@@6@@

このように、列`A`、`B`、`C`、`D`がタブ補完の対象になっています。`E`と`F`も対象ですが、残りの属性は簡潔にするため省略しています。

## データの表示 {#viewing-data}

[基本機能の節](doc:user_guide/basics.html#basics)も参照してください。

フレームの先頭と末尾の行を見るには、それぞれ[[DataFrame.head()]]と[[DataFrame.tail()]]を使います。

@@7@@

[[DataFrame.index]]や[[DataFrame.columns]]を表示します。

@@8@@

[[DataFrame.to_numpy()]]は、インデックスや列のラベルを除いた、元データのNumPy表現を返します。

@@9@@

:::note

**NumPy配列は配列全体で1つのdtypeを持ちますが、pandasのDataFrameは列ごとに1つのdtypeを持ちます**。[[DataFrame.to_numpy()]]を呼び出すと、pandasは、DataFrameに含まれる*すべての*dtypeを保持できるNumPyのdtypeを探します。共通のデータ型が`object`の場合、[[DataFrame.to_numpy()]]ではデータのコピーが必要になります。

@@10@@

:::

[[DataFrame.describe()|describe()]]は、データの統計量の簡単な要約を示します。

@@11@@

データを転置します。

@@12@@

[[DataFrame.sort_index()]]は、軸に沿って並べ替えます。

@@13@@

[[DataFrame.sort_values()]]は、値で並べ替えます。

@@14@@

## 選択 {#selection}

:::note

選択と代入に使うPythonやNumPyの標準的な式は直感的で、対話的な作業には便利です。ただし本番用のコードには、最適化されたpandasのデータアクセスメソッドである[[DataFrame.at]]、[[DataFrame.iat]]、[[DataFrame.loc]]、[[DataFrame.iloc]]をおすすめします。

:::

[データのインデックス指定と選択](doc:user_guide/indexing.html#indexing)と、[MultiIndexと高度なインデックス指定](doc:user_guide/advanced.html#advanced)も参照してください。

### 要素の取得（`[]`） {#getitem}

[[DataFrame]]に1つのラベルを渡すと、列が選択され、[[Series]]が得られます。

@@15@@

ラベルが英字、数字、アンダースコアだけでできている場合は、代わりに列名の属性も使えます。

@@16@@

列のラベルのリストを渡すと、複数の列が選択されます。一部の列を取り出したり、列を並べ替えたりするのに便利です。

@@17@@

[[DataFrame]]にスライス`:`を渡すと、該当する行が選択されます。

@@18@@

### ラベルによる選択 {#selection-by-label}

[[DataFrame.loc]]や[[DataFrame.at]]を使う[ラベルによる選択](doc:user_guide/indexing.html#indexing-label)も参照してください。

ラベルに一致する行を選択します。

@@19@@

すべての行（`:`）と、指定したラベルの列を選択します。

@@20@@

ラベルのスライスでは、両端が*含まれます*。

@@21@@

行と列のラベルを1つずつ選択すると、スカラーが返ります。

@@22@@

スカラーに高速にアクセスする方法です（前の方法と同じ結果になります）。

@@23@@

### 位置による選択 {#selection-by-position}

[[DataFrame.iloc]]や[[DataFrame.iat]]を使う[位置による選択](doc:user_guide/indexing.html#indexing-integer)も参照してください。

渡した整数の位置で選択します。

@@24@@

整数のスライスは、NumPyやPythonと同じように働きます。

@@25@@

整数の位置のリストで選択します。

@@26@@

行を明示的にスライスします。

@@27@@

列を明示的にスライスします。

@@28@@

値を明示的に取得します。

@@29@@

スカラーに高速にアクセスする方法です（前の方法と同じ結果になります）。

@@30@@

### ブールインデックス {#boolean-indexing}

`df.A`が`0`より大きい行を選択します。

@@31@@

[[DataFrame]]から、ブール条件を満たす値を選択します。

@@32@@

[[Series.isin()|isin()]]メソッドで絞り込みます。

@@33@@

### 値の設定 {#setting}

新しい列を設定すると、データはインデックスに合わせて自動的に整列されます。

@@34@@

ラベルを指定して値を設定します。

@@35@@

位置を指定して値を設定します。

@@36@@

NumPy配列を代入して設定します。

@@37@@

ここまでの設定の結果です。

@@38@@

`where`操作で値を設定します。

@@39@@

## 欠損データ {#missing-data}

NumPyのデータ型では、`np.nan`が欠損データを表します。デフォルトでは計算に含まれません。[欠損データの節](doc:user_guide/missing_data.html#missing-data)も参照してください。

再インデックスを使うと、指定した軸のインデックスを変更、追加、削除できます。データのコピーが返されます。

@@40@@

[[DataFrame.dropna()]]は、欠損データのある行を取り除きます。

@@41@@

[[DataFrame.fillna()]]は、欠損データを埋めます。

@@42@@

[[isna()]]は、値が`nan`の箇所を示すブールマスクを返します。

@@43@@

## 演算 {#operations}

[二項演算の基本の節](doc:user_guide/basics.html#basics-binop)も参照してください。

### 統計量 {#stats}

演算は一般に、欠損データを*除外*します。

各列の平均値を計算します。

@@44@@

各行の平均値を計算します。

@@45@@

インデックスや列が異なる別の[[Series]]や[[DataFrame]]と演算すると、結果はインデックスや列のラベルの和集合に合わせて整列されます。さらにpandasは、指定した次元に沿って自動的にブロードキャストし、対応する相手のないラベルを`np.nan`で埋めます。

@@46@@

### ユーザー定義関数 {#user-defined-functions}

[[DataFrame.agg()]]と[[DataFrame.transform()]]は、ユーザー定義関数を適用します。前者は結果を集約し、後者は結果をブロードキャストします。

@@47@@

### 値の出現回数 {#value-counts}

[ヒストグラムと離散化](doc:user_guide/basics.html#basics-discretization)も参照してください。

@@48@@

### 文字列メソッド {#string-methods}

[[Series]]の`str`属性には文字列処理のメソッドがそろっていて、次のコードのように、配列の各要素を簡単に操作できます。[ベクトル化された文字列メソッド](doc:user_guide/text.html#text-string-methods)も参照してください。

@@49@@

## 結合 {#merge}

### 連結 {#concat}

pandasには、[[Series]]や[[DataFrame]]オブジェクトを簡単に組み合わせるための機能がいろいろあります。インデックスにはさまざまな集合演算を、join／merge型の操作には関係代数の機能を使えます。

[結合の節](doc:user_guide/merging.html#merging)も参照してください。

[[concat()]]で、pandasのオブジェクトを行方向に連結します。

@@50@@

:::note

[[DataFrame]]への列の追加は比較的高速です。しかし、行の追加にはコピーが必要で、コストが高くなることがあります。レコードを1件ずつ追加しながら[[DataFrame]]を作るのではなく、あらかじめ作っておいたレコードのリストを[[DataFrame]]のコンストラクタに渡すことをおすすめします。

:::

### ジョイン {#join}

[[merge()]]を使うと、特定の列をもとにSQL形式のジョインができます。[データベース形式のジョインの節](doc:user_guide/merging.html#merging-join)も参照してください。

@@51@@

一意なキーに対する[[merge()]]です。

@@52@@

## グループ化 {#grouping}

「group by」とは、次の手順のうち1つ以上を含む処理のことです。

- 何らかの基準でデータをグループに**分割**する
- 各グループに独立に関数を**適用**する
- 結果を1つのデータ構造に**結合**する

[グループ化の節](doc:user_guide/groupby.html#groupby)も参照してください。

@@53@@

列のラベルでグループ化し、列のラベルを選択してから、できたグループに[[DataFrameGroupBy.sum()]]関数を適用します。

@@54@@

グループ化した列の一意な値が、結果のインデックスになります。

複数の列のラベルでグループ化すると、[[MultiIndex]]が作られます。

@@55@@

## 形状の変更 {#reshaping}

[階層的インデックス](doc:user_guide/advanced.html#advanced-hierarchical)と[形状の変更](doc:user_guide/reshaping.html#reshaping-stacking)の節も参照してください。

### スタック {#stack}

@@56@@

[[DataFrame.stack()|stack()]]メソッドは、DataFrameの列のレベルを1つ「圧縮」します。

@@57@@

「スタックされた」DataFrameやSeries（`index`が[[MultiIndex]]のもの）に対する[[DataFrame.stack()|stack()]]の逆の操作は[[DataFrame.unstack()|unstack()]]です。デフォルトでは**最後のレベル**をアンスタックします。

@@58@@

### ピボットテーブル {#pivot-tables}

[ピボットテーブルの節](doc:user_guide/reshaping.html#reshaping-pivot)も参照してください。

@@59@@

[[pivot_table()]]は、`values`、`index`、`columns`を指定して[[DataFrame]]をピボットします。

@@60@@

## 時系列 {#time-series}

pandasには、頻度変換にともなうリサンプリング（たとえば1秒ごとのデータから5分ごとのデータへの変換）のための、簡単で強力かつ効率的な機能があります。これは金融分野で非常によく使われますが、用途はそれに限りません。[時系列の節](doc:user_guide/timeseries.html#timeseries)も参照してください。

@@61@@

[[Series.tz_localize()]]は、時系列にタイムゾーンを設定します。

@@62@@

[[Series.tz_convert()]]は、タイムゾーンを持つ時系列を別のタイムゾーンに変換します。

@@63@@

時系列に、長さが一定でない期間（[[offsets.BusinessDay|BusinessDay]]）を加えます。

@@64@@

## カテゴリカルデータ {#categoricals}

pandasでは、[[DataFrame]]にカテゴリカルデータを含められます。詳しい説明は[カテゴリカルデータ入門](doc:user_guide/categorical.html#categorical)と[APIドキュメント](doc:reference/arrays.html#api-arrays-categorical)にあります。

@@65@@

元の成績をカテゴリカルデータ型に変換します。

@@66@@

カテゴリをわかりやすい名前に変更します。

@@67@@

カテゴリを並べ替え、同時に足りないカテゴリを追加します（[[Series.cat]]配下のメソッドは、デフォルトで新しい[[Series]]を返します）。

@@68@@

並べ替えは、辞書順ではなくカテゴリの順序で行われます。

@@69@@

カテゴリカルな列で`observed=False`を指定してグループ化すると、空のカテゴリも表示されます。

@@70@@

## プロット {#plotting}

[プロット](doc:user_guide/visualization.html#visualization)のドキュメントも参照してください。

matplotlibのAPIは、標準的な慣例に従って参照します。

@@71@@

`plt.close`メソッドは、図のウィンドウを[閉じる](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.close.html)ために使います。

@@72@@

:::note

Jupyterを使っている場合は、[[Series.plot|plot()]]を呼び出すとプロットが表示されます。それ以外の場合は、[matplotlib.pyplot.show](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.show.html)で表示するか、[matplotlib.pyplot.savefig](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)でファイルに書き出してください。

:::

[[DataFrame.plot|plot()]]は、すべての列をプロットします。

@@73@@

## データの読み込みと書き出し {#importing-and-exporting-data}

[入出力ツール](doc:user_guide/io.html#io)の節も参照してください。

### CSV {#csv}

[CSVファイルへの書き出し](doc:user_guide/io.html#io-store-in-csv)には、[[DataFrame.to_csv()]]を使います。

@@74@@

[CSVファイルからの読み込み](doc:user_guide/io.html#io-read-csv-table)には、[[read_csv()]]を使います。

@@75@@

### Parquet {#parquet}

Parquetファイルに書き出します。

@@76@@

[[read_parquet()]]で、Parquetファイルから読み込みます。

@@77@@

### Excel {#excel}

[Excel](doc:user_guide/io.html#io-excel)の読み書きです。

[[DataFrame.to_excel()]]で、Excelファイルに書き出します。

@@78@@

[[read_excel()]]で、Excelファイルから読み込みます。

@@79@@

## 注意点 {#gotchas}

[[Series]]や[[DataFrame]]に対してブール演算をしようとすると、次のような例外が発生することがあります。

@@80@@

説明と対処法は、[比較](doc:user_guide/basics.html#basics-compare)と[注意点](doc:user_guide/gotchas.html#gotchas)を参照してください。
