# ユーザー定義関数（UDF）

pandasのユーザー定義関数（UDF）を使うと、データに独自の計算を適用して、ライブラリの機能を拡張できます。pandasにはデータを操作するための組み込み関数がそろっていますが、組み込みのメソッドだけでは足りない場合に、UDFで柔軟に対応できます。これらの関数は、要素ごと、行ごと、列ごと、グループごとのさまざまなレベルで適用でき、使うメソッドによって動作が異なります。

Seriesに適用するUDFの簡単な例を示します。

@@1@@

## ユーザー定義関数を使わないほうがよい理由 {#why-not-to-use-user-defined-functions}

UDFは柔軟ですが、主に性能と動作に関して、大きな欠点があります。UDFを使うと、pandasは結果の型を推測しなければならず、その推測が間違っている可能性があります。さらに、ベクトル化された操作とは違い、pandasは計算を最適化できないので、UDFは低速で、処理が非効率になります。

:::note

一般に、ほとんどの作業は、pandasの組み込みメソッドやベクトル化された操作で行うことができ、そうすべきです。

:::

欠点はありますが、UDFは次のような場合に役立ちます。

- **独自の計算が必要な場合**：pandasの組み込みメソッドでは扱えない、複雑な処理や特定の分野の計算を実装する
- **pandasの機能を拡張する場合**：pandasにない外部ライブラリや専用のアルゴリズムを適用する
- **グループ化した複雑な操作を扱う場合**：標準のメソッドが対応していない操作を、グループ化したデータに行う

例を示します。

@@2@@

## ユーザー定義関数に対応するメソッド {#methods-that-support-user-defined-functions}

ユーザー定義関数は、pandasのさまざまなメソッドで適用できます。

