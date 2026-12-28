# `DataFrame`の一部を選択する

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

## `DataFrame`から特定の列を選択する {#how-do-i-select-specific-columns-from-a-dataframe}

![表から一部の列を選ぶ](./img/03_subset_columns.svg)

> タイタニック号の乗客の年齢を知りたい。

@@3@@

1つの列を選択するには、角括弧`[]`の中に目的の列名を書きます。

詳しい説明は[Pythonとpandasの角括弧](https://python-public-policy.afeld.me/en/columbia/brackets.html)（英語）を参照してください。

[[DataFrame]]の各列は[[Series]]です。1つの列を選択すると、返されるオブジェクトはpandasの[[Series]]になります。出力の型を調べて確かめられます。

@@4@@

出力の`shape`も見てみましょう。

@@5@@

[[DataFrame.shape]]は、pandasの`Series`と`DataFrame`の属性で（[読み書きのチュートリアル](doc:getting_started/intro_tutorials/02_read_write.html)で説明したように、属性には丸括弧を付けません）、行と列の数`(nrows, ncolumns)`が入っています。pandasのSeriesは1次元なので、行の数だけが返ります。

> タイタニック号の乗客の年齢と性別を知りたい。

@@6@@

複数の列を選択するには、選択用の角括弧`[]`の中に列名のリストを書きます。

:::note

内側の角括弧は列名の[Pythonのリスト](https://docs.python.org/ja/3/tutorial/datastructures.html#tut-morelists)を定義し、外側の角括弧は、前の例で見たようにpandasの`DataFrame`からデータを選択します。

:::

返されるデータ型は、pandasのDataFrameです。

@@7@@

@@8@@

選択の結果、891行2列の`DataFrame`が返りました。`DataFrame`は、行と列の両方の次元を持つ2次元のデータ構造です。

:::info[ユーザーガイド]

インデックス指定の基本は、[データのインデックス指定と選択](doc:user_guide/indexing.html#indexing-basics)の節を参照してください。

:::

## `DataFrame`から特定の行を絞り込む {#how-do-i-filter-specific-rows-from-a-dataframe}

![表から一部の行を選ぶ](./img/03_subset_rows.svg)

> 35歳より年上の乗客を知りたい。

@@9@@

条件式をもとに行を選択するには、選択用の角括弧`[]`の中に条件を書きます。

角括弧の中の条件`titanic["Age"] > 35`は、`Age`列の値が35より大きい行を調べます。

@@10@@

条件式の出力（`>`のほか、`==`、`!=`、`<`、`<=`なども使えます）は、元の`DataFrame`と同じ行数の、ブール値（`True`または`False`）からなるpandasの`Series`です。このようなブール値の`Series`を選択用の角括弧`[]`の中に入れると、`DataFrame`を絞り込めます。値が`True`の行だけが選択されます。

元のタイタニック号の`DataFrame`は891行であることがわかっています。結果の`DataFrame`である`above_35`の`shape`属性を調べて、条件を満たす行の数を見てみましょう。

@@11@@

> タイタニック号の客室等級が2等と3等の乗客を知りたい。

@@12@@

条件式と同じように、条件関数[[Series.isin()|isin()]]は、値が指定したリストに含まれる行に対して`True`を返します。このような関数で行を絞り込むには、選択用の角括弧`[]`の中で条件関数を使います。ここでは、角括弧の中の条件`titanic["Pclass"].isin([2, 3])`が、`Pclass`列が2か3の行を調べます。

上の例は、等級が2の行と3の行を絞り込む2つの条件を、`|`（または）演算子で組み合わせるのと同じです。

@@13@@

:::note

複数の条件文を組み合わせるときは、それぞれの条件を丸括弧`()`で囲む必要があります。また、`or`と`and`は使えません。代わりに、`or`の演算子`|`と`and`の演算子`&`を使います。

:::

:::info[ユーザーガイド]

[ブールインデックス](doc:user_guide/indexing.html#indexing-boolean)と[isin関数](doc:user_guide/indexing.html#indexing-basics-indexing-isin)の節を参照してください。

:::

> 年齢がわかっている乗客のデータを扱いたい。

@@14@@

条件関数[[Series.notna()|notna()]]は、値が`Null`でない行に対して`True`を返します。そのため、選択用の角括弧`[]`と組み合わせて、データ表を絞り込めます。

最初の5行の値は同じなので、何が変わったのかと思うかもしれません。確かめる方法の1つは、形状が変わったかどうかを調べることです。

@@15@@

:::info[ユーザーガイド]

欠損値専用の関数については、[欠損データの扱い](doc:user_guide/missing_data.html#missing-data)の節を参照してください。

:::

## `DataFrame`から特定の行と列を選択する {#how-do-i-select-specific-rows-and-columns-from-a-dataframe}

![表から一部の行と列を同時に選ぶ](./img/03_subset_columns_rows.svg)

> 35歳より年上の乗客の名前を知りたい。

@@16@@

この例では、行と列の両方を一度に絞り込んでいるので、選択用の角括弧`[]`だけでは足りません。角括弧`[]`の前に`loc`または`iloc`演算子が必要です。`loc`や`iloc`を使うときは、カンマの前に必要な行を、カンマの後に選択する列を書きます。

列名、行ラベル、条件式を使う場合は、選択用の角括弧`[]`の前に`loc`演算子を書きます。カンマの前にも後にも、1つのラベル、ラベルのリスト、ラベルのスライス、条件式、コロンを使えます。コロンは、すべての行または列を選択することを表します。

> 10行目から25行目までと、3列目から5列目までを見たい。

@@17@@

ここでも、行と列の両方を一度に絞り込んでいるので、選択用の角括弧`[]`だけでは足りません。表の中の位置をもとに特定の行や列を選びたい場合は、選択用の角括弧`[]`の前に`iloc`演算子を書きます。

`loc`や`iloc`で特定の行や列を選択すると、選択したデータに新しい値を代入できます。たとえば、4列目の最初の3つの要素に`anonymous`という名前を代入するには、次のようにします。

@@18@@

:::info[ユーザーガイド]

`loc`と`iloc`の使い方について詳しくは、[インデックス指定の方法の選択](doc:user_guide/indexing.html#indexing-choice)の節を参照してください。

:::

:::tip[覚えておくこと]

- データの一部を選択するときは、角括弧`[]`を使う
- 角括弧の中には、1つの列または行のラベル、列または行のラベルのリスト、ラベルのスライス、条件式、コロンを書ける
- ラベル（行や列の名前）で選択するときは`loc`を使う
- 位置（表の中の位置）で選択するときは`iloc`を使う
- `loc`や`iloc`で選択した部分に、新しい値を代入できる

:::

:::info[ユーザーガイド]

インデックス指定の全体像は、[データのインデックス指定と選択](doc:user_guide/indexing.html#indexing)にあります。

:::
