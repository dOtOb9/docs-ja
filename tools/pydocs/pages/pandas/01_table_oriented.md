# pandasが扱うデータの種類

> pandasを使い始めたい。

@@1@@

pandasパッケージを読み込んで使い始めるには、パッケージをインポートします。pandasの別名として、コミュニティで合意されているのは`pd`です。そのため、pandasのドキュメントではすべて、pandasを`pd`として読み込むことを標準としています。

## pandasでのデータ表の表し方 {#pandas-data-table-representation}

![DataFrameは行と列からなる表](./img/01_table_dataframe.svg)

> タイタニック号の乗客データを保存したい。何人かの乗客について、名前（文字）、年齢（整数）、性別（male / female）のデータがわかっている。

@@2@@

データを手作業で表に入れるには、`DataFrame`を作ります。リストを値に持つPythonの辞書を使うと、辞書のキーが列の見出しに、各リストの値が`DataFrame`の列になります。

[[DataFrame]]は2次元のデータ構造で、文字、整数、浮動小数点数、カテゴリカルデータなど、異なる型のデータを列に保存できます。表計算ソフトのシート、SQLのテーブル、[R](https://www.r-project.org/)の`data.frame`に似ています。

- この表には3つの列があり、それぞれに列ラベルがあります。列ラベルは`Name`、`Age`、`Sex`です。
- `Name`列は、値がそれぞれ文字列のテキストデータです。`Age`列は数値、`Sex`列はテキストデータです。
- インデックスは各行のラベルです。デフォルトでは、0から始まる整数の並びになります。

表計算ソフトでは、このデータの表はよく似た見た目になります。

![同じデータを表計算ソフトで表示した様子](./img/01_table_spreadsheet.png)

## `DataFrame`の各列は`Series` {#each-column-in-a-dataframe-is-a-series}

![DataFrameの1つの列がSeries](./img/01_table_series.svg)

> `Age`列のデータだけを扱いたい。

@@3@@

pandasの[[DataFrame]]から1つの列を選択すると、結果はpandasの[[Series]]になります。列を選択するには、角括弧`[]`の中に列ラベルを書きます。

:::note

Pythonの[辞書](https://docs.python.org/ja/3/tutorial/datastructures.html#tut-dictionaries)を知っていれば、1つの列の選択は、キーを使った辞書の値の選択とよく似ています。

:::

`Series`を一から作ることもできます。

@@4@@

pandasの`Series`は`DataFrame`の1つの列なので、列ラベルがありません。行ラベルはあります。

## DataFrameやSeriesで何かをする {#do-something-with-a-dataframe-or-series}

> 乗客の年齢の最大値を知りたい。

`DataFrame`から`Age`列を選択し、`max()`を適用します。

@@5@@

`Series`にも適用できます。

@@6@@

`max()`メソッドの例のように、`DataFrame`や`Series`では何かを*する*ことができます。pandasには多くの機能があり、それぞれが`DataFrame`や`Series`に適用できる*メソッド*です。メソッドは関数なので、丸括弧`()`を忘れないでください。

> データ表の数値データについて、基本的な統計量を知りたい。

@@7@@

[[DataFrame.describe()|describe()]]メソッドは、`DataFrame`の数値データの概要をすばやく示します。`Name`列と`Sex`列はテキストデータなので、デフォルトでは[[DataFrame.describe()|describe()]]の対象になりません。

pandasの操作の多くは、`DataFrame`か`Series`を返します。[[DataFrame.describe()|describe()]]メソッドは、pandasの`Series`または`DataFrame`を返す操作の一例です。

:::info[ユーザーガイド]

`describe`のそのほかのオプションは、[describeによる集約](doc:user_guide/basics.html#basics-describe)の節を参照してください。

:::

:::note

これは出発点にすぎません。表計算ソフトと同じように、pandasはデータを列と行のある表として表します。表し方だけでなく、表計算ソフトで行うデータの操作や計算も、pandasで行えます。続きのチュートリアルを読んで始めましょう！

:::

:::tip[覚えておくこと]

- パッケージは`import pandas as pd`でインポートする
- データの表は、pandasの`DataFrame`として保存される
- `DataFrame`の各列は`Series`である
- `DataFrame`や`Series`にメソッドを適用して、いろいろなことができる

:::

:::info[ユーザーガイド]

`DataFrame`と`Series`についての詳しい説明は、[データ構造入門](doc:user_guide/dsintro.html#dsintro)にあります。

:::