| メソッド | 関数の入力 | 関数の出力 | 説明 |
| --- | --- | --- | --- |
| [map](#map) | スカラー | スカラー | 各要素に関数を適用する |
| [apply](#apply)（axis=0） | 列（Series） | 列（Series） | 各列に関数を適用する |
| [apply](#apply)（axis=1） | 行（Series） | 行（Series） | 各行に関数を適用する |
| [pipe](#pipe) | SeriesまたはDataFrame | SeriesまたはDataFrame | 関数をつなげて、SeriesやDataFrameに適用する |
| [filter](#filter) | SeriesまたはDataFrame | ブールマスク | 関数はオブジェクトを受け取り、ブールマスクを返す。マスクが`False`の行は結果から取り除かれる |
| [agg](#agg) | SeriesまたはDataFrame | スカラーまたはSeries | 値を集約し、要約する。合計や独自の集約など |
| [transform](#transform)（axis=0） | 列（Series） | 列（Series） | `apply`の（axis=0）と同じ。ただし、関数がデータの形状を変えると例外を送出する |
| [transform](#transform)（axis=1） | 行（Series） | 行（Series） | `apply`の（axis=1）と同じ。ただし、関数がデータの形状を変えると例外を送出する |

pandasでUDFを適用するときは、作業に合わせて適切なメソッドを選ぶことが重要です。それぞれのメソッドには強みがあり、異なる使い道のために作られています。各メソッドの目的と動作を理解しておくと、適切に判断でき、より効率的で保守しやすいコードになります。

:::note

これらのメソッドのいくつかは、groupby、resample、さまざまなウィンドウのオブジェクトにも適用できます。詳しくは[group by](doc:user_guide/groupby.html#groupby)、[resample()](doc:user_guide/timeseries.html#timeseries)、[rolling()](doc:user_guide/window.html#window)、[expanding()](doc:user_guide/window.html#window)、[ewm()](doc:user_guide/window.html#window)を参照してください。

:::

### `Series.map()`と`DataFrame.map()` {#map}

`map()`メソッドは、要素ごとのUDFを適用するためのものです。つまり、`Series`や`DataFrame`の各要素に対して関数が呼び出され、個々の値やセルが関数の引数になります。リファレンスは[[Series.map()]]と[[DataFrame.map()]]です。

@@3@@

この例では、`to_fahrenheit`関数は、`DataFrame`の値ごとに1回ずつ、合計6回呼び出されます。各呼び出しの結果は、結果の`DataFrame`の対応するセルに入ります。

一般に、`map`はベクトル化を利用しないので低速です。値ごとにPythonの関数を呼び出す必要があり、中規模や大規模なデータを扱う場合は、かなり遅くなります。

使う場面：DataFrameやSeriesに要素ごとのUDFを適用するときは、`map()`を使います。

### `Series.apply()`と`DataFrame.apply()` {#apply}

`apply()`メソッドを使うと、列全体や行全体にUDFを適用できます。`map()`とは違い、関数は個々の値ではなく、列（または行）ごとに呼び出されます。リファレンスは[[Series.apply()]]と[[DataFrame.apply()]]です。

@@4@@

この例では、`map()`では6回だったのに対して、`to_fahrenheit`は2回だけ呼び出されます。各列の操作がベクトル化され、Pythonでデータを反復して関数を呼び出すオーバーヘッドが大きく減るので、`map()`を使うより高速です。

関数が結果を計算するために、すべてのデータを必要とすることがあります。`map()`では、関数が一度にアクセスできる要素は1つだけなので、`apply()`が必要です。

@@5@@

この例では、`normalize`関数は、各要素を割るために列全体の平均を計算する必要があります。そのため、要素ごとに関数を呼び出すことはできず、関数が列全体を受け取る必要があります。

`axis=1`を指定すると、`apply()`は行ごとに関数を実行できます。

@@6@@

この例では、`hotter`関数は行ごとに1回ずつ、合計3回呼び出されます。各呼び出しは引数として行全体を受け取るので、行の中の2つ以上の値を必要とする計算ができます。

`apply`は、[[SeriesGroupBy.apply()]]、[[DataFrameGroupBy.apply()]]、[[api.typing.Rolling.apply()|Rolling.apply()]]、[[api.typing.Expanding.apply()|Expanding.apply()]]、[[api.typing.Resampler.apply()|Resampler.apply()]]でも使えます。groupby操作での`apply`について詳しくは、[柔軟なapply](doc:user_guide/groupby.html#groupby-apply)を参照してください。

使う場面：`apply()`は、代わりになるベクトル化されたメソッドやUDFのメソッドがない場合に適しています。ただし、可能な限り、ベクトル化された操作で性能を最適化することを検討してください。

### `Series.pipe()`と`DataFrame.pipe()` {#pipe}

`pipe`メソッドは`map`や`apply`に似ていますが、関数は、呼び出し元の`Series`や`DataFrame`の全体を受け取ります。リファレンスは[[Series.pipe()]]と[[DataFrame.pipe()]]です。

@@7@@

これは、`DataFrame`を引数にして`normalize`関数を呼び出すのと同じです。

@@8@@

`pipe`を使う主な利点は読みやすさです。複数の関数を呼び出すときに、メソッドチェーンを使った、よりわかりやすいコードになります。

@@9@@

`pipe`は、[[SeriesGroupBy.pipe()]]、[[DataFrameGroupBy.pipe()]]、[[api.typing.Resampler.pipe()|Resampler.pipe()]]でも使えます。groupby操作での`pipe`について詳しくは、[関数呼び出しのパイプ](doc:user_guide/groupby.html#groupby-pipe)を参照してください。

使う場面：操作のパイプラインを作り、コードを読みやすく保守しやすくしておきたいときは、`pipe()`を使います。

### `Series.filter()`と`DataFrame.filter()` {#filter}

`filter`メソッドは、特定の条件に合う行の部分集合を選択するために使います。[[Series.filter()]]と[[DataFrame.filter()]]には、オブジェクトを受け取ってブールマスクを返す呼び出し可能オブジェクトを渡せます。マスクがTrueの行が残ります。これは、中間のオブジェクトに名前がないメソッドチェーンの中で便利です。

@@10@@

ブールマスクによる絞り込みについて詳しくは、[DataFrame.filterによる絞り込み](doc:user_guide/indexing.html#indexing-boolean-filter)を参照してください。一方、[[SeriesGroupBy.filter()]]と[[DataFrameGroupBy.filter()]]は、グループごとに1回関数を呼び出します。groupby操作での`filter`について詳しくは、[groupbyの絞り込み](doc:user_guide/groupby.html#groupby-filter)を参照してください。

### `Series.agg()`と`DataFrame.agg()` {#agg}

`agg`メソッドは、データ点の集まりを1つに集約するために使います。`min`、`max`、`mean`、`sum`などの最も一般的な集約関数は、すでにpandasに実装されています。`agg`を使うと、ほかの独自の集約関数を実装できます。リファレンスは[[Series.agg()]]と[[DataFrame.agg()]]です。

@@11@@

使う場面：各入力に対してスカラー値を返す独自の集約を行うときは、`agg()`を使います。

### `Series.transform()`と`DataFrame.transform()` {#transform}

`transform`メソッドは集約に似ていますが、結果が元のデータにブロードキャストされる点が異なります。リファレンスは[[Series.transform()]]と[[DataFrame.transform()]]です。

@@12@@

この例では、`warm_up_all_days`関数は集約と同じように`max`を計算します。しかし、最大値だけを返すのではなく、各日の値をその都市の最高気温に置き換えた、元と同じ形状の`DataFrame`を返します。

`transform`は、[[SeriesGroupBy.transform()]]、[[DataFrameGroupBy.transform()]]、[[api.typing.Resampler.transform()|Resampler.transform()]]でも使え、こちらのほうがよく使われます。groupby操作での`transform`について詳しくは、[groupbyの変換](doc:user_guide/groupby.html#groupby-transform)を参照してください。

使う場面：集約を行い、その結果をDataFrameの元の構造で返す必要があるときに使います。

## 性能 {#performance}

UDFは柔軟ですが、特に純粋なPythonで書いた場合は性能の問題が生じることがあるので、使うことは一般にすすめられません。効率を上げるには、よくある操作では、UDFの代わりに組み込みの`NumPy`や`pandas`の関数を使うことを検討してください。

:::note

性能が非常に重要な場合は、UDFに頼る前に**ベクトル化された操作**を検討してください。

:::

### ベクトル化された操作 {#vectorized-operations}

UDFを使う場合と、ベクトル化された操作を使う場合の比較を示します。

@@13@@

それぞれの操作にかかる時間を測ります。

@@14@@

pandasのベクトル化された操作は、UDFを使う[[DataFrame.apply()]]よりもずっと高速です。`NumPy`を通して高度に最適化されたCの関数を利用し、配列全体を一度に処理するからです。この方法では、Pythonで行をループし、行ごとに関数を呼び出すという、低速で非効率なオーバーヘッドを避けられます。さらに、`NumPy`の配列はメモリ効率とCPUレベルの最適化の恩恵を受けるので、可能な限り、ベクトル化された操作を選ぶのが望ましいです。

### UDFの性能の向上 {#improving-performance-with-udfs}

UDFが必要な場面でも、性能の欠点を和らげる方法があります。1つは、**Numba**を使うことです。Numbaは、実行時にPythonの関数を最適化された機械語にコンパイルして、数値計算のPythonコードを大きく高速化できる、JIT（Just-In-Time）コンパイラーです。

UDFに`@numba.jit`を付けると、特に計算量の多い処理で、ベクトル化された操作に近い性能を得られます。

:::note

**Numba**の使い方のもっと詳しい説明は、ユーザーガイドの[性能の向上](doc:user_guide/enhancingperf.html#enhancingperf-numba)も参照してください。

:::

### `DataFrame.pipe()`で処理を組み合わせる {#using-dataframe-pipe-for-composable-logic}

読みやすさと組み合わせやすさを高めるもう1つの便利な書き方は、[[DataFrame.pipe()]]メソッドを使うことです。ベクトル化された処理とUDFを混ぜる場合に、特に役立ちます。

[[DataFrame.pipe()]]は直接性能を上げるものではありませんが、オブジェクト全体を関数に渡すことで、メソッドチェーンをすっきりと書けます。独自の変換をつなげるときに特に役立ちます。

@@15@@

これは、機能としては`add_ratio_column(df)`を呼び出すのと同じですが、コードをすっきりと、組み合わせやすく保てます。[[DataFrame.pipe()]]に渡す関数では、ベクトル化された操作、行ごとのUDF、そのほかのどんな処理も使えます。[[DataFrame.pipe()]]は、関数の中身を問いません。

:::note

[[DataFrame.pipe()]]自体は性能を上げませんが、すっきりとした、部品に分かれた設計を促します。また、ベクトル化された処理とUDFによる処理の両方を、メソッドチェーンの中で組み合わせられます。

:::
