# 複数の表のデータを結合する

@@1@@

<details>
<summary>このチュートリアルで使うデータ：二酸化窒素の大気質データ</summary>

NO<sub>2</sub>についての大気質データを使います。[OpenAQ](https://openaq.org)が公開しているもので、[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使ってダウンロードしました。

`air_quality_no2_long.csv`データセットには、パリ、アントワープ、ロンドンの測定局*FR04014*、*BETR801*、*London Westminster*のNO<sub>2</sub>の値が入っています。

[元データ](https://github.com/pandas-dev/pandas/tree/main/doc/data/air_quality_no2_long.csv)

</details>

@@2@@

<details>
<summary>このチュートリアルで使うデータ：粒子状物質の大気質データ</summary>

2.5マイクロメートル未満の粒子状物質についての大気質データを使います。[OpenAQ](https://openaq.org)が公開しているもので、[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使ってダウンロードしました。

`air_quality_pm25_long.csv`データセットには、パリ、アントワープ、ロンドンの測定局*FR04014*、*BETR801*、*London Westminster*のPM<sub>2.5</sub>の値が入っています。

[元データ](https://github.com/pandas-dev/pandas/tree/main/doc/data/air_quality_pm25_long.csv)

</details>

@@3@@

## オブジェクトの連結 {#concatenating-objects}

![2つの表を縦に連結する](./img/08_concat_row.svg)

> 構造のよく似た2つの表、NO<sub>2</sub>とPM<sub>2.5</sub>の測定値を、1つの表にまとめたい。

@@4@@

[[concat()]]関数は、軸の1つに沿って（行方向または列方向に）、複数の表を連結します。

デフォルトでは軸0に沿って連結するので、結果の表は、入力した表の行をまとめたものになります。元の表と連結した表の形状を調べて、確かめてみましょう。

@@5@@

結果の表は、3178 = 1110 + 2068行です。

:::note

**axis**引数は、**軸に沿って**適用できるpandasの多くのメソッドに出てきます。`DataFrame`には2つの軸があります。1つ目は行をまたいで縦に下る方向（軸0）、2つ目は列をまたいで横に進む方向（軸1）です。連結や要約統計量などのほとんどの操作は、デフォルトでは行をまたぐ方向（軸0）ですが、列をまたぐ方向にも適用できます。

:::

日時の情報で表を並べ替えると、2つの表が組み合わされたことがわかります。`parameter`列が、元の表を示しています（表`air_quality_no2`なら`no2`、表`air_quality_pm25`なら`pm25`）。

@@6@@

この例では、データに`parameter`列があるので、元の表を識別できます。しかし、いつもそうとは限りません。`concat`関数では、`keys`引数を使って、（階層的な）行インデックスを追加できます。例を示します。

@@7@@

:::note

複数の行インデックスや列インデックスを同時に使えることは、これまでのチュートリアルでは触れていませんでした。*階層的インデックス*（*MultiIndex*）は、より高次元のデータを分析するための、pandasの高度で強力な機能です。

MultiIndexは、このpandas入門の範囲外です。ここでは、`reset_index`関数を使うと、インデックスの任意のレベルを列に変換できることを覚えておいてください。例：`air_quality.reset_index(level=0)`

:::

:::info[ユーザーガイド]

MultiIndexの世界に踏み込みたい場合は、[高度なインデックス指定](doc:user_guide/advanced.html#advanced)の節を参照してください。

:::

:::info[ユーザーガイド]

表の連結（行方向と列方向）のそのほかのオプションや、ほかの軸のインデックスの扱い（和集合か共通部分か）を`concat`で指定する方法は、[オブジェクトの連結](doc:user_guide/merging.html#merging-concat)の節を参照してください。

:::

## 共通の識別子を使って表を結合する {#join-tables-using-a-common-identifier}

![左の表の行に、右の表の一致する行の列を加える](./img/08_merge_left.svg)

> 測定局のメタデータの表にある測定局の座標を、測定値の表の対応する行に追加したい。

:::warning

大気質の測定局の座標は、データファイル`air_quality_stations.csv`に保存されています。[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使ってダウンロードしたものです。

:::

@@8@@

:::note

この例で使う測定局（FR04014、BETR801、London Westminster）は、メタデータの表に載っている中の3つにすぎません。この3つの座標だけを、測定値の表`air_quality`の対応する行に追加します。

:::

@@9@@

@@10@@

[[merge()]]関数を使うと、`air_quality`表の各行に、`stations_coord`表の対応する座標が追加されます。2つの表に共通する`location`列を、情報を組み合わせるためのキーとして使います。`left`結合を選んだので、（左の）`air_quality`表にある測定局、つまりFR04014、BETR801、London Westminsterだけが結果の表に残ります。`merge`関数は、データベースの操作に似た複数の結合方法に対応しています。

:::note[訳注]

原文では表の名前が`air_quality_stations_coord`となっていますが、コードに合わせて`stations_coord`としました。

:::

> 測定項目のメタデータの表にある、項目の正式な説明と名前を、測定値の表に追加したい。

:::warning

大気質の測定項目のメタデータは、データファイル`air_quality_parameters.csv`に保存されています。[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使ってダウンロードしたものです。

:::

@@11@@

@@12@@

前の例と違い、共通の列名がありません。しかし、`air_quality`表の`parameter`列と、`air_quality_parameters`表の`id`列は、どちらも測定した変数を共通の形式で表しています。ここでは、2つの表をつなぐために、`on`だけでなく`left_on`と`right_on`引数を使っています。

:::info[ユーザーガイド]

pandasは、内部結合、外部結合、右結合にも対応しています。表の結合について詳しくは、[データベース形式の表の結合](doc:user_guide/merging.html#merging-join)の節を参照してください。[SQLとの比較](doc:getting_started/comparison/comparison_with_sql.html#compare-with-sql-join)のページもあります。

:::

:::tip[覚えておくこと]

- `concat`関数を使うと、複数の表を列方向にも行方向にも連結できる
- データベースのように表を結合するには、`merge`関数を使う

:::

:::info[ユーザーガイド]

[データ表を結合するさまざまな機能](doc:user_guide/merging.html#merging)について、詳しい説明があります。

:::
