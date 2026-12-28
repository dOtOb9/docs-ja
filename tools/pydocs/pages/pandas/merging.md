# マージ、結合、連結、比較

pandasには、[[Series]]や[[DataFrame]]を組み合わせたり比較したりする、さまざまなメソッドがあります。

- [[concat()]]：複数の[[Series]]や[[DataFrame]]オブジェクトを、共通のインデックスまたは列に沿ってまとめる
- [[DataFrame.join()]]：複数の[[DataFrame]]オブジェクトを列に沿ってまとめる
- [[DataFrame.combine_first()]]：欠損値を、同じ位置にある欠損でない値で更新する
- [[merge()]]：2つの[[Series]]または[[DataFrame]]オブジェクトを、SQL形式の結合でまとめる
- [[merge_ordered()]]：2つの[[Series]]または[[DataFrame]]オブジェクトを、順序のある軸に沿ってまとめる
- [[merge_asof()]]：2つの[[Series]]または[[DataFrame]]オブジェクトを、完全に一致するキーではなく近いキーでまとめる
- [[Series.compare()]]と[[DataFrame.compare()]]：2つの[[Series]]または[[DataFrame]]オブジェクトの値の違いを示す

## `concat()` {#concat}

[[concat()]]関数は、任意の数の[[Series]]や[[DataFrame]]オブジェクトを、軸に沿って連結します。同時に、ほかの軸のインデックスに対して、集合演算（和集合または共通部分）を行うこともできます。`numpy.concatenate`と同じように、[[concat()]]は、同じ型のオブジェクトのリストまたは辞書を受け取って連結します。

@@1@@

:::note

[[concat()]]はデータの完全なコピーを作るので、[[concat()]]を繰り返し使うと、不要なコピーが作られることがあります。[[concat()]]を使う前に、すべての[[DataFrame]]や[[Series]]オブジェクトをリストに集めてください。

@@2@@

:::

:::note

軸に名前のある[[DataFrame]]を連結するとき、pandasは可能な限り、インデックスや列の名前を保とうとします。すべての入力に共通の名前がある場合は、その名前が結果に付きます。入力の名前がすべて一致するとは限らない場合、結果には名前が付きません。[[MultiIndex]]でも同じですが、この処理はレベルごとに別々に適用されます。

:::

### 結果の軸の結合方法 {#joining-logic-of-the-resulting-axis}

`join`キーワードは、最初の[[DataFrame]]に存在しない軸の値をどう扱うかを指定します。

`join='outer'`は、すべての軸の値の和集合を取ります。

@@3@@

`join='inner'`は、軸の値の共通部分を取ります。

@@4@@

元の[[DataFrame]]の*インデックスそのもの*を使って、実質的に「左」結合を行うには、結果を再インデックスします。

@@5@@

### 連結する軸のインデックスを無視する {#ignoring-indexes-on-the-concatenation-axis}

意味のあるインデックスを持たない[[DataFrame]]オブジェクトでは、`ignore_index`を使うと、重複するインデックスが無視されます。

@@6@@

### `Series`と`DataFrame`を一緒に連結する {#concatenating-series-and-dataframe-together}

[[Series]]と[[DataFrame]]オブジェクトを混ぜて連結できます。[[Series]]は、[[Series]]の名前を列名とする[[DataFrame]]に変換されます。

@@7@@

名前のない[[Series]]には、連番が付きます。

@@8@@

`ignore_index=True`を指定すると、名前はすべて取り除かれます。

@@9@@

### 結果の`keys` {#resulting-keys}

`keys`引数は、結果のインデックスまたは列に軸のレベルをもう1つ追加し（[[MultiIndex]]を作り）、元の各[[DataFrame]]に特定のキーを対応付けます。

@@10@@

既存の[[Series]]から新しい[[DataFrame]]を作るときは、`keys`引数で列名を上書きできます。

@@11@@

[[concat()]]には辞書も渡せます。その場合、ほかの`keys`引数を指定しない限り、辞書のキーが`keys`引数として使われます。

@@12@@

@@13@@

作られた[[MultiIndex]]のレベルは、渡したキーと、元の各[[DataFrame]]のインデックスから作られます。

@@14@@

`levels`引数を使うと、`keys`に対応する結果のレベルを指定できます。

