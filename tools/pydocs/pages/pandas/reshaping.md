# 形状の変更とピボットテーブル

pandasには、[[Series]]や[[DataFrame]]を操作してデータの表現を変え、その後のデータ処理や要約に使えるようにするメソッドがあります。

- [[pivot()]]と[[pivot_table()]]：1つ以上の離散的なカテゴリーの中で、重複しない値をグループ化する
- [[DataFrame.stack()|stack()]]と[[DataFrame.unstack()|unstack()]]：それぞれ、列または行のレベルを反対側の軸へ移す
- [[melt()]]と[[wide_to_long()]]：横長の[[DataFrame]]を縦長の形式に変える
- [[get_dummies()]]と[[from_dummies()]]：指示変数との相互変換を行う
- [[Series.explode()|explode()]]：リストのような値の列を、個々の行に変換する
- [[crosstab()]]：複数の1次元の因子の配列のクロス集計を計算する
- [[cut()]]：連続変数を離散的なカテゴリカルの値に変換する
- [[factorize()]]：1次元の変数を整数のラベルに符号化する

## `pivot()`と`pivot_table()` {#pivot-and-pivot-table}

![pivotの図。foo、bar、baz、zooの列を持つ縦長の表で、fooを行、barを列、bazを値に指定し、one・twoを行、A・B・Cを列とする表に変える](./img/reshaping_pivot.png)

### `pivot()` {#pivot}

データは、いわゆる「積み重ねた（stacked）」形式や「レコード」形式で保存されていることがよくあります。「レコード」形式、つまり「横長（wide）」の形式では、普通は対象ごとに1行になります。「積み重ねた」形式、つまり「縦長（long）」の形式では、該当する場合、対象ごとに複数の行があります。

@@1@@

重複しない変数のそれぞれに時系列の操作を行うには、重複しない変数を`columns`とし、日付の`index`で個々の観測を識別する表現のほうが適しています。データをこの形に変えるには、[[DataFrame.pivot()]]メソッドを使います（トップレベルの関数[[pivot()]]としても実装されています）。

@@2@@

