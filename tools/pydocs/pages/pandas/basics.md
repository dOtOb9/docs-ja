# 基本的で重要な機能

ここでは、pandasのデータ構造に共通する重要な機能の多くを説明します。まず、[10分で学ぶpandas](doc:user_guide/10min.html#10min)の節と同じように、例のオブジェクトをいくつか作りましょう。

@@1@@

## 先頭と末尾 {#head-and-tail}

SeriesやDataFrameの一部を少しだけ見るには、[[DataFrame.head()|head()]]メソッドと[[DataFrame.tail()|tail()]]メソッドを使います。表示する要素のデフォルトの数は5ですが、好きな数を渡せます。

@@2@@

## 属性と元のデータ {#attributes-and-underlying-data}

pandasのオブジェクトには、メタデータにアクセスするための属性がいくつもあります。

- **shape**：オブジェクトの軸の次元。ndarrayと同じ
- 軸のラベル
  - **Series**：*index*（唯一の軸）
  - **DataFrame**：*index*（行）と*columns*

**これらの属性には安全に代入できます**！

@@3@@

pandasのオブジェクト（[[Index]]、[[Series]]、[[DataFrame]]）は、配列の入れ物と考えられます。実際のデータを保持し、実際の計算を行うのは配列です。多くの型では、元の配列は[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)です。ただし、pandasやサードパーティーのライブラリは、独自の配列に対応するためにNumPyの型システムを*拡張*することがあります（[dtype](#dtypes)を参照）。

[[Index]]や[[Series]]の中の実際のデータを取得するには、`.array`プロパティを使います。

@@4@@

[[Series.array|array]]は、必ず[[api.extensions.ExtensionArray|ExtensionArray]]になります。[[api.extensions.ExtensionArray|ExtensionArray]]が正確には何であり、なぜpandasがそれを使うのかは、この紹介の範囲を少し超えます。詳しくは[dtype](#dtypes)を参照してください。

NumPy配列が必要だとわかっている場合は、[[Series.to_numpy()|to_numpy()]]か[`numpy.asarray()`](https://numpy.org/doc/stable/reference/generated/numpy.asarray.html)を使います。

@@5@@

SeriesやIndexが[[api.extensions.ExtensionArray|ExtensionArray]]に基づいている場合、[[Series.to_numpy()|to_numpy()]]は、データのコピーや値の変換を伴うことがあります。詳しくは[dtype](#dtypes)を参照してください。

[[Series.to_numpy()|to_numpy()]]では、結果の[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)の`dtype`をある程度制御できます。たとえば、タイムゾーン付きの日時を考えます。NumPyには、タイムゾーンを意識した日時を表すdtypeがないため、役に立つ可能性のある表現が2つあります。

1. [[Timestamp]]オブジェクトを持つobject dtypeの[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)。それぞれが正しい`tz`を持つ
2. `datetime64[ns]` dtypeの[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)。値はUTCに変換され、タイムゾーンは捨てられる

`dtype=object`を使うと、タイムゾーンを保てます。

@@6@@

`dtype='datetime64[ns]'`を使うと、タイムゾーンを捨てられます。

@@7@@

[[DataFrame]]の中の「生のデータ」を取得するのは、もう少し複雑になることがあります。`DataFrame`のすべての列のデータ型が同じ場合、[[DataFrame.to_numpy()]]は元のデータを返します。

@@8@@

DataFrameのデータの型がすべて同じ場合、ndarrayを実際にその場で変更でき、変更はデータ構造に反映されます。型が混在するデータ（たとえば、DataFrameの列の一部でdtypeが異なる場合）では、そうなりません。軸のラベルと違い、values属性そのものには代入できません。

:::note

型が混在するデータを扱う場合、結果のndarrayのdtypeは、関係するすべてのデータを収められるように選ばれます。たとえば、文字列が含まれていれば、結果はobject dtypeになります。浮動小数点数と整数しかなければ、結果の配列は浮動小数点数のdtypeになります。

:::

以前のpandasは、SeriesやDataFrameからデータを取り出すために、[[Series.values]]や[[DataFrame.values]]をすすめていました。古いコードやオンラインの情報では、今でもこれらを見かけます。今後は、`.values`を避けて、`.array`か`.to_numpy()`を使うことをおすすめします。`.values`には次の欠点があります。

1. Seriesに[拡張型](doc:development/extending.html#extending-extension-types)が含まれる場合、[[Series.values]]がNumPy配列を返すのか拡張配列を返すのかがはっきりしません。[[Series.array]]は必ず[[api.extensions.ExtensionArray|ExtensionArray]]を返し、データをコピーすることはありません。[[Series.to_numpy()]]は必ずNumPy配列を返しますが、値のコピーや変換のコストがかかる可能性があります。
2. DataFrameにさまざまなデータ型が混在している場合、[[DataFrame.values]]は、データのコピーと、共通のdtypeへの値の変換を伴うことがあります。これは比較的コストの高い操作です。[[DataFrame.to_numpy()]]はメソッドなので、返されるNumPy配列がDataFrameの同じデータのビューではないかもしれないことが、よりはっきりします。

## 高速化された操作 {#accelerated-operations}

pandasは、`numexpr`ライブラリと`bottleneck`ライブラリを使って、特定の種類の二項の数値演算とブール演算を高速化できます。

これらのライブラリは、大きなデータセットを扱うときに特に役立ち、大きく高速化されます。`numexpr`は、賢い分割、キャッシュ、複数のコアを使います。`bottleneck`は、`nan`を含む配列を扱うときに特に高速な、専用のcythonルーチンの集まりです。

両方のライブラリをインストールすることを強くおすすめします。インストールについて詳しくは、[推奨される依存ライブラリ](doc:getting_started/install.html#install-recommended-dependencies)の節を参照してください。

どちらもデフォルトで有効になっています。次のオプションを設定して制御できます。

@@9@@

## 柔軟な二項演算 {#flexible-binary-operations}

pandasのデータ構造の間の二項演算には、重要な点が2つあります。

- 次元の高いオブジェクト（DataFrameなど）と次元の低いオブジェクト（Seriesなど）の間のブロードキャストの動作
- 計算の中の欠損データ

これらを別々に扱う方法を示しますが、同時に扱うこともできます。

### 対応付けとブロードキャストの動作 {#matching-broadcasting-behavior}

DataFrameには、二項演算を行うためのメソッド[[DataFrame.add()|add()]]、[[DataFrame.sub()|sub()]]、[[DataFrame.mul()|mul()]]、[[DataFrame.div()|div()]]と、関連する関数[[DataFrame.radd()|radd()]]、[[DataFrame.rsub()|rsub()]]などがあります。ブロードキャストの動作で主に重要なのは、Seriesの入力です。これらの関数を使うと、**axis**キーワードで、*index*と*columns*のどちらで対応付けるかを指定できます。

@@10@@

さらに、MultiIndexを持つDataFrameの1つのレベルを、Seriesと整列することもできます。

@@11@@

普通のPythonのリストと演算すると、pandasはリストを（行ではなく）DataFrameの**列**に合わせて整列します。行方向にブロードキャストするには、`df.add([1, 2, 3], axis=0)`のように、明示的なメソッドに`axis=0`を渡します。

SeriesとIndexは、組み込み関数の[`divmod()`](https://docs.python.org/ja/3/library/functions.html#divmod)にも対応しています。この関数は、切り捨て除算と剰余演算を同時に行い、左辺と同じ型の2要素のタプルを返します。例を示します。

@@12@@

要素ごとの[`divmod()`](https://docs.python.org/ja/3/library/functions.html#divmod)もできます。

@@13@@

### 欠損データと値を埋めて行う演算 {#missing-data-operations-with-fill-values}

SeriesとDataFrameの算術関数には、*fill_value*を渡せます。これは、ある位置の値のうち、欠けているものが多くても1つのときに、代わりに使う値です。たとえば、2つのDataFrameオブジェクトを足すとき、両方のDataFrameでその値が欠けている場合を除いて、NaNを0として扱いたいことがあります。両方で欠けている場合、結果はNaNになります（必要なら、後で`fillna`を使ってNaNをほかの値に置き換えられます）。

@@14@@

### 柔軟な比較 {#flexible-comparisons}

SeriesとDataFrameには、二項の比較メソッド`eq`、`ne`、`lt`、`gt`、`le`、`ge`があります。動作は、上で説明した二項の算術演算と似ています。

@@15@@

これらの操作は、左辺の入力と同じ型で、dtypeが`bool`のpandasオブジェクトを作ります。これらの`boolean`のオブジェクトは、インデックス指定の操作で使えます。[ブールインデックス](doc:user_guide/indexing.html#indexing-boolean)の節を参照してください。

### ブール値の集約 {#boolean-reductions}

[[DataFrame.empty|empty]]、[[DataFrame.any()|any()]]、[[DataFrame.all()|all()]]を使って集約できます。

@@16@@

最終的な1つのブール値まで集約できます。

@@17@@

[[DataFrame.empty|empty]]プロパティを使うと、pandasのオブジェクトが空かどうかを調べられます。

@@18@@

:::warning

pandasのオブジェクトの真偽を判定しようとすると、エラーが送出されます。空かどうかの判定なのか、値の判定なのかが曖昧だからです。

@@19@@

@@20@@

詳しい説明は[注意点](doc:user_guide/gotchas.html#gotchas-truth)を参照してください。

:::

### オブジェクトが等価かどうかの比較 {#comparing-if-objects-are-equivalent}

同じ結果を計算する方法が、複数あることはよくあります。簡単な例として、`df + df`と`df * 2`を考えます。この2つの計算が同じ結果になるかどうかを調べるために、上で示した道具から、`(df + df == df * 2).all()`を使うことを思いつくかもしれません。しかし実際には、この式はFalseになります。

@@21@@

ブール値のDataFrame`df + df == df * 2`には、Falseの値が含まれていることに注意してください！これは、NaNどうしは比較しても等しくならないからです。

@@22@@

そのため、NDFrame（SeriesやDataFrameなど）には、等しいかどうかを調べるための[[DataFrame.equals()|equals()]]メソッドがあります。対応する位置のNaNは等しいものとして扱われます。

@@23@@

等しいと判定されるには、SeriesやDataFrameのインデックスの順序が同じでなければならないことに注意してください。

@@24@@

### 配列のようなオブジェクトの比較 {#comparing-array-like-objects}

pandasのデータ構造をスカラー値と比較すると、要素ごとの比較を簡単に行えます。

@@25@@

pandasは、長さが同じで種類の異なる配列のようなオブジェクトの、要素ごとの比較もできます。

@@26@@

長さの異なる`Index`や`Series`を比較しようとすると、ValueErrorが送出されます。

@@27@@

### 重なり合うデータセットの結合 {#combining-overlapping-data-sets}

ときどき生じる問題に、一方の値をもう一方より優先して、似た2つのデータセットを結合するというものがあります。たとえば、ある経済指標を表す2つのデータ系列があり、一方のほうが「高品質」とみなされている場合です。しかし、品質の低い系列のほうが、より昔までさかのぼっていたり、データがより完全にそろっていたりすることがあります。このような場合に、一方のDataFrameの欠損値を、もう一方のDataFrameの同じラベルの値で条件付きで埋めて、2つのDataFrameを結合したいと考えます。この操作を実装した関数が[[DataFrame.combine_first()|combine_first()]]です。例を示します。

@@28@@

### DataFrameの一般的な結合 {#general-dataframe-combine}

上の[[DataFrame.combine_first()|combine_first()]]メソッドは、より一般的な[[DataFrame.combine()]]を呼び出します。このメソッドは、別のDataFrameと結合用の関数を受け取り、入力のDataFrameを整列してから、Seriesの組（つまり、名前が同じ列の組）を結合用の関数に渡します。

たとえば、上の[[DataFrame.combine_first()|combine_first()]]を再現するには、次のようにします。

@@29@@

## 記述統計 {#descriptive-statistics}

[Series](doc:reference/series.html#api-series-stats)や[DataFrame](doc:reference/frame.html#api-dataframe-stats)には、記述統計などの関連する計算を行うメソッドがたくさんあります。その多くは、[[DataFrame.sum()|sum()]]、[[DataFrame.mean()|mean()]]、[[DataFrame.quantile()|quantile()]]のような集約です（つまり、次元の低い結果になります）。しかし、[[DataFrame.cumsum()|cumsum()]]や[[DataFrame.cumprod()|cumprod()]]のように、同じ大きさのオブジェクトになるものもあります。一般に、これらのメソッドは、`ndarray.{sum, std, ...}`と同じように**axis**引数を取りますが、軸は名前でも整数でも指定できます。

- **Series**：axis引数は不要
- **DataFrame**：「index」（axis=0、デフォルト）、「columns」（axis=1）

例を示します。

@@30@@

このようなメソッドにはすべて、欠損データを除外するかどうかを示す`skipna`オプションがあります（デフォルトは`True`）。

@@31@@

ブロードキャストと算術演算の動作を組み合わせると、標準化（データの平均を0、標準偏差を1にすること）のようなさまざまな統計処理を、とても簡潔に書けます。

@@32@@

[[DataFrame.cumsum()|cumsum()]]や[[DataFrame.cumprod()|cumprod()]]のようなメソッドは、`NaN`の値の位置を保つことに注意してください。これは、[[DataFrame.expanding()|expanding()]]や[[DataFrame.rolling()|rolling()]]とは少し異なります。これらの`NaN`の動作は、さらに`min_periods`引数によっても決まるからです。

@@33@@

次の表は、よく使う関数の早見表です。どれも省略可能な`level`引数を取り、オブジェクトが[階層的インデックス](doc:user_guide/advanced.html#advanced-hierarchical)を持つ場合にだけ適用されます。

| 関数 | 説明 |
| --- | --- |
| `count` | NAでない観測の数 |
| `sum` | 値の合計 |
| `mean` | 値の平均 |
| `median` | 値の中央値 |
| `min` | 最小値 |
| `max` | 最大値 |
| `mode` | 最頻値 |
| `abs` | 絶対値 |
| `prod` | 値の積 |
| `std` | ベッセル補正した標本標準偏差 |
| `var` | 不偏分散 |
| `sem` | 平均の標準誤差 |
| `skew` | 標本歪度（3次のモーメント） |
| `kurt` | 標本尖度（4次のモーメント） |
| `quantile` | 標本分位数（%の位置の値） |
| `cumsum` | 累積和 |
| `cumprod` | 累積積 |
| `cummax` | 累積最大値 |
| `cummin` | 累積最小値 |

`mean`、`std`、`sum`などの一部のNumPyメソッドは、Seriesを入力すると、たまたまデフォルトでNAを除外することに注意してください。

@@34@@

[[Series.nunique()]]は、Seriesの中の、NAでない重複しない値の数を返します。

@@35@@

### データの要約：describe {#summarizing-data-describe}

[[DataFrame.describe()|describe()]]という便利な関数があります。SeriesやDataFrameの列について、さまざまな要約統計量を（もちろんNAを除外して）計算します。

@@36@@

出力に含める百分位数を選べます。

@@37@@

デフォルトでは、中央値が必ず含まれます。

数値でないSeriesの場合、[[Series.describe()|describe()]]は、重複しない値の数と最も多く現れる値の簡単な要約を返します。

@@38@@

型が混在するDataFrameでは、[[DataFrame.describe()|describe()]]は要約の対象を数値の列だけに絞ることに注意してください。数値の列がなければ、カテゴリカルな列だけを対象にします。

@@39@@

この動作は、`include`/`exclude`引数に型のリストを渡して制御できます。特別な値`all`も使えます。

@@40@@

この機能は[select_dtypes](#selecting-columns-based-on-dtype)を利用しています。使える入力について詳しくは、そちらを参照してください。

### 最小値と最大値のインデックス {#index-of-min-max-values}

SeriesとDataFrameの[[DataFrame.idxmin()|idxmin()]]関数と[[DataFrame.idxmax()|idxmax()]]関数は、最小値と最大値に対応するインデックスのラベルを求めます。

@@41@@

最小値や最大値に一致する行（または列）が複数ある場合、[[DataFrame.idxmin()|idxmin()]]と[[DataFrame.idxmax()|idxmax()]]は最初に一致したインデックスを返します。

@@42@@

:::note

`idxmin`と`idxmax`は、NumPyでは`argmin`と`argmax`と呼ばれています。

:::

### 値の個数（ヒストグラム）と最頻値 {#value-counts-histogramming-mode}

Seriesの[[Series.value_counts()|value_counts()]]メソッドは、1次元配列の値のヒストグラムを計算します。通常の配列に対する関数としても使えます。

@@43@@

[[DataFrame.value_counts()|value_counts()]]メソッドを使うと、複数の列にわたる組み合わせを数えられます。デフォルトではすべての列が使われますが、`subset`引数で一部を選べます。

@@44@@

同じように、SeriesやDataFrameの値の中で最も多く現れる値、つまり最頻値を取得できます。

@@45@@

### 離散化と分位数による分割 {#discretization-and-quantiling}

連続値は、[[cut()]]関数（値に基づく区間）と[[qcut()]]関数（標本分位数に基づく区間）を使って離散化できます。

@@46@@

[[qcut()]]は標本分位数を計算します。たとえば、正規分布に従うデータを、次のように同じ大きさの四分位に分けられます。

@@47@@

区間を定義するために、無限大の値を渡すこともできます。

@@48@@

### 浮動小数点数の精度 {#floating-point-precision}

pandasは、デフォルトで実数のデータを64ビットの浮動小数点数で保存します。浮動小数点数が表せるのは、有限個の値だけです。`0.03`のような10進数は、表現できる最も近い2進小数として保存され、すべての算術演算の結果は、表現できる最も近い値に丸められます。その結果、正確な算術では同じ結果になる計算でも、計算の仕方によって異なる結果になることがあります。違いは、普通は有効数字の16桁目あたりに現れます。

@@49@@

どちらの平均も、デフォルトでは`0.03`と表示されますが、同じ値ではありません。

@@50@@

これはpandasに固有のものではありません。現代のハードウェアとソフトウェアのほぼすべてで使われている、[IEEE 754](https://ja.wikipedia.org/wiki/IEEE_754)の浮動小数点演算に固有のものです。わかりやすい入門として、[Pythonのチュートリアル](https://docs.python.org/ja/3/tutorial/floatingpoint.html)を参照してください。

このため、*計算した*浮動小数点数の値が正確に等しいことを当てにしないでください。特に、計算した浮動小数点数をラベルとして使うと（たとえば、`mean`で作った列でグループ化すると）、1つの値として表示されるものが、複数のグループに分かれることがあります。

@@51@@

計算した浮動小数点数を比較したり、グループ化に使ったりする必要がある場合は、先に[[Series.round()|round()]]で丸めるか、[`numpy.isclose()`](https://numpy.org/doc/stable/reference/generated/numpy.isclose.html)で比較するか、[[cut()]]で値を区間に分けてください。

@@52@@

## 関数の適用 {#function-application}

独自の関数やほかのライブラリの関数をpandasのオブジェクトに適用するには、次の方法を知っておくとよいでしょう。どの方法が適切かは、関数が`DataFrame`や`Series`の全体、行や列ごと、要素ごとのどれに対して動作することを想定しているかによって決まります。

1. [表全体への関数の適用](#tablewise-function-application)：[[DataFrame.pipe()|pipe()]]
2. [行または列ごとの関数の適用](#row-or-column-wise-function-application)：[[DataFrame.apply()|apply()]]
3. [集約API](#aggregation-api)：[[DataFrame.agg()|agg()]]と[[DataFrame.transform()|transform()]]
4. [要素ごとの関数の適用](#applying-elementwise-functions)：[[DataFrame.map()|map()]]

### 表全体への関数の適用 {#tablewise-function-application}

`DataFrame`や`Series`は、関数に渡せます。ただし、関数をチェーンの中で呼び出す必要がある場合は、[[DataFrame.pipe()|pipe()]]メソッドを使うことを検討してください。

まず準備をします。

@@53@@

`extract_city_name`と`add_country_name`は、`DataFrame`を受け取って返す関数です。

次の2つを比べてみましょう。

@@54@@

これは次と同じです。

@@55@@

pandasは、メソッドチェーンと呼ばれる2つ目の書き方をおすすめします。`pipe`を使うと、独自の関数やほかのライブラリの関数を、pandasのメソッドと並べてメソッドチェーンの中で簡単に使えます。

上の例では、`extract_city_name`関数と`add_country_name`関数は、それぞれ最初の位置引数に`DataFrame`を受け取ることを想定していました。適用したい関数が、たとえば2番目の引数にデータを取る場合はどうすればよいでしょうか。この場合は、`(callable, data_keyword)`のタプルを`pipe`に渡します。`.pipe`は、タプルで指定された引数に`DataFrame`を渡します。

たとえば、statsmodelsを使って回帰を当てはめられます。このAPIは、最初に式を、2番目の引数`data`に`DataFrame`を取ることを想定しています。関数とキーワードの組`(sm.ols, 'data')`を`pipe`に渡します。

@@56@@

pipeメソッドは、UNIXのパイプと、より最近では、[R](https://www.r-project.org)に広く使われている`(%>%)`演算子（「パイプ」と読みます）を導入した[dplyr](https://github.com/tidyverse/dplyr)と[magrittr](https://github.com/tidyverse/magrittr)から着想を得ています。`pipe`の実装はとてもすっきりしていて、Pythonによくなじみます。[[DataFrame.pipe()|pipe()]]のソースコードを見てみることをおすすめします。

### 行または列ごとの関数の適用 {#row-or-column-wise-function-application}

[[DataFrame.apply()|apply()]]メソッドを使うと、任意の関数をDataFrameの軸に沿って適用できます。記述統計のメソッドと同じように、省略可能な`axis`引数を取ります。

@@57@@

:::warning

一般的なPythonの呼び出し可能オブジェクトの場合、[[DataFrame.apply()|apply()]]は、Pythonレベルのループの中で、列ごとに1回（`axis=1`なら行ごとに1回）呼び出します。これは柔軟性のための道具であり、速度のためのものではありません。同じことをするベクトル化された方法があれば、普通はそのほうがずっと高速です。上の例はどれも、`apply`を使わずにもっと直接的に書けます。

@@58@@

最初の4つは、列ごとのループを避けるので、横に長いフレームでは数倍速くなります。最後のものはNumPyのufuncです。`apply`はufuncを認識してフレーム全体に一度に適用するので、2つの速さは同じです。直接書くほうが、単にわかりやすくなります。

`apply`を使う前に、ベクトル化された方法を探してください。DataFrameやSeriesのメソッド、算術演算や比較演算（[柔軟な二項演算](#flexible-binary-operations)を参照）、`.str`の[ベクトル化された文字列メソッド](doc:user_guide/text.html#text-string-methods)や`.dt`の[日時のプロパティ](#dt-accessor)などのアクセサーのメソッドです。`apply`は、一度に1つの行や列を処理するサードパーティーのライブラリの関数など、ベクトル化された方法がない処理のためにとっておいてください。

:::

[[DataFrame.apply()|apply()]]メソッドには、メソッド名を文字列で渡すこともできます。

@@59@@

デフォルトの動作では、[[DataFrame.apply()|apply()]]に渡した関数の戻り値の型が、`DataFrame.apply`の最終的な出力の型に影響します。

- 適用した関数が`Series`を返す場合、最終的な出力は`DataFrame`になる。列は、適用した関数が返した`Series`のインデックスと一致する
- 適用した関数がそのほかの型を返す場合、最終的な出力は`Series`になる

このデフォルトの動作は、`result_type`を使って変えられます。`reduce`、`broadcast`、`expand`の3つのオプションがあり、リストのような戻り値を`DataFrame`に展開するかどうかと、その方法を決めます。

[[DataFrame.apply()|apply()]]は、少し工夫すると、データセットについての多くの疑問に答えるために使えます。たとえば、各列の最大値が現れた日付を取り出したいとします。

@@60@@

（この場合は、組み込みの`tsdf.idxmax()`で、もっと簡単に同じ結果が得られます。`apply`は説明のために示しました。）

[[DataFrame.apply()|apply()]]メソッドには、追加の引数やキーワード引数も渡せます。

@@61@@

もう1つの便利な機能は、Seriesのメソッドを渡して、各列や各行にSeriesの操作を行えることです。

@@62@@

（ここでも、慣用的な書き方は`tsdf.interpolate()`です。）

最後に、[[DataFrame.apply()|apply()]]には`raw`引数があります。デフォルトはFalseで、関数を適用する前に各行や各列をSeriesに変換します。Trueに設定すると、渡した関数は代わりにndarrayオブジェクトを受け取ります。インデックス指定の機能が必要なければ、性能が良くなります。

### 集約API {#aggregation-api}

集約APIを使うと、複数の集約操作を1つの簡潔な方法で表せます。このAPIは、pandasのオブジェクトの間で似ています。[groupbyのAPI](doc:user_guide/groupby.html#groupby-aggregate)、[ウィンドウのAPI](doc:user_guide/window.html#window-overview)、[リサンプリングのAPI](doc:user_guide/timeseries.html#timeseries-aggregate)を参照してください。集約の入り口は、[[DataFrame.aggregate()]]か、その別名の[[DataFrame.agg()]]です。

上と同じようなフレームから始めます。

@@63@@

1つの関数を使うと、[[DataFrame.apply()|apply()]]と同じになります。名前の付いたメソッドを文字列として渡すこともできます。集約した結果の`Series`が返ります。

@@64@@

`Series`に対する1つの集約は、スカラー値を返します。

@@65@@

#### 複数の関数による集約 {#aggregating-with-multiple-functions}

複数の集約の引数を、リストとして渡せます。渡した各関数の結果は、結果の`DataFrame`の行になります。行の名前は、集約関数の名前になります。

@@66@@

複数の関数を渡すと、複数の行になります。

@@67@@

`Series`に複数の関数を渡すと、関数名をインデックスとする`Series`が返ります。

@@68@@

`lambda`関数を渡すと、`<lambda>`という名前の行になります。

@@69@@

名前付きの関数を渡すと、その名前が行の名前になります。

@@70@@

#### 辞書による集約 {#aggregating-with-a-dict}

列名を、スカラーまたはスカラーのリストに対応付けた辞書を`DataFrame.agg`に渡すと、どの関数をどの列に適用するかを指定できます。結果は特定の順序にはならないことに注意してください。順序を保証するには、代わりに`OrderedDict`を使えます。

@@71@@

リストのようなものを渡すと、`DataFrame`が出力されます。すべての集約関数の結果が、行列のような形で得られます。出力は、重複を除いたすべての関数からなります。特定の列に指定されていない関数の結果は`NaN`になります。

@@72@@

#### 独自のdescribe {#custom-describe}

`.agg()`を使うと、組み込みの[describe関数](#summarizing-data-describe)に似た、独自のdescribe関数を簡単に作れます。

@@73@@

### 変換API {#transform-api}

[[DataFrame.transform()|transform()]]メソッドは、元と同じインデックスを持つ（同じ大きさの）オブジェクトを返します。このAPIでは、操作を1つずつではなく、*複数*同時に渡せます。APIは`.agg`のAPIととてもよく似ています。

上の節で使ったものと似たフレームを作ります。

@@74@@

フレーム全体を変換します。`.transform()`には、NumPyの関数、関数名の文字列、ユーザー定義関数を渡せます。

@@75@@

ここでは、[[DataFrame.transform()|transform()]]に1つの関数を渡しました。これは[ufunc](https://numpy.org/doc/stable/reference/ufuncs.html)の適用と同じです。

@@76@@

`Series`の`.transform()`に1つの関数を渡すと、1つの`Series`が返ります。

@@77@@

#### 複数の関数による変換 {#transform-with-multiple-functions}

複数の関数を渡すと、列がMultiIndexのDataFrameになります。最初のレベルは元のフレームの列名、2番目のレベルは変換した関数の名前になります。

@@78@@

Seriesに複数の関数を渡すと、DataFrameになります。結果の列名は、変換した関数になります。

@@79@@

#### 辞書による変換 {#transforming-with-a-dict}

関数の辞書を渡すと、列ごとに選んで変換できます。

@@80@@

リストの辞書を渡すと、選択した変換を適用した、MultiIndexを持つDataFrameになります。

@@81@@

### 要素ごとの関数の適用 {#applying-elementwise-functions}

すべての関数をベクトル化できる（NumPy配列を受け取り、別の配列や値を返せる）わけではないので、DataFrameの[[DataFrame.map()|map()]]メソッドと、同じようなSeriesの[[Series.map()|map()]]メソッドは、1つの値を受け取って1つの値を返す任意のPython関数を受け付けます。例を示します。

@@82@@

[[Series.map()]]には、もう1つの機能があります。別のSeriesで定義された値を、簡単に「結び付けたり」、「対応付けたり」できます。これは、[マージと結合の機能](doc:user_guide/merging.html#merging)と密接に関係しています。

@@83@@

## 再インデックスとラベルの変更 {#reindexing-and-altering-labels}

[[Series.reindex()|reindex()]]は、pandasの基本的なデータの整列メソッドです。ラベルの整列を利用するほかのほとんどすべての機能は、これを使って実装されています。*再インデックス*とは、特定の軸に沿って、指定したラベルの集まりに一致するようにデータを合わせることです。これにより、次のことが行われます。

- 既存のデータを、新しいラベルの集まりに合わせて並べ替える
- あるラベルのデータが存在しなかった位置に、欠損値（NA）の印を挿入する
- 指定した場合は、欠けているラベルのデータを何らかの方法で**埋める**（時系列データの扱いにとても関係が深い）

簡単な例を示します。

@@84@@

ここで、`f`ラベルはSeriesに含まれていなかったので、結果では`NaN`になっています。

DataFrameでは、インデックスと列を同時に再インデックスできます。

@@85@@

実際の軸のラベルを含む`Index`オブジェクトは、オブジェクトの間で**共有**できることに注意してください。そのため、SeriesとDataFrameがある場合、次のようにできます。

@@86@@

つまり、再インデックスしたSeriesのインデックスは、DataFrameのインデックスと同じPythonオブジェクトです。

[[DataFrame.reindex()]]は、1つの`labels`引数と、それを適用する`axis`を指定する「軸の形式」の呼び出し方にも対応しています。

@@87@@

:::info[関連項目]

[MultiIndexと高度なインデックス指定](doc:user_guide/advanced.html#advanced)は、もっと簡潔に再インデックスする方法です。

:::

:::note

性能が重要なコードを書くときには、再インデックスの達人になるために時間をかける十分な理由があります。**あらかじめ整列されたデータでは、多くの操作がより高速になります**。整列されていない2つのDataFrameを足すと、内部で再インデックスの段階が実行されます。探索的な分析では、（`reindex`は十分に最適化されているので）違いにほとんど気づかないでしょう。しかし、CPUの時間が重要な場合は、ところどころで明示的に`reindex`を呼び出すと効果があることがあります。

:::

### 別のオブジェクトに合わせる再インデックス {#reindexing-to-align-with-another-object}

あるオブジェクトの軸を、別のオブジェクトと同じラベルになるように再インデックスしたいことがあります。そのための構文は、長いものの単純です。しかし、よくある操作なので、もっと簡単にできるように[[DataFrame.reindex_like()|reindex_like()]]メソッドが用意されています。

@@88@@

### `align`でオブジェクトを互いに整列する {#aligning-objects-with-each-other-with-align}

[[Series.align()|align()]]メソッドは、2つのオブジェクトを同時に整列する最も高速な方法です。（[結合とマージ](doc:user_guide/merging.html#merging)に関連する）`join`引数を使えます。

- `join='outer'`：インデックスの和集合を取る（デフォルト）
- `join='left'`：呼び出し元のオブジェクトのインデックスを使う
- `join='right'`：渡したオブジェクトのインデックスを使う
- `join='inner'`：インデックスの共通部分を取る

再インデックスした両方のSeriesを含むタプルが返ります。

@@89@@

DataFrameの場合、結合の方法は、デフォルトでインデックスと列の両方に適用されます。

@@90@@

`axis`オプションを渡して、指定した軸だけで整列することもできます。

@@91@@

[[DataFrame.align()]]にSeriesを渡す場合は、`axis`引数を使って、両方のオブジェクトをDataFrameのインデックスと列のどちらで整列するかを選べます。

@@92@@

### 再インデックスしながら値を埋める {#filling-while-reindexing}

[[Series.reindex()|reindex()]]は、省略可能な`method`引数を取ります。これは値を埋める方法で、次の表から選びます。

| 方法 | 動作 |
| --- | --- |
| ffill | 前の値で埋める |
| bfill | 後ろの値で埋める |
| nearest | 最も近いインデックスの値で埋める |

簡単なSeriesで、これらの方法を示します。

@@93@@

これらの方法を使うには、インデックスが昇順または降順に**並んでいる**必要があります。

（`method='nearest'`を除いて）[ffill](doc:user_guide/missing_data.html#missing-data-fillna)や[interpolate](doc:user_guide/missing_data.html#missing-data-interpolate)を使っても、同じ結果が得られることに注意してください。

@@94@@

[[Series.reindex()|reindex()]]は、インデックスが単調に増加または減少していない場合、ValueErrorを送出します。[[Series.fillna()|fillna()]]と[[Series.interpolate()|interpolate()]]は、インデックスの順序を確認しません。

### 再インデックスで値を埋めるときの制限 {#limits-on-filling-while-reindexing}

`limit`引数と`tolerance`引数を使うと、再インデックスしながら値を埋める動作をさらに制御できます。limitは、連続して埋める最大の数を指定します。

@@95@@

一方、toleranceは、インデックスとインデクサーの値の間の最大の距離を指定します。

@@96@@

`DatetimeIndex`、`TimedeltaIndex`、`PeriodIndex`に使う場合、可能なら`tolerance`は`Timedelta`に変換されることに注意してください。そのため、適切な文字列で許容範囲を指定できます。

### 軸からラベルを取り除く {#dropping-labels-from-an-axis}

`reindex`と密接に関係するメソッドに、[[DataFrame.drop()|drop()]]関数があります。軸からラベルの集まりを取り除きます。

@@97@@

次の方法でもできますが、少しわかりにくくなります。

@@98@@

### ラベルの名前の変更と対応付け {#renaming-mapping-labels}

[[DataFrame.rename()|rename()]]メソッドを使うと、対応付け（辞書やSeries）や任意の関数に基づいて、軸のラベルを変えられます。

@@99@@

関数を渡す場合は、どのラベルで呼び出しても値を返さなければなりません（また、重複しない値の集まりを作らなければなりません）。辞書やSeriesも使えます。

@@100@@

対応付けに含まれない列やインデックスのラベルは、名前が変わりません。対応付けに余分なラベルがあっても、エラーにはなりません。

[[DataFrame.rename()]]は、1つの`mapper`と、その対応付けを適用する`axis`を指定する「軸の形式」の呼び出し方にも対応しています。

@@101@@

最後に、[[Series.rename()|rename()]]にスカラーやリストのようなものを渡すと、`Series.name`属性を変更できます。

@@102@@

[[DataFrame.rename_axis()]]メソッドと[[Series.rename_axis()]]メソッドを使うと、（ラベルではなく）`MultiIndex`の特定の名前を変更できます。

@@103@@

## 反復 {#iteration}

pandasのオブジェクトに対する基本的な反復の動作は、型によって異なります。Seriesを反復すると、配列のようなものとみなされ、値が得られます。DataFrameは、辞書のように、オブジェクトの「キー」を反復します。

簡単に言うと、基本的な反復（`for i in object`）で得られるものは次のとおりです。

- **Series**：値
- **DataFrame**：列のラベル

そのため、たとえばDataFrameを反復すると、列名が得られます。

@@104@@

pandasのオブジェクトには、（キー、値）の組を反復する、辞書のような[[DataFrame.items()|items()]]メソッドもあります。

DataFrameの行を反復するには、次のメソッドを使えます。

- [[DataFrame.iterrows()|iterrows()]]：DataFrameの行を、（インデックス、Series）の組として反復します。行をSeriesオブジェクトに変換するので、dtypeが変わることがあり、性能にも影響します。
- [[DataFrame.itertuples()|itertuples()]]：DataFrameの行を、値の名前付きタプルとして反復します。[[DataFrame.iterrows()|iterrows()]]よりずっと高速で、DataFrameの値を反復するには、ほとんどの場合こちらを使うのが望ましいです。

:::warning

pandasのオブジェクトの反復は、一般に**低速**です。多くの場合、行を手作業で反復する必要はなく、次のどれかの方法で避けられます。

- *ベクトル化された*方法を探す。多くの操作は、組み込みのメソッドやNumPyの関数、（ブール）インデックスなどで行える
- 一度にDataFrameやSeriesの全体を処理できない関数がある場合は、値を反復する代わりに[[DataFrame.apply()|apply()]]を使うほうがよい。[関数の適用](#function-application)のドキュメントを参照
- 値を反復しながら操作する必要があり、性能が重要な場合は、内側のループをcythonやnumbaで書くことを検討する。この方法の例は、[性能の向上](doc:user_guide/enhancingperf.html#enhancingperf)の節を参照

:::

:::warning

反復しているものを**決して変更しないでください**。すべての場合に機能するとは限りません。データ型によっては、イテレーターがビューではなくコピーを返すので、書き込んでも効果がありません！

たとえば、次の場合、値を設定しても効果がありません。

@@105@@

:::

### items {#items}

辞書のようなインターフェースに合わせて、[[DataFrame.items()|items()]]はキーと値の組を反復します。

- **Series**：（インデックス、スカラー値）の組
- **DataFrame**：（列、Series）の組

例を示します。

@@106@@

### iterrows {#iterrows}

[[DataFrame.iterrows()|iterrows()]]を使うと、DataFrameの行をSeriesオブジェクトとして反復できます。インデックスの各値と、各行のデータを含むSeriesを返すイテレーターが返ります。

@@107@@

:::note

[[DataFrame.iterrows()|iterrows()]]は行ごとにSeriesを返すので、行の中でdtypeを保ち**ません**（DataFrameのdtypeは列ごとに保たれます）。例を示します。

@@108@@

Seriesとして返された`row`の値は、すべて浮動小数点数に変換されています。列`int`の元の整数の値も同じです。

@@109@@

行を反復しながらdtypeを保つには、[[DataFrame.itertuples()|itertuples()]]を使うほうがよいです。値の名前付きタプルを返し、一般に[[DataFrame.iterrows()|iterrows()]]よりずっと高速です。

:::

たとえば、不自然な方法ですが、DataFrameを次のように転置できます。

@@110@@

### itertuples {#itertuples}

[[DataFrame.itertuples()|itertuples()]]メソッドは、DataFrameの行ごとに名前付きタプルを返すイテレーターを返します。タプルの最初の要素は行に対応するインデックスの値で、残りの値は行の値です。

例を示します。

@@111@@

このメソッドは、行をSeriesオブジェクトに変換せず、単に値を名前付きタプルに入れて返します。そのため、[[DataFrame.itertuples()|itertuples()]]は値のデータ型を保ち、一般に[[DataFrame.iterrows()|iterrows()]]より高速です。

:::note

列名がPythonの識別子として無効な場合、重複している場合、アンダースコアで始まる場合は、位置による名前に変えられます。列の数が多い場合（255より多い場合）は、通常のタプルが返ります。

:::

## .dtアクセサー {#dt-accessor}

`Series`には、日時や期間のようなSeriesの場合に、Seriesの*値*の日時のようなプロパティを簡潔に返すアクセサーがあります。既存のSeriesと同じインデックスを持つSeriesが返ります。

@@112@@

これにより、次のような便利な式を書けます。

@@113@@

タイムゾーン付きへの変換も簡単です。

@@114@@

この種の操作をつなげることもできます。

@@115@@

[[Series.dt.strftime()]]を使うと、日時の値を文字列に書式化できます。標準の[`strftime()`](https://docs.python.org/ja/3/library/datetime.html#datetime.datetime.strftime)と同じ書式に対応しています。

@@116@@

@@117@@

`.dt`アクセサーは、期間と時間差のdtypeでも使えます。

@@118@@

@@119@@

:::note

日時のようなものでない値に対して`Series.dt`にアクセスすると、`TypeError`が送出されます。

:::

## ベクトル化された文字列メソッド {#vectorized-string-methods}

Seriesには、配列の各要素を簡単に操作できる、文字列処理のメソッドがそろっています。おそらく最も重要なのは、これらのメソッドが欠損値/NAの値を自動的に除外することです。Seriesの`str`属性からアクセスでき、一般に、対応する（スカラーの）組み込みの文字列メソッドと同じ名前が付いています。例を示します。

@@120@@

強力なパターンマッチのメソッドも用意されています。ただし、パターンマッチは一般に、デフォルトで[正規表現](https://docs.python.org/ja/3/library/re.html)を使う（場合によっては必ず使う）ことに注意してください。

:::note

pandas 1.0より前は、文字列メソッドを使えるのは`object` dtypeの`Series`だけでした。pandas 1.0では、文字列専用の[[StringDtype]]が追加されました。詳しくは[テキストのデータ型](doc:user_guide/text.html#text-types)を参照してください。

:::

完全な説明は、[ベクトル化された文字列メソッド](doc:user_guide/text.html#text-string-methods)を参照してください。

## 並べ替え {#sorting}

pandasは、インデックスのラベルによる並べ替え、列の値による並べ替え、両方の組み合わせによる並べ替えの3種類に対応しています。

### インデックスによる並べ替え {#by-index}

[[Series.sort_index()]]メソッドと[[DataFrame.sort_index()]]メソッドは、pandasのオブジェクトをインデックスのレベルで並べ替えます。

@@121@@

インデックスによる並べ替えでは、`key`引数も使えます。並べ替えるインデックスに適用する、呼び出し可能な関数を渡します。`MultiIndex`オブジェクトの場合、keyは、`level`で指定したレベルに、レベルごとに適用されます。

@@122@@

@@123@@

値による並べ替えでのkeyについては、[値による並べ替え](#by-values)を参照してください。

### 値による並べ替え {#by-values}

[[Series.sort_values()]]メソッドは、`Series`を値で並べ替えます。[[DataFrame.sort_values()]]メソッドは、`DataFrame`を列または行の値で並べ替えます。[[DataFrame.sort_values()]]の省略可能な`by`引数を使うと、順序を決めるために使う列を1つ以上指定できます。

@@124@@

`by`引数には、列名のリストを渡せます。例を示します。

@@125@@

これらのメソッドでは、`na_position`引数でNAの値の扱いを指定できます。

@@126@@

並べ替えでは、`key`引数も使えます。並べ替える値に適用する、呼び出し可能な関数を渡します。

@@127@@

@@128@@

`key`には値の[[Series]]が渡されます。変換した値を持つ、同じ形状の`Series`または配列を返さなければなりません。`DataFrame`オブジェクトの場合、keyは列ごとに適用されるので、この場合もkeyはSeriesを受け取り、Seriesを返すものにします。例を示します。

@@129@@

@@130@@

各列の名前や型を使って、列ごとに異なる関数を適用できます。

### インデックスと値による並べ替え {#by-indexes-and-values}

[[DataFrame.sort_values()]]の`by`引数に渡す文字列は、列とインデックスのレベル名のどちらでもかまいません。

@@131@@

「second」（インデックス）と「A」（列）で並べ替えます。

@@132@@

:::note

文字列が列名とインデックスのレベル名の両方に一致する場合は、警告が出て、列が優先されます。将来のバージョンでは、曖昧さのエラーになります。

:::

### searchsorted {#searchsorted}

Seriesには[[Series.searchsorted()|searchsorted()]]メソッドがあり、[`numpy.ndarray.searchsorted()`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.searchsorted.html)と同じように働きます。

@@133@@

### 最小の値と最大の値 {#smallest-largest-values}

`Series`には、小さいほうまたは大きいほうから`n`個の値を返す[[Series.nsmallest()|nsmallest()]]メソッドと[[Series.nlargest()|nlargest()]]メソッドがあります。大きな`Series`では、Series全体を並べ替えて結果に`head(n)`を呼び出すより、ずっと高速なことがあります。

@@134@@

`DataFrame`にも`nlargest`メソッドと`nsmallest`メソッドがあります。

@@135@@

### MultiIndexの列による並べ替え {#sorting-by-a-multiindex-column}

列がMultiIndexの場合は、並べ替えを明示的に指定し、`by`にすべてのレベルを指定しなければなりません。

@@136@@

## コピー {#copying}

pandasのオブジェクトの[[DataFrame.copy()|copy()]]メソッドは、元のデータをコピーし（軸のインデックスは不変なのでコピーしません）、新しいオブジェクトを返します。**オブジェクトをコピーする必要はめったにない**ことに注意してください。たとえば、DataFrameを*その場で*変更する方法はわずかしかありません。

- 列の挿入、削除、変更
- `index`属性や`columns`属性への代入
- 型がすべて同じデータでは、`values`属性や高度なインデックス指定による値の直接の変更

はっきりさせておくと、データを変更する副作用を持つpandasのメソッドはありません。ほとんどすべてのメソッドは新しいオブジェクトを返し、元のオブジェクトはそのまま残ります。データが変更されたなら、それは明示的に変更したからです。

## dtype {#dtypes}

pandasは、ほとんどの場合、SeriesやDataFrameの個々の列にNumPyの配列とdtypeを使います。NumPyは、`float`、`int`、`bool`、`timedelta64[ns]`、`datetime64[ns]`に対応しています（NumPyは、タイムゾーンを意識した日時には対応していません）。

pandasとサードパーティーのライブラリは、NumPyの型システムをいくつかの点で*拡張*しています。この節では、pandasが内部で行った拡張を説明します。pandasで使える独自の拡張を書く方法は、[拡張型](doc:development/extending.html#extending-extension-types)を参照してください。拡張を実装したサードパーティーのライブラリの一覧は、[エコシステムのページ](https://pandas.pydata.org/community/ecosystem.html)を参照してください。

次の表は、pandasのすべての拡張型の一覧です。`dtype`引数が必要なメソッドでは、表に示した文字列を指定できます。各型について詳しくは、それぞれのドキュメントの節を参照してください。

| データの種類 | データ型 | スカラー | 配列 | 文字列の別名 |
| --- | --- | --- | --- | --- |
| [タイムゾーンを意識した日時](doc:user_guide/timeseries.html#timeseries-timezone) | [[DatetimeTZDtype]] | [[Timestamp]] | [[arrays.DatetimeArray]] | `'datetime64[ns, <tz>]'` |
| [カテゴリカル](doc:user_guide/categorical.html#categorical) | [[CategoricalDtype]] | （なし） | [[Categorical]] | `'category'` |
| [期間](doc:user_guide/timeseries.html#timeseries-periods) | [[PeriodDtype]] | [[Period]] | [[arrays.PeriodArray]] | `'period[<freq>]'`、`'Period[<freq>]'` |
| [疎](doc:user_guide/sparse.html#sparse) | [[SparseDtype]] | （なし） | [[arrays.SparseArray]] | `'Sparse'`、`'Sparse[int]'`、`'Sparse[float]'` |
| [区間](doc:user_guide/advanced.html#advanced-intervalindex) | [[IntervalDtype]] | [[Interval]] | [[arrays.IntervalArray]] | `'interval'`、`'Interval'`、`'Interval[<numpy_dtype>]'`、`'Interval[datetime64[ns, <tz>]]'`、`'Interval[timedelta64[<freq>]]'` |
| [NULL許容整数](doc:user_guide/integer_na.html#integer-na) | [[Int64Dtype]]など | （なし） | [[arrays.IntegerArray]] | `'Int8'`、`'Int16'`、`'Int32'`、`'Int64'`、`'UInt8'`、`'UInt16'`、`'UInt32'`、`'UInt64'` |
| [NULL許容浮動小数点数](doc:reference/arrays.html#api-arrays-float-na) | [[Float64Dtype]]など | （なし） | [[arrays.FloatingArray]] | `'Float32'`、`'Float64'` |
| [文字列](doc:user_guide/text.html#text) | [[StringDtype]] | [`str`](https://docs.python.org/ja/3/library/stdtypes.html#str) | [[arrays.StringArray]] | `'string'` |
| [ブール値（NAあり）](doc:reference/arrays.html#api-arrays-bool) | [[BooleanDtype]] | [`bool`](https://docs.python.org/ja/3/library/functions.html#bool) | [[arrays.BooleanArray]] | `'boolean'` |

pandasには、文字列を保存する方法が2つあります。

1. `object` dtype。文字列を含む、任意のPythonオブジェクトを保持できる
2. [[StringDtype]]。文字列専用

一般に、[[StringDtype]]を使うことをおすすめします。詳しくは[テキストのデータ型](doc:user_guide/text.html#text-types)を参照してください。

最後に、任意のオブジェクトは`object` dtypeを使って保存できますが、できるだけ避けてください（性能のためと、ほかのライブラリやメソッドとの相互運用性のためです。[objectの変換](#object-conversion)を参照してください）。

DataFrameの便利な[[DataFrame.dtypes|dtypes]]属性は、各列のデータ型を持つSeriesを返します。

@@137@@

`Series`オブジェクトでは、[[Series.dtype|dtype]]属性を使います。

@@138@@

pandasのオブジェクトの*1つの列*に複数のdtypeのデータが含まれる場合、列のdtypeは、すべてのデータ型を収められるように選ばれます（`object`が最も一般的です）。

@@139@@

`DataFrame`の中の各型の列の数は、`DataFrame.dtypes.value_counts()`を呼び出して調べられます。

@@140@@

数値のdtypeは伝わり、DataFrameの中で共存できます。（`dtype`キーワードで直接、または渡した`ndarray`や`Series`を通して）dtypeを渡すと、DataFrameの操作の中で保たれます。さらに、異なる数値のdtypeが1つにまとめられることは**ありません**。次の例で、その様子を見てみましょう。

@@141@@

### デフォルト {#defaults}

デフォルトでは、プラットフォーム（32ビットか64ビットか）に*関係なく*、整数型は`int64`、浮動小数点数型は`float64`です。次の例はすべて`int64` dtypeになります。

@@142@@

NumPyは、配列を作るときに*プラットフォームに依存する*型を選ぶことに注意してください。次の例は、32ビットのプラットフォームでは`int32`に**なります**。

@@143@@

### アップキャスト {#upcasting}

型は、ほかの型と組み合わせると、*アップキャスト*されることがあります。つまり、現在の型から昇格します（たとえば`int`から`float`へ）。

@@144@@

[[DataFrame.to_numpy()]]は、dtypeの*最小公分母*を返します。つまり、結果の型がそろったNumPy配列で、**すべて**の型を収められるdtypeです。これにより、*アップキャスト*が強制されることがあります。

@@145@@

### astype {#astype}

[[DataFrame.astype()|astype()]]メソッドを使うと、dtypeを明示的に別のものに変換できます。デフォルトでは、dtypeが変わらない場合でもコピーを返します（この動作を変えるには`copy=False`を渡します）。また、astypeの操作が無効な場合は、例外を送出します。

アップキャストは、必ず**NumPy**の規則に従います。操作に2つの異なるdtypeが含まれる場合は、より*一般的*なほうが、操作の結果として使われます。

@@146@@

[[DataFrame.astype()|astype()]]を使って、列の一部を指定した型に変換します。

@@147@@

[[DataFrame.astype()|astype()]]に辞書を渡して、特定の列を特定のdtypeに変換します。

@@148@@

:::note

[[DataFrame.astype()|astype()]]と[[DataFrame.loc|loc]]を使って、列の一部を指定した型に変換しようとすると、アップキャストが行われます。

[[DataFrame.loc|loc]]は、代入するものを現在のdtypeに合わせようとしますが、`[]`は、右辺のdtypeを使って上書きします。そのため、次のコードは意図しない結果になります。

@@149@@

:::

### objectの変換 {#object-conversion}

pandasには、`object` dtypeからほかの型への変換を強制するための、さまざまな関数があります。データがすでに正しい型でありながら、`object`配列に保存されている場合は、[[DataFrame.infer_objects()]]メソッドと[[Series.infer_objects()]]メソッドを使って、正しい型に緩やかに変換できます。

@@150@@

データを転置したため、最初の推測ではすべての列がobjectとして保存されましたが、`infer_objects`がそれを修正します。

@@151@@

次の関数は、1次元のobject配列やスカラーに使え、オブジェクトを指定した型に強制的に変換します。

- [[to_numeric()]]（数値のdtypeへの変換）

  @@152@@

- [[to_datetime()]]（日時オブジェクトへの変換）

  @@153@@

- [[to_timedelta()]]（時間差オブジェクトへの変換）

  @@154@@

変換を強制するには、`errors`引数を渡します。これは、目的のdtypeやオブジェクトに変換できない要素をpandasがどう扱うかを指定します。デフォルトは`errors='raise'`で、変換の途中で見つかったエラーがすべて送出されます。しかし、`errors='coerce'`の場合、エラーは無視され、pandasは問題のある要素を（日時と時間差の場合は）`pd.NaT`、（数値の場合は）`np.nan`に変換します。これは、読み込むデータのほとんどが目的のdtype（数値や日時など）でありながら、ときどき合わない要素が混ざっていて、それを欠損値として表したい場合に役立ちます。

@@155@@

オブジェクトの変換のほかに、[[to_numeric()]]には`downcast`引数があります。これを使うと、新しく（またはもとから）数値になっているデータを、より小さいdtypeにダウンキャストでき、メモリを節約できます。

@@156@@

これらのメソッドは、1次元の配列、リスト、スカラーだけに適用できるので、DataFrameのような多次元のオブジェクトに直接使うことはできません。しかし、[[DataFrame.apply()|apply()]]を使うと、関数を各列に効率的に「適用」できます。

@@157@@

### 注意点 {#gotchas}

`integer`型のデータに選択の操作を行うと、データが簡単に`floating`へアップキャストされることがあります。`nan`が生じない場合は、入力データのdtypeが保たれます。[整数のNAへの対応](doc:user_guide/gotchas.html#gotchas-intna)も参照してください。

@@158@@

一方、浮動小数点数のdtypeは変わりません。

@@159@@

## `dtype`に基づく列の選択 {#selecting-columns-based-on-dtype}

[[DataFrame.select_dtypes()|select_dtypes()]]メソッドは、`dtype`に基づいて列の部分集合を取り出します。

まず、さまざまなdtypeを持つ[[DataFrame]]を作りましょう。

@@160@@

dtypeは次のとおりです。

@@161@@

[[DataFrame.select_dtypes()|select_dtypes()]]には`include`と`exclude`の2つの引数があり、「これらのdtypeを*持つ*列がほしい」（`include`）、「これらのdtypeを*持たない*列がほしい」（`exclude`）と指定できます。

たとえば、`bool`の列を選択するには、次のようにします。

@@162@@

[NumPyのdtypeの階層](https://numpy.org/doc/stable/reference/arrays.scalars.html)にあるdtypeの名前を渡すこともできます。

@@163@@

[[DataFrame.select_dtypes()|select_dtypes()]]は、総称的なdtypeでも使えます。

たとえば、符号なし整数を除外して、すべての数値とブール値の列を選択するには、次のようにします。

@@164@@

文字列の列を選択するには、`str`を含めます。

@@165@@

:::note

これはpandas 3.0での変更です。以前は、文字列は`object` dtypeの列に保存されていたので、`include=[object]`で選択されました。両方のバージョンで動くコードの書き方について詳しくは、[移行ガイド](doc:user_guide/migration.html#string-migration-select-dtypes)を参照してください。

:::

`numpy.number`のような総称的な`dtype`の子のdtypeをすべて見るには、子のdtypeの木を返す関数を定義します。

@@166@@

NumPyのdtypeは、すべて`numpy.generic`のサブクラスです。

@@167@@

:::note

pandasは、`category`型と`datetime64[ns, tz]`型も定義しています。これらは通常のNumPyの階層に組み込まれていないので、上の関数では表示されません。

:::
