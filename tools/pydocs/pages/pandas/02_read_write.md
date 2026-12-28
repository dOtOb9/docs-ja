# 表形式のデータの読み書き

@@1@@

<details>
<summary>このチュートリアルで使うデータ：タイタニック号のデータ</summary>

CSVとして保存されたタイタニック号のデータセットを使います。データは次の列からなります。

- PassengerId：乗客のID
- Survived：乗客が生存したかどうか。`0`はいいえ、`1`ははい
- Pclass：3つのチケットの等級（`1`等、`2`等、`3`等）のどれか
- Name：乗客の名前
- Sex：乗客の性別
- Age：乗客の年齢
- SibSp：同乗している兄弟姉妹または配偶者の数
- Parch：同乗している親または子の数
- Ticket：乗客のチケット番号
- Fare：運賃
- Cabin：乗客の客室番号
- Embarked：乗船した港

[元データ](https://github.com/pandas-dev/pandas/raw/main/doc/data/titanic.csv)

</details>

![pandasは、read_*でさまざまな形式を読み込み、to_*で書き出す](./img/02_io_readwrite.svg)

> CSVファイルとして手に入る、タイタニック号の乗客データを分析したい。

@@2@@

pandasの[[read_csv()]]関数は、csvファイルとして保存されたデータをpandasの`DataFrame`に読み込みます。pandasは、さまざまなファイル形式やデータソース（csv、excel、sql、json、parquetなど）に標準で対応していて、どれも名前が`read_*`で始まります。

データを読み込んだら、必ずデータを確認してください。`DataFrame`を表示すると、デフォルトでは最初と最後の5行が表示されます。

@@3@@

> pandasのDataFrameの最初の8行を見たい。

@@4@@

`DataFrame`の最初のN行を見るには、必要な行数（ここでは8）を引数にして[[DataFrame.head()|head()]]メソッドを使います。

:::note

最後のN行を見たい場合は、[[DataFrame.tail()|tail()]]メソッドがあります。たとえば、`titanic.tail(10)`はDataFrameの最後の10行を返します。

:::

pandasが各列のデータ型をどう解釈したかは、`dtypes`属性で確認できます。

@@5@@

列ごとに、使われているデータ型が表示されます。この`DataFrame`のデータ型は、整数（`int64`）、浮動小数点数（`float64`）、文字列（`object`）です。

:::note[訳注]

pandas 3では、上の出力のように、文字列のデータ型は`object`ではなく`str`と表示されます。このページのほかの説明の`object`も、同じように読み替えてください。

:::

:::note

`dtypes`を参照するときは、丸括弧`()`を付けません！`dtypes`は、`DataFrame`と`Series`の属性です。`DataFrame`や`Series`の属性に`()`は不要です。属性は`DataFrame`や`Series`の特性を表すのに対し、丸括弧`()`が必要なメソッドは、[最初のチュートリアル](doc:getting_started/intro_tutorials/01_table_oriented.html)で紹介したように、`DataFrame`や`Series`で何かを*します*。

:::

> 同僚から、タイタニック号のデータを表計算ソフトのファイルでほしいと頼まれた。

:::note

[[DataFrame.to_excel|to_excel()]]と[[read_excel()]]を使うには、インストールのドキュメントの[Excelファイル](doc:getting_started/install.html#install-excel-dependencies)の節で説明しているExcelリーダーをインストールする必要があります。

:::

@@6@@

`read_*`関数がpandasにデータを読み込むのに対し、`to_*`メソッドはデータを保存します。[[DataFrame.to_excel()|to_excel()]]メソッドは、データをexcelファイルとして保存します。この例では、`sheet_name`をデフォルトの*Sheet1*ではなく*passengers*にしています。`index=False`を設定すると、行のインデックスラベルはシートに保存されません。

対応する読み込み関数[[read_excel()]]を使うと、データを`DataFrame`に読み込み直せます。

@@7@@

@@8@@

> `DataFrame`の技術的な要約を知りたい。

@@9@@

[[DataFrame.info()|info()]]メソッドは、`DataFrame`についての技術的な情報を示します。出力を詳しく説明します。

- 確かに[[DataFrame]]です。
- エントリは891個、つまり891行あります。
- 各行には行ラベル（`index`）があり、値は0から890までです。
- 表には12の列があります。ほとんどの列は、すべての行に値があります（891個の値がすべて`non-null`）。欠損値があり、`non-null`の値が891個より少ない列もあります。
- `Name`、`Sex`、`Ticket`、`Cabin`、`Embarked`の列はテキストデータ（文字列、つまり`object`）です。ほかの列は数値データで、整数（`integer`）のものと実数（`float`）のものがあります。
- 各列のデータの種類（文字、整数など）は、`dtypes`の一覧として要約されています。
- DataFrameを保持するのに使われるRAMのおおよその量も示されます。

:::tip[覚えておくこと]

- さまざまなファイル形式やデータソースからpandasへのデータの読み込みには、`read_*`関数を使う
- pandasからのデータの書き出しには、各種の`to_*`メソッドを使う
- 最初の確認には、`head`、`tail`、`info`メソッドと`dtypes`属性が便利である

:::

:::info[ユーザーガイド]

pandasの入出力の全体像は、[読み込み関数と書き出し関数](doc:user_guide/io.html#io)の節を参照してください。

:::