`values`引数を省略し、入力の[[DataFrame]]に、[[DataFrame.pivot()|pivot()]]の列やインデックスの入力として使われない値の列が2つ以上ある場合、結果の「ピボットした」[[DataFrame]]は[階層的な列](doc:user_guide/advanced.html#advanced-hierarchical)を持ちます。その最上位のレベルは、対応する値の列を示します。

@@3@@

ピボットした[[DataFrame]]から、部分集合を選択できます。

@@4@@

データの型がすべて同じ場合、これは元のデータのビューを返すことに注意してください。

:::note

[[pivot()]]が扱えるのは、`index`と`columns`で指定した行に重複がない場合だけです。データに重複が含まれる場合は、[[pivot_table()]]を使ってください。

:::

### `pivot_table()` {#pivot-table}

[[DataFrame.pivot()|pivot()]]はさまざまなデータ型に対する汎用のピボットを提供しますが、pandasには、数値データを集約しながらピボットする[[pivot_table()]]や[[DataFrame.pivot_table()|pivot_table()]]もあります。

[[pivot_table()]]関数を使うと、スプレッドシートのようなピボットテーブルを作れます。いくつかの高度な使い方は、[クックブック](doc:user_guide/cookbook.html#cookbook-pivot)を参照してください。

@@5@@

結果は、インデックスや列に[[MultiIndex]]を持つことがある[[DataFrame]]です。`values`の列名を指定しない場合、ピボットテーブルには、列の階層に追加されたレベルとして、すべてのデータが含まれます。

@@6@@

また、`index`キーワードと`columns`キーワードには[[Grouper]]を使えます。[[Grouper]]について詳しくは、[グループ化の仕様を使ったグループ化](doc:user_guide/groupby.html#groupby-specify)を参照してください。

@@7@@

#### 周辺合計の追加 {#adding-margins}

[[DataFrame.pivot_table()|pivot_table()]]に`margins=True`を渡すと、`All`というラベルの行と列が追加されます。行と列のカテゴリーにわたる、部分的なグループの集約が入ります。

@@8@@

さらに、[[DataFrame.stack()]]を呼び出すと、ピボットしたDataFrameをマルチレベルのインデックスを持つものとして表示できます。

@@9@@

## `stack()`と`unstack()` {#stack-and-unstack}

![stackの図。列AとBを持つdf2にstackを使うと、AとBがインデックスのいちばん内側のレベルに移り、値が1列に並ぶ](./img/reshaping_stack.png)

[[DataFrame.pivot()|pivot()]]メソッドと密接に関係するものに、[[Series]]と[[DataFrame]]で使える[[DataFrame.stack()|stack()]]メソッドと[[DataFrame.unstack()|unstack()]]メソッドがあります。これらは、[[MultiIndex]]オブジェクトと一緒に使うように作られています（[階層的インデックス](doc:user_guide/advanced.html#advanced-hierarchical)の節を参照してください）。

- [[DataFrame.stack()|stack()]]：（階層的なこともある）列ラベルのレベルを「ピボット」し、行ラベルのいちばん内側に新しいレベルを持つインデックスの[[DataFrame]]を返す
- [[DataFrame.unstack()|unstack()]]：（[[DataFrame.stack()|stack()]]の逆の操作）（階層的なこともある）行のインデックスのレベルを列の軸に「ピボット」し、列ラベルのいちばん内側に新しいレベルを持つ、形状を変えた[[DataFrame]]を作る

![unstackの図。stackedにunstackを使うと、インデックスのいちばん内側のレベルにあるAとBが列に移る](./img/reshaping_unstack.png)

@@10@@

[[DataFrame.stack()|stack()]]関数は、[[DataFrame]]の列のレベルを「圧縮」し、次のどちらかを作ります。

- 列が[[Index]]の場合は[[Series]]
- 列が[[MultiIndex]]の場合は[[DataFrame]]

列が[[MultiIndex]]の場合は、どのレベルを積み重ねるかを選べます。積み重ねたレベルは、[[MultiIndex]]の新しい最も低いレベルになります。

@@11@@

（`index`が[[MultiIndex]]の）「積み重ねた」[[DataFrame]]や[[Series]]では、[[DataFrame.stack()|stack()]]の逆の操作は[[DataFrame.unstack()|unstack()]]です。デフォルトでは、**最後のレベル**を元に戻します。

@@12@@

![unstack(1)の図。インデックスの2番目のレベルsecondのoneとtwoが列に移る](./img/reshaping_unstack_1.png)

インデックスに名前があれば、レベルの番号を指定する代わりに、レベルの名前を使えます。

@@13@@

![unstack(0)の図。インデックスの最初のレベルfirstのbarとbazが列に移る](./img/reshaping_unstack_0.png)

[[DataFrame.unstack()|unstack()]]メソッドは、対象のインデックスのレベルを暗黙に並べ替えますが、[[DataFrame.stack()|stack()]]は積み重ねた列のレベルの順序を保つことに注意してください。[[DataFrame.unstack()|unstack()]]が並べ替えを行うので、[[DataFrame.stack()|stack()]]を呼び出してから[[DataFrame.unstack()|unstack()]]を呼び出すと（またはその逆にすると）、元の[[DataFrame]]や[[Series]]を**並べ替えた**コピーになります。ここでの「並べ替え」は、[[MultiIndex.levels]]の順序に従います。一般的な[[MultiIndex]]では、これは値による並べ替えと一致します。

@@14@@

### 複数のレベル {#multiple-levels}

レベルのリストを渡して、一度に2つ以上のレベルを積み重ねたり、元に戻したりすることもできます。この場合の最終的な結果は、リストの各レベルを個別に処理したのと同じになります。

@@15@@

レベルのリストには、レベルの名前と番号のどちらかを入れられますが、混ぜることはできません。

@@16@@

### 欠損データ {#missing-data}

部分的なグループどうしでラベルの集まりが異なる場合、unstackによって欠損値が生じることがあります。デフォルトでは、欠損値は、そのデータ型の、埋めるためのデフォルト値に置き換えられます。

@@17@@

`fill_value`引数を使うと、欠損値を特定の値で埋められます。

@@18@@

## `melt()`と`wide_to_long()` {#melt-and-wide-to-long}

![meltの図。first、last、height、weightの列を持つ表で、heightとweightがvariable列とvalue列に展開され、縦長の表になる](./img/reshaping_melt.png)

トップレベルの[[melt()]]関数と、対応する[[DataFrame.melt()]]は、[[DataFrame]]の形状を変えるのに役立ちます。1つ以上の列を*識別変数*とし、そのほかの列をすべて*測定変数*とみなして行の軸へ「ピボット解除」し、識別変数でない2つの列「variable」と「value」だけを残す形式にします。これらの列の名前は、`var_name`引数と`value_name`引数で変えられます。

@@19@@

[[melt()]]を使ってDataFrameを変換すると、インデックスは無視されます。`ignore_index`引数を`False`（デフォルトは`True`）に設定すると、元のインデックスの値を残せます。ただし、`ignore_index=False`では、インデックスの値が重複します。

@@20@@

[[wide_to_long()]]は[[melt()]]に似ていますが、列の対応付けをより細かく指定できます。

@@21@@

## `get_dummies()`と`from_dummies()` {#get-dummies-and-from-dummies}

[[Series]]のカテゴリカル変数を「ダミー」または「指示変数」に変換するには、[[get_dummies()]]を使います。重複しない変数を列とし、各行にその変数があるかどうかを値で表す、新しい[[DataFrame]]が作られます。

@@22@@

`prefix`は、列名に接頭辞を付けます。結果を元の[[DataFrame]]とマージするときに役立ちます。

@@23@@

この関数は、[[cut()]]のような離散化の関数とよく一緒に使われます。

@@24@@

[[get_dummies()]]には[[DataFrame]]も渡せます。デフォルトでは、`object`型、`string`型、`categorical`型の列がダミー変数に符号化され、ほかの列は変わりません。

@@25@@

`columns`キーワードを指定すると、どんな型の列でも符号化されます。

@@26@@

[[Series]]の場合と同じように、`prefix`と`prefix_sep`に値を渡せます。デフォルトでは、列名が接頭辞として、`_`が接頭辞の区切り文字として使われます。`prefix`と`prefix_sep`は、次の3つの方法で指定できます。

- 文字列：符号化するすべての列で、`prefix`または`prefix_sep`に同じ値を使う
- リスト：符号化する列の数と同じ長さでなければならない
- 辞書：列名を接頭辞に対応付ける

@@27@@

結果を統計モデルに渡すときに多重共線性を避けるには、`drop_first=True`を指定します。

@@28@@

列に水準が1つしかない場合、結果からは省かれます。

@@29@@

`dtype`引数を使うと、値を別の型に変換できます。

@@30@@

[[from_dummies()]]は、[[get_dummies()]]の出力を、指示変数の値からカテゴリカルな値の[[Series]]に戻します。

@@31@@

ダミー符号化したデータに含める必要があるのは、`k - 1`個のカテゴリーだけです。この場合、最後のカテゴリーがデフォルトのカテゴリーになります。デフォルトのカテゴリーは、`default_category`で変更できます。

@@32@@

## `explode()` {#explode}

リストのような入れ子の値を持つ[[DataFrame]]の列では、[[Series.explode()|explode()]]を使うと、リストのような各値を別々の行に変換できます。結果の[[Index]]では、元の行のインデックスのラベルが重複します。

@@33@@

[[DataFrame.explode()]]を使って、[[DataFrame]]の列を展開することもできます。

@@34@@

[[Series.explode()]]は、空のリストを欠損値の印に置き換え、スカラーの要素はそのまま残します。

@@35@@

カンマ区切りの文字列の値を、リストの個々の値に分割してから、新しい行に展開できます。

@@36@@

## `crosstab()` {#crosstab}

[[crosstab()]]を使うと、2つ（以上）の因子のクロス集計を計算できます。値の配列と集約関数を渡さない限り、[[crosstab()]]は、デフォルトで因子の度数表を計算します。

渡した[[Series]]では、クロス集計の行名や列名を指定しない限り、name属性が使われます。

@@37@@

[[crosstab()]]に2つの[[Series]]だけを渡すと、度数表が得られます。

@@38@@

[[crosstab()]]は、[[Categorical]]データも要約できます。

@@39@@

[[Categorical]]データで、実際のデータに特定のカテゴリーのものが1つもなくても**すべて**のカテゴリーを含めるには、`dropna=False`を使います。

@@40@@

### 正規化 {#normalization}

`normalize`引数を使うと、度数表を正規化して、個数ではなく割合を表示することもできます。

@@41@@

`normalize`では、各行または各列の中で値を正規化することもできます。

@@42@@

[[crosstab()]]には、3番目の[[Series]]と集約関数（`aggfunc`）も渡せます。集約関数は、最初の2つの[[Series]]で定義される各グループの中で、3番目の[[Series]]の値に適用されます。

@@43@@

### 周辺合計の追加 {#adding-margins-crosstab}

`margins=True`を渡すと、`All`というラベルの行と列が追加されます。行と列のカテゴリーにわたる、部分的なグループの集約が入ります。

@@44@@

## `cut()` {#cut}

[[cut()]]関数は、入力の配列の値のグループ分けを計算します。連続変数を離散的な変数やカテゴリカル変数に変換するためによく使われます。

整数の`bins`を渡すと、同じ幅の区間が作られます。

@@45@@

並べ替えた区間の端のリストを渡すと、各変数に区間が割り当てられます。

@@46@@

`bins`キーワードが[[IntervalIndex]]の場合は、渡したデータを区間に分けるためにそれが使われます。

@@47@@

## `factorize()` {#factorize}

[[factorize()]]は、1次元の値を整数のラベルに符号化します。欠損値は`-1`に符号化されます。

@@48@@

[[Categorical]]も、同じように1次元の値を符号化し、その後のカテゴリカルの操作に使えるようにします。

@@49@@
