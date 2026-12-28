# 表の形を変える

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

<details>
<summary>このチュートリアルで使うデータ：大気質のデータ</summary>

NO<sub>2</sub>と、2.5マイクロメートル未満の粒子状物質についての大気質データを使います。[OpenAQ](https://openaq.org)が公開しているもので、[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使って取得しました。`air_quality_long.csv`データセットには、パリ、アントワープ、ロンドンの測定局*FR04014*、*BETR801*、*London Westminster*のNO<sub>2</sub>とPM<sub>2.5</sub>の値が入っています。

大気質データセットには次の列があります。

- city：センサーがある都市。Paris、Antwerp、Londonのどれか
- country：センサーがある国。FR、BE、GBのどれか
- location：センサーのID。*FR04014*、*BETR801*、*London Westminster*のどれか
- parameter：センサーが測定する項目。NO<sub>2</sub>または粒子状物質
- value：測定値
- unit：測定項目の単位。ここでは「µg/m³」

`DataFrame`のインデックスは`datetime`、つまり測定の日時です。

:::note

大気質データは、いわゆる*縦長形式*（long format）で表されています。観測ごとに別々の行、変数ごとに別々の列になっています。縦長形式は、[整然データ（tidy data）](https://www.jstatsoft.org/article/view/v059i10)としても知られています。

:::

[元データ](https://github.com/pandas-dev/pandas/tree/main/doc/data/air_quality_long.csv)

</details>

@@3@@

## 表の行を並べ替える {#sort-table-rows}

> タイタニック号のデータを、乗客の年齢の順に並べ替えたい。

@@4@@

> タイタニック号のデータを、客室等級と年齢の降順に並べ替えたい。

@@5@@

[[DataFrame.sort_values()]]を使うと、指定した列をもとに表の行が並べ替えられます。インデックスも行の順序に従います。

:::info[ユーザーガイド]

表の並べ替えについて詳しくは、[データの並べ替え](doc:user_guide/basics.html#basics-sorting)の節を参照してください。

:::

## 縦長形式から横長形式へ {#long-to-wide-table-format}

大気質データセットの小さな一部を使いましょう。NO<sub>2</sub>のデータだけに絞り、各測定局の最初の2つの測定値（各グループの先頭）だけを使います。このデータを`no2_subset`と呼びます。

@@6@@

@@7@@

![縦長の表を、列の値ごとに横に並べた表に変える](./img/07_pivot.svg)

> 3つの測定局の値を、別々の列として横に並べたい。

@@8@@

[[pivot()]]関数は、データの形を変えるだけです。インデックスと列の組み合わせごとに、値が1つだけ必要です。

pandasは標準で複数の列をグラフにできるので（[グラフ作成のチュートリアル](doc:getting_started/intro_tutorials/04_plotting.html)を参照）、*縦長*から*横長*の表に変換すると、異なる時系列を同時に描けます。

@@9@@

@@10@@

:::note

`index`引数を指定しないと、既存のインデックス（行ラベル）が使われます。

:::

:::info[ユーザーガイド]

[[DataFrame.pivot()|pivot()]]について詳しくは、[DataFrameオブジェクトのピボット](doc:user_guide/reshaping.html#reshaping-reshaping)の節を参照してください。

:::

## ピボットテーブル {#pivot-table}

![複数の値を集約しながら表の形を変える](./img/07_pivot_table.svg)

> 各測定局のNO<sub>2</sub>とPM<sub>2.5</sub>の平均濃度を、表の形で見たい。

@@11@@

[[DataFrame.pivot()|pivot()]]では、データの並べ方が変わるだけです。複数の値を集約する必要がある場合（ここでは異なる時刻の値）は、[[DataFrame.pivot_table()|pivot_table()]]を使い、値をまとめる集約関数（平均など）を渡します。

ピボットテーブルは、表計算ソフトでよく知られた考え方です。変数ごとの行や列の小計が必要な場合は、`margins`引数を`True`に設定します。

@@12@@

:::info[ユーザーガイド]

[[DataFrame.pivot_table()|pivot_table()]]について詳しくは、[ピボットテーブル](doc:user_guide/reshaping.html#reshaping-pivot)の節を参照してください。

:::

:::note

[[DataFrame.pivot_table()|pivot_table()]]は、実は[[DataFrame.groupby()|groupby()]]と直接つながっています。`parameter`と`location`の両方でグループ化すると、同じ結果が得られます。

@@13@@

:::

## 横長形式から縦長形式へ {#wide-to-long-format}

前の節で作った横長形式の表から始め、[[DataFrame.reset_index()|reset_index()]]で`DataFrame`に新しいインデックスを追加します。

@@14@@

![横に並んだ列を、1つの値の列にまとめる](./img/07_melt.svg)

> 大気質のNO<sub>2</sub>の測定値を、すべて1つの列に集めたい（縦長形式）。

@@15@@

`DataFrame`の[[melt()|pandas.melt()]]メソッドは、データ表を横長形式から縦長形式に変換します。列の見出しは、新しく作られる列の中の変数名になります。

これは、[[melt()|pandas.melt()]]を使う短い書き方です。このメソッドは、`id_vars`に指定*していない*すべての列を、列見出しの名前の列と、値そのものの列の2つに*まとめます*（melt）。値の列の名前は、デフォルトで`value`になります。

[[melt()|pandas.melt()]]に渡す引数は、もっと詳しく指定できます。

@@16@@

追加した引数の働きは次のとおりです。

- `value_vars`は、どの列をまとめるかを指定する
- `value_name`は、値の列の名前を、デフォルトの`value`の代わりに指定する
- `var_name`は、列見出しの名前を集めた列の名前を指定する。指定しないと、インデックスの名前か、デフォルトの`variable`になる

つまり、引数`value_name`と`var_name`は、作られる2つの列にユーザーが付ける名前にすぎません。まとめる列は、`id_vars`と`value_vars`で決まります。

:::info[ユーザーガイド]

[[melt()|pandas.melt()]]による横長形式から縦長形式への変換は、[meltによる形状の変更](doc:user_guide/reshaping.html#reshaping-melt)の節で説明しています。

:::

:::tip[覚えておくこと]

- 1つ以上の列による並べ替えには、`sort_values`を使う
- `pivot`関数はデータの構造を変えるだけで、`pivot_table`は集約もできる
- `pivot`（縦長から横長へ）の逆は、`melt`（横長から縦長へ）である

:::

:::info[ユーザーガイド]

全体像は、[形状の変更とピボット](doc:user_guide/reshaping.html#reshaping)のページにあります。

:::
