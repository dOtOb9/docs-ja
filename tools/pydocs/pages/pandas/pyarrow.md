# PyArrowの機能

pandasは、[PyArrow](https://arrow.apache.org/docs/python/index.html)を利用して機能を拡張し、さまざまなAPIの性能を向上させられます。利点は次のとおりです。

- NumPyより豊富な[データ型](https://arrow.apache.org/docs/python/api/datatypes.html)を使える
- すべてのデータ型で欠損データ（NA）に対応する
- 高速なIOの読み込みと統合できる
- Apache Arrowの仕様に基づくほかのデータフレームライブラリ（polars、cuDFなど）と相互運用しやすくなる

この機能を使うには、[対応する最低限のバージョンのPyArrow](doc:getting_started/install.html#install-optional-dependencies)がインストールされていることを確認してください。

## データ構造との統合 {#data-structure-integration}

[[Series]]、[[Index]]、[[DataFrame]]の列は、NumPy配列に似た[`pyarrow.ChunkedArray`](https://arrow.apache.org/docs/python/generated/pyarrow.ChunkedArray.html)に直接基づかせることができます。pandasの主なデータ構造からこれらを作るには、`"int64[pyarrow]"`のように、型の後に`[pyarrow]`を付けた文字列を`dtype`引数に渡します。

@@1@@

:::note

文字列の別名`"string[pyarrow]"`は`pd.StringDtype("pyarrow")`に対応し、`dtype=pd.ArrowDtype(pa.string())`を指定するのとは同じではありません。一般に、データに対する操作は同じように動作しますが、`pd.StringDtype("pyarrow")`はNumPyに基づくNULL許容の型を返すことがあり、`pd.ArrowDtype(pa.string())`は[[ArrowDtype]]を返します。

@@2@@

:::

引数を取るPyArrowの型では、その引数を持つPyArrowの型を[[ArrowDtype]]に渡して、`dtype`引数で使えます。

@@3@@

@@4@@

@@5@@

すでに[`pyarrow.Array`](https://arrow.apache.org/docs/python/generated/pyarrow.Array.html)や[`pyarrow.ChunkedArray`](https://arrow.apache.org/docs/python/generated/pyarrow.ChunkedArray.html)がある場合は、[[arrays.ArrowExtensionArray]]に渡して、対応する[[Series]]、[[Index]]、[[DataFrame]]オブジェクトを作れます。

@@6@@

[[Series]]や[[Index]]からpyarrowの[`pyarrow.ChunkedArray`](https://arrow.apache.org/docs/python/generated/pyarrow.ChunkedArray.html)を取り出すには、[[Series]]や[[Index]]に対して、pyarrowの配列のコンストラクターを呼び出します。

@@7@@

[`pyarrow.Table`](https://arrow.apache.org/docs/python/generated/pyarrow.Table.html)を[[DataFrame]]に変換するには、`types_mapper=pd.ArrowDtype`を指定して[`pyarrow.Table.to_pandas()`](https://arrow.apache.org/docs/python/generated/pyarrow.Table.html#pyarrow.Table.to_pandas)メソッドを呼び出します。

@@8@@

## 操作 {#operations}

PyArrowのデータ構造との統合は、pandasの[[api.extensions.ExtensionArray|ExtensionArray]]の[インターフェース](doc:development/extending.html#extending-extension-types)を通して実装されています。そのため、このインターフェースがpandasのAPIに組み込まれているところで、機能を使えます。さらに、使える場合は、PyArrowの[計算関数](https://arrow.apache.org/docs/python/api/compute.html)で高速化されます。対象は次のとおりです。

- 数値の集約
- 数値の算術演算
- 数値の丸め
- 論理関数と比較関数
- 文字列の機能
- 日時の機能

PyArrowの計算関数で高速化される操作の例を、いくつか示します。

@@9@@

@@10@@

@@11@@

## 入出力の読み込み {#i-o-reading}

PyArrowはIOの読み込み機能も備えていて、pandasのいくつかのIOの読み込み関数に統合されています。次の関数には`engine`キーワードがあり、PyArrowに処理を任せて、IOの読み込みを高速化できます。

- [[read_csv()]]
- [[read_feather()]]
- [[read_json()]]
- [[read_orc()]]
- [[read_parquet()]]
- [[read_table()]]（実験的）

@@12@@

デフォルトでは、これらの関数と、そのほかのすべてのIOの読み込み関数は、NumPyに基づくデータを返します。`dtype_backend="pyarrow"`引数を指定すると、PyArrowに基づくデータを返せます。PyArrowに基づくデータを返すために、`engine="pyarrow"`を設定する必要は必ずしもありません。

@@13@@

IOの読み込み以外のいくつかの関数でも、`dtype_backend`引数を使ってPyArrowに基づくデータを返せます。

- [[to_numeric()]]
- [[DataFrame.convert_dtypes()]]
- [[Series.convert_dtypes()]]
