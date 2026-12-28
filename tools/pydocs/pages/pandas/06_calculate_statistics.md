# 要約統計量を計算する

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

@@2@@

## 統計量の集約 {#aggregating-statistics}

![1つの列を1つの値に集約する](./img/06_aggregate.svg)

> タイタニック号の乗客の平均年齢は？

@@3@@

さまざまな統計量があり、数値データの列に適用できます。一般に、操作では欠損データが除外され、デフォルトでは行方向に計算されます。

![複数の列をそれぞれ1つの値に集約する](./img/06_reduction.svg)

> タイタニック号の乗客の年齢と運賃の中央値は？

@@4@@

`DataFrame`の複数の列に適用した統計量は、数値の列ごとに計算されます（2つの列を選択すると`DataFrame`が返ります。[データの選択のチュートリアル](doc:getting_started/intro_tutorials/03_subset_data.html)を参照してください）。

複数の列について、集約した統計量を同時に計算できます。[最初のチュートリアル](doc:getting_started/intro_tutorials/01_table_oriented.html)の`describe`関数を覚えていますか？

@@5@@

定義済みの統計量の代わりに、[[DataFrame.agg()]]メソッドを使って、列ごとに集約する統計量の組み合わせを指定できます。

@@6@@

:::info[ユーザーガイド]

記述統計について詳しくは、[記述統計](doc:user_guide/basics.html#basics-stats)の節を参照してください。

:::

## カテゴリーごとにグループ化した統計量の集約 {#aggregating-statistics-grouped-by-category}

![グループごとに集約する](./img/06_groupby.svg)

> タイタニック号の男性と女性の乗客の平均年齢は、それぞれいくつか？

@@7@@

知りたいのは性別ごとの平均年齢なので、まず`titanic[["Sex", "Age"]]`で2つの列を選択しています。次に、`Sex`列に[[DataFrame.groupby()|groupby()]]メソッドを適用して、カテゴリーごとにグループを作ります。*性別ごとの*平均年齢が計算されて返ります。

*列のカテゴリーごとに*（`Sex`列のmaleとfemaleなど）、統計量（平均年齢など）を計算するのはよくある処理です。この種の操作には`groupby`メソッドを使います。これは、より一般的な「分割-適用-結合」（split-apply-combine）のパターンに当てはまります。

- データをグループに**分割**する
- 各グループに独立して関数を**適用**する
- 結果を1つのデータ構造に**結合**する

pandasでは普通、適用と結合の段階はまとめて行われます。

前の例では、最初に2つの列を明示的に選択しました。選択しない場合は、`numeric_only=True`を渡すと、数値の列すべてに`mean`メソッドが適用されます。

@@8@@

`Pclass`の平均値を求めても、あまり意味はありません。性別ごとの平均年齢だけが必要なら、グループ化したデータでも、いつものように角括弧`[]`で列を選択できます。

@@9@@

![グループ化した後で列を選択して集約する](./img/06_groupby_select_detail.svg)

:::note

`Pclass`列は数値データですが、実際には「1」「2」「3」というラベルの3つのカテゴリー（因子）を表しています。これらの統計量を計算しても、あまり意味はありません。そのため、pandasには、この種のデータを扱う`Categorical`データ型があります。詳しくは、ユーザーガイドの[カテゴリカルデータ](doc:user_guide/categorical.html#categorical)の節を参照してください。

:::

> 性別と客室等級の組み合わせごとの、平均運賃は？

@@10@@

複数の列で同時にグループ化できます。[[DataFrame.groupby()|groupby()]]メソッドに、列名をリストで渡します。

:::info[ユーザーガイド]

分割-適用-結合の方法については、[groupby操作](doc:user_guide/groupby.html#groupby)の節で詳しく説明しています。

:::

## カテゴリーごとのレコード数を数える {#count-number-of-records-by-category}

![カテゴリーごとに件数を数える](./img/06_valuecounts.svg)

> 各客室等級の乗客の数は？

@@11@@

[[Series.value_counts()|value_counts()]]メソッドは、列のカテゴリーごとのレコード数を数えます。

この関数は短縮形で、実際には、groupby操作と各グループのレコード数の計算を組み合わせたものです。

@@12@@

:::note

`groupby`と組み合わせて、`size`と`count`のどちらも使えます。`size`は`NaN`の値を含めて単純に行の数（表の大きさ）を返すのに対し、`count`は欠損値を除外します。`value_counts`メソッドでは、`dropna`引数で`NaN`の値を含めるか除外するかを指定します。

:::

:::info[ユーザーガイド]

`value_counts`については独立した節があります。[離散化](doc:user_guide/basics.html#basics-discretization)のページを参照してください。

:::

:::tip[覚えておくこと]

- 集約した統計量は、列全体や行全体に対して計算できる
- `groupby`を使うと、*分割-適用-結合*のパターンを使える
- `value_counts`は、変数のカテゴリーごとのエントリ数を数える便利な短縮形である

:::

:::info[ユーザーガイド]

分割-適用-結合の方法については、[groupby操作](doc:user_guide/groupby.html#groupby)のページで詳しく説明しています。

:::