@@15@@

@@16@@

### `DataFrame`に行を追加する {#appending-rows-to-a-dataframe}

[[Series]]を1つの行として[[DataFrame]]に追加したい場合は、その行を[[DataFrame]]に変換して[[concat()]]を使います。

@@17@@

## `merge()` {#merge}

[[merge()]]は、SQLなどのリレーショナルデータベースに似た結合操作を行います。SQLには慣れているがpandasは初めてという場合は、[SQLとの比較](doc:getting_started/comparison/comparison_with_sql.html#compare-with-sql-join)を参照してください。

### マージの種類 {#merge-types}

[[merge()]]は、SQL形式の一般的な結合操作を実装しています。

- **1対1**：2つの[[DataFrame]]オブジェクトを、重複しない値を持つインデックスで結合する
- **多対1**：重複のないインデックスを、別の[[DataFrame]]の1つ以上の列に結合する
- **多対多**：列どうしを結合する

:::note

列どうしを結合するとき（多対多の結合になりえます）、渡した[[DataFrame]]オブジェクトのインデックスは**すべて捨てられます**。

:::

**多対多**の結合では、キーの組み合わせが両方の表に2回以上現れる場合、[[DataFrame]]は、対応するデータの**直積**になります。

@@18@@

[[merge()]]の`how`引数は、結果の表にどのキーを含めるかを指定します。キーの組み合わせが左右どちらかの表に**現れない**場合、結合した表の値は`NA`になります。`how`のオプションと、対応するSQLの名前をまとめます。

| マージの方法 | SQLの結合の名前 | 説明 |
| --- | --- | --- |
| `left` | `LEFT OUTER JOIN` | 左のフレームのキーだけを使う |
| `right` | `RIGHT OUTER JOIN` | 右のフレームのキーだけを使う |
| `outer` | `FULL OUTER JOIN` | 両方のフレームのキーの和集合を使う |
| `inner` | `INNER JOIN` | 両方のフレームのキーの共通部分を使う |
| `cross` | `CROSS JOIN` | 両方のフレームの行の直積を作る |

@@19@@

@@20@@

@@21@@

@@22@@

@@23@@

[[MultiIndex]]の名前が[[DataFrame]]の列に対応していれば、[[MultiIndex]]を持つ[[Series]]と[[DataFrame]]をマージできます。マージする前に、[[Series.reset_index()]]で[[Series]]を[[DataFrame]]に変換することもできます。

@@24@@

[[DataFrame]]に重複する結合キーがある場合の外部結合は、次のようになります。

@@25@@

:::warning

重複するキーでマージすると、結果の次元が大幅に増え、メモリが不足することがあります。

:::

### マージキーの一意性 {#merge-key-uniqueness}

`validate`引数は、マージキーが一意かどうかを調べます。キーの一意性はマージ操作の前に調べられるので、メモリ不足や予期しないキーの重複を防げます。

@@26@@

右の[[DataFrame]]に重複があることはわかっていて、左の[[DataFrame]]に重複がないことを確かめたい場合は、代わりに`validate='one_to_many'`引数を使えます。この場合、例外は送出されません。

@@27@@

### マージ結果の由来を示す列 {#merge-result-indicator}

[[merge()]]には`indicator`引数があります。`True`にすると、`_merge`というカテゴリカル型の列が出力オブジェクトに追加されます。値は次のとおりです。

| 観測の由来 | `_merge`の値 |
| --- | --- |
| マージキーが`'left'`のフレームだけにある | `left_only` |
| マージキーが`'right'`のフレームだけにある | `right_only` |
| マージキーが両方のフレームにある | `both` |

@@28@@

`indicator`に文字列を渡すと、その値が列の名前になります。

@@29@@

### 重複する値の列 {#overlapping-value-columns}

マージの`suffixes`引数には、文字列のタプルまたはリストを渡します。入力の[[DataFrame]]の間で重複する列名に付け加えられ、結果の列を区別できます。

@@30@@

@@31@@

## `DataFrame.join()` {#dataframe-join}

[[DataFrame.join()]]は、（インデックスが異なるかもしれない）複数の[[DataFrame]]の列を、1つの[[DataFrame]]にまとめます。

@@32@@

@@33@@

@@34@@

[[DataFrame.join()]]には、省略可能な`on`引数があります。渡した[[DataFrame]]を整列させる列名を、1つまたは複数指定できます。

@@35@@

@@36@@

複数のキーで結合するには、渡す[[DataFrame]]が[[MultiIndex]]を持っている必要があります。

@@37@@

[[DataFrame.join()]]のデフォルトは左結合で、呼び出し元の[[DataFrame]]にあるキーだけを使います。ほかの結合の種類は、`how`で指定できます。

@@38@@

### 単一のインデックスをMultiIndexに結合する {#joining-a-single-index-to-a-multiindex}

[[Index]]を持つ[[DataFrame]]を、[[MultiIndex]]を持つ[[DataFrame]]に、レベルで結合できます。[[Index]]の`name`が、[[MultiIndex]]のレベルの名前と対応付けられます。

@@39@@

### 2つの`MultiIndex`で結合する {#joining-with-two-multiindex}

引数に渡す側の[[MultiIndex]]は、結合にすべて使われ、かつ左側のインデックスの部分集合でなければなりません。

@@40@@

@@41@@

### 列とインデックスのレベルの組み合わせでマージする {#merging-on-a-combination-of-columns-and-index-levels}

`on`、`left_on`、`right_on`引数に渡す文字列は、列名とインデックスのレベル名のどちらでもかまいません。これにより、インデックスをリセットせずに、インデックスのレベルと列の組み合わせで[[DataFrame]]をマージできます。

@@42@@

:::note

両方の引数のインデックスのレベルに一致する文字列で[[DataFrame]]を結合すると、そのインデックスのレベルは、結果の[[DataFrame]]でもインデックスのレベルとして保たれます。

:::

:::note

[[MultiIndex]]の一部のレベルだけを使って[[DataFrame]]を結合すると、残りのレベルは結果から取り除かれます。それらのレベルを残すには、結合する前に、そのレベル名に対して[[DataFrame.reset_index()]]を使い、レベルを列に移します。

:::

### 複数の`DataFrame`を結合する {#joining-multiple-dataframe}

[[DataFrame.join()|join()]]には、[[DataFrame]]のリストやタプルも渡せます。それらはインデックスで結合されます。

@@43@@

### `DataFrame.combine_first()` {#dataframe-combine-first}

[[DataFrame.combine_first()]]は、[[DataFrame]]の欠損値を、別の[[DataFrame]]の対応する位置にある欠損でない値で更新します。

@@44@@

## `merge_ordered()` {#merge-ordered}

[[merge_ordered()]]は、数値や時系列などの順序のあるデータをまとめます。`fill_method`で欠損データを埋めることもできます。

@@45@@

## `merge_asof()` {#merge-asof}

[[merge_asof()]]は、順序付きの左結合に似ていますが、等しいキーではなく最も近いキーで対応付けます。`left`の[[DataFrame]]の各行について、`right`の[[DataFrame]]から、`on`のキーが左のキー以下である最後の行が選択されます。どちらの[[DataFrame]]も、キーで並べ替えられていなければなりません。

[[merge_asof()]]では、`on`のキーを最も近いもので対応付けるのに加えて、`by`のキーを一致させ、グループごとにマージすることもできます。

@@46@@

気配値（quote）の時刻と約定（trade）の時刻の差が`2ms`以内のものを[[merge_asof()]]でまとめます。

@@47@@

気配値の時刻と約定の時刻の差が`10ms`以内のものをまとめ、時刻が完全に一致するものは除外します。（気配値の）完全な一致は除外しても、それより前の気配値は、その時点まで**引き継がれる**ことに注意してください。

@@48@@

## `compare()` {#compare}

[[Series.compare()]]メソッドと[[DataFrame.compare()]]メソッドを使うと、それぞれ2つの[[Series]]または[[DataFrame]]を比較し、違いをまとめられます。

@@49@@

デフォルトでは、対応する2つの値が等しい場合、`NaN`と表示されます。さらに、行全体または列全体の値がすべて等しい場合、その行や列は結果から省かれます。残りの違いは、列に並べられます。

違いを行に積み重ねます。

@@50@@

`keep_shape=True`で、元の行と列をすべて残します。

@@51@@

等しい場合も含めて、元の値をすべて残します。

@@52@@
