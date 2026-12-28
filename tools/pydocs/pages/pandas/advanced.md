# MultiIndexと高度なインデックス指定

この節では、[MultiIndexを使ったインデックス指定](#hierarchical-indexing-multiindex)と、[そのほかの高度なインデックス指定の機能](#index-types)を説明します。

インデックス指定の一般的なドキュメントは、[データのインデックス指定と選択](doc:user_guide/indexing.html#indexing)を参照してください。

いくつかの高度な使い方は、[クックブック](doc:user_guide/cookbook.html#cookbook-selection)を参照してください。

## 階層的インデックス（MultiIndex） {#hierarchical-indexing-multiindex}

階層的（マルチレベル）インデックスは、とても魅力的な機能です。特に高次元のデータを扱う場合に、かなり高度なデータ分析と操作への道を開きます。本質的には、`Series`（1次元）や`DataFrame`（2次元）のような低次元のデータ構造の中で、任意の数の次元を持つデータを保存、操作できるようにします。

この節では、「階層的」インデックスが正確には何を意味するのか、上やこれまでの節で説明したpandasのインデックス指定の機能すべてとどのように統合されるのかを示します。後で[group by](doc:user_guide/groupby.html#groupby)や[データのピボットと形状の変更](doc:user_guide/reshaping.html#reshaping)を説明するときに、分析のためにデータを構造化するのにどう役立つかを、単純ではない応用例で示します。

いくつかの高度な使い方は、[クックブック](doc:user_guide/cookbook.html#cookbook-multi-index)を参照してください。

### MultiIndex（階層的インデックス）オブジェクトの作成 {#creating-a-multiindex-hierarchical-index-object}

[[MultiIndex]]オブジェクトは、標準の[[Index]]オブジェクトを階層的にしたものです。[[Index]]は普通、pandasのオブジェクトの軸のラベルを保存します。`MultiIndex`は、それぞれが重複しないタプルの配列と考えられます。`MultiIndex`は、配列のリスト（[[MultiIndex.from_arrays()]]を使用）、タプルの配列（[[MultiIndex.from_tuples()]]を使用）、イテラブルの直積（[[MultiIndex.from_product()]]を使用）、[[DataFrame]]（[[MultiIndex.from_frame()]]を使用）から作れます。`Index`のコンストラクターにタプルのリストを渡すと、`MultiIndex`を返そうとします。次の例は、MultiIndexを初期化するいろいろな方法を示します。

@@1@@

2つのイテラブルの要素のすべての組み合わせが必要な場合は、[[MultiIndex.from_product()]]メソッドを使うほうが簡単なことがあります。

@@2@@

[[MultiIndex.from_frame()]]メソッドを使って、`DataFrame`から直接`MultiIndex`を作ることもできます。これは、[[MultiIndex.to_frame()]]と対になるメソッドです。

@@3@@

便利な方法として、配列のリストを直接`Series`や`DataFrame`に渡すと、`MultiIndex`が自動的に作られます。

@@4@@

`MultiIndex`のコンストラクターはどれも、レベル自体の名前の文字列を保存する`names`引数を受け付けます。名前を渡さない場合は、`None`が割り当てられます。

@@5@@

このインデックスは、pandasのオブジェクトのどの軸にも使えます。インデックスの**レベル**の数は自由に決められます。

@@6@@

コンソールの出力を見やすくするために、インデックスの上位のレベルを「間引いて」表示しています。インデックスの表示方法は、`pandas.set_option()`の`multi_sparse`オプションで制御できます。

@@7@@

タプルを軸の1つのラベルとして使うこともできる、と覚えておくとよいでしょう。

@@8@@

`MultiIndex`が重要なのは、以下やドキュメントのこの後の部分で説明するように、グループ化、選択、形状を変える操作を行えるからです。後の節で見るように、`MultiIndex`を自分で明示的に作らなくても、階層的インデックスを持つデータを扱うことになる場合があります。しかし、ファイルからデータを読み込むときには、データセットを準備する段階で、独自の`MultiIndex`を作りたいこともあるでしょう。

### レベルのラベルの再構築 {#reconstructing-the-level-labels}

[[MultiIndex.get_level_values()|get_level_values()]]メソッドは、特定のレベルの、各位置のラベルのベクトルを返します。

@@9@@

### MultiIndexの軸での基本的なインデックス指定 {#basic-indexing-on-axis-with-multiindex}

階層的インデックスの重要な特徴の1つは、データの部分集合を表す「部分的な」ラベルでデータを選択できることです。**部分的な**選択をすると、結果では階層的インデックスのレベルが「取り除かれ」ます。これは、通常のDataFrameで列を選択するのとまったく同じ考え方です。

@@10@@

`Series`では、`[]`はインデックスで選択するので、上の`s["qux"]`は行ラベルの部分的な選択を行います。しかし`DataFrame`では、`[]`は*列*を選択します。上で`df["bar"]`が使えるのは、この`df`の列が`MultiIndex`だからにすぎません。`MultiIndex`が行にある場合、`[]`で部分的なラベルを選択すると`KeyError`が送出されます。行の部分的な選択には`.loc`を使います。

@@11@@

@@12@@

より深いレベルで選択する方法は、[階層的インデックスの断面](#cross-section)を参照してください。

:::note

`[]`で選択するとき、列の`MultiIndex`の中の空文字列は、欠けているレベルの値として扱われます。たとえば、列が`pd.MultiIndex.from_tuples([("a", ""), ("b", "c")])`の場合、`df["a"]`を選択すると、空のレベルが取り除かれ、`""`というラベルの1つの列を持つ`DataFrame`ではなく、`Series`が返ります。

:::

### 定義されたレベル {#defined-levels}

[[MultiIndex]]は、実際には使われていなくても、インデックスに定義されたすべてのレベルを保持します。インデックスをスライスすると、これに気づくかもしれません。例を示します。

@@13@@

これは、レベルの再計算を避けて、スライスの性能を高くするためです。使われているレベルだけを見たい場合は、[[MultiIndex.get_level_values()|get_level_values()]]メソッドを使えます。

@@14@@

使われているレベルだけで`MultiIndex`を作り直すには、[[MultiIndex.remove_unused_levels()|remove_unused_levels()]]メソッドを使えます。

@@15@@

### データの整列と`reindex`の使用 {#data-alignment-and-using-reindex}

軸に`MultiIndex`を持ち、インデックスが異なるオブジェクトの間の操作は、期待どおりに動作します。データの整列は、タプルのIndexの場合と同じように働きます。

@@16@@

`Series`/`DataFrame`の[[DataFrame.reindex()|reindex()]]メソッドには、別の`MultiIndex`や、タプルのリストや配列も渡せます。

@@17@@

## 階層的インデックスによる高度なインデックス指定 {#advanced-indexing-with-hierarchical-index}

`.loc`を使った高度なインデックス指定の構文に`MultiIndex`を組み込むのは少し難しいのですが、できる限りの工夫をしています。一般に、MultiIndexのキーはタプルの形を取ります。たとえば、次のコードは期待どおりに動作します。

@@18@@

この例では`df.loc['bar', 'two']`も使えますが、この短縮表記は、一般には曖昧さを生むことがあります。

`.loc`で特定の列も指定したい場合は、次のようにタプルを使わなければなりません。

@@19@@

タプルの最初の要素だけを渡せば、`MultiIndex`のすべてのレベルを指定する必要はありません。たとえば、「部分的な」インデックス指定を使って、最初のレベルが`bar`であるすべての要素を次のように取得できます。

@@20@@

これは、少し長い表記`df.loc[('bar',),]`（この例では`df.loc['bar',]`と同じ）の短縮形です。

「部分的な」スライスもうまく動作します。

@@21@@

タプルのスライスを渡すと、値の「範囲」でスライスできます。

@@22@@

ラベルやタプルのリストを渡すと、再インデックスと同じように働きます。

@@23@@

:::note

pandasのインデックス指定では、タプルとリストが同じようには扱われないことに注意してください。タプルは1つのマルチレベルのキーと解釈されますが、リストは複数のキーを指定するために使われます。言い換えると、タプルは水平方向に進み（レベルをたどり）、リストは垂直方向に進みます（レベルを走査します）。

:::

重要な点として、タプルのリストは複数の完全な`MultiIndex`のキーを指定しますが、リストのタプルはレベルの中の複数の値を指します。

@@24@@

### スライサーの使用 {#using-slicers}

複数のインデクサーを渡して、`MultiIndex`をスライスできます。

[ラベルによる選択](doc:user_guide/indexing.html#indexing-label)と同じように、スライス、ラベルのリスト、ラベル、ブールインデクサーなど、ラベルでインデックス指定するときのどの選択方法も使えます。

`slice(None)`を使うと、*その*レベルの内容をすべて選択できます。それより*深い*レベルをすべて指定する必要はありません。暗黙に`slice(None)`とみなされます。

ラベルによるインデックス指定なので、いつものようにスライサーの**両端**が含まれます。

:::warning

`.loc`の指定では、すべての軸を指定してください。つまり、**インデックス**のインデクサーと**列**のインデクサーです。渡したインデクサーが、たとえば行の`MultiIndex`に対するものではなく、*両方*の軸へのインデックス指定と誤って解釈されうる、曖昧な場合があります。

次のようにしてください。

@@25@@

次のようには**しないでください**。

@@26@@

整数のラベルでも、同じ曖昧さが生じます。`df.loc[0, 0]`は、まず`df.loc[(0, 0)]`、つまり行の`MultiIndex`に対する1つのキーとして試されます。その検索に失敗した場合にだけ、行ラベル`0`、列ラベル`0`と解釈されます。曖昧さをなくすには、[[IndexSlice]]を使って`df.loc[pd.IndexSlice[0, :], 0]`とするか、行に長さ1のタプルを渡して`df.loc[(0,), 0]`とします。

:::

@@27@@

スライス、リスト、ラベルを使った、MultiIndexの基本的なスライスは次のとおりです。

@@28@@

[[IndexSlice]]を使うと、`slice(None)`を使う代わりに、`:`を使ったもっと自然な構文にできます。

@@29@@

この方法を使って、複数の軸に対して同時に、かなり複雑な選択を行えます。

@@30@@

ブールインデクサーを使うと、*値*に関する選択ができます。

@@31@@

`.loc`に`axis`引数を指定して、渡したスライサーを1つの軸に対するものと解釈させることもできます。

@@32@@

さらに、次の方法で値を*設定*できます。

@@33@@

右辺に、整列可能なオブジェクトを使うこともできます。

@@34@@

### 断面 {#cross-section}

`DataFrame`の[[DataFrame.xs()|xs()]]メソッドは、`MultiIndex`の特定のレベルのデータを選択しやすくするために、level引数も取ります。

@@35@@

@@36@@

axis引数を渡すと、`xs`で列を選択することもできます。

@@37@@

@@38@@

`xs`では、複数のキーでの選択もできます。

@@39@@

@@40@@

`xs`に`drop_level=False`を渡すと、選択したレベルを残せます。

@@41@@

上の結果を、`drop_level=True`（デフォルト値）を使った結果と比べてみてください。

@@42@@

### 高度な再インデックスと整列 {#advanced-reindexing-and-alignment}

pandasのオブジェクトの[[DataFrame.reindex()|reindex()]]メソッドと[[DataFrame.align()|align()]]メソッドで`level`引数を使うと、レベルに沿って値をブロードキャストできます。例を示します。

@@43@@

### `swaplevel`によるレベルの入れ替え {#swapping-levels-with-swaplevel}

[[MultiIndex.swaplevel()|swaplevel()]]メソッドを使うと、2つのレベルの順序を入れ替えられます。

@@44@@

### `reorder_levels`によるレベルの並べ替え {#reordering-levels-with-reorder-levels}

[[MultiIndex.reorder_levels()|reorder_levels()]]メソッドは`swaplevel`メソッドを一般化したもので、階層的インデックスのレベルを1回の操作で並べ替えられます。

@@45@@

### `Index`や`MultiIndex`の名前の変更 {#renaming-names-of-an-index-or-multiindex}

[[DataFrame.rename()|rename()]]メソッドは、`MultiIndex`のラベルの名前を変えるために使います。普通は、`DataFrame`の列名を変えるために使います。`rename`の`columns`引数には、名前を変えたい列だけを含む辞書を指定できます。

@@46@@

このメソッドは、`DataFrame`の主なインデックスの特定のラベルの名前を変えるためにも使えます。

@@47@@

[[DataFrame.rename_axis()|rename_axis()]]メソッドは、`Index`や`MultiIndex`の名前を変えるために使います。特に、`MultiIndex`のレベルの名前を指定できます。これは、後で`reset_index()`を使って`MultiIndex`から列へ値を移す場合に役立ちます。

@@48@@

`DataFrame`の列はインデックスなので、`rename_axis`に`columns`引数を使うと、そのインデックスの名前が変わることに注意してください。

@@49@@

`rename`と`rename_axis`はどちらも、ラベルや名前を新しい値に対応付けるために、辞書、`Series`、対応付けの関数を指定できます。

`DataFrame`を通さず、直接`Index`オブジェクトを扱う場合は、[[Index.set_names()]]を使って名前を変えられます。

@@50@@

レベルを通して、MultiIndexの名前を設定することはできません。

@@51@@

代わりに[[Index.set_names()]]を使ってください。

## `MultiIndex`の並べ替え {#sorting-a-multiindex}

[[MultiIndex]]を持つオブジェクトを効率的にインデックス指定やスライスするには、並べ替えられている必要があります。どのインデックスでもそうですが、[[DataFrame.sort_index()|sort_index()]]を使えます。

@@52@@

`MultiIndex`のレベルに名前が付いていれば、`sort_index`にレベル名を渡すこともできます。

@@53@@

次元の高いオブジェクトでは、`MultiIndex`を持っていれば、ほかの軸もレベルで並べ替えられます。

@@54@@

データが並べ替えられていなくてもインデックス指定はできますが、かなり非効率です（`PerformanceWarning`が表示されます）。また、ビューではなくデータのコピーが返ります。

@@55@@

さらに、完全に辞書順に並べ替えられていないものをインデックス指定しようとすると、例外が送出されることがあります。

@@56@@

`MultiIndex`の[[Index.is_monotonic_increasing|is_monotonic_increasing]]は、インデックスが並べ替えられているかどうかを示します。

@@57@@

@@58@@

これで、期待どおりに選択できるようになりました。

@@59@@

## takeメソッド {#take-methods}

NumPyのndarrayと同じように、pandasの`Index`、`Series`、`DataFrame`にも[[DataFrame.take()|take()]]メソッドがあり、指定した軸に沿って、指定したインデックスの要素を取り出します。渡すインデックスは、整数の位置のリストかndarrayでなければなりません。`take`は、オブジェクトの末尾からの相対的な位置として、負の整数も受け付けます。

@@60@@

DataFrameの場合、渡すインデックスは、行または列の位置を指定する1次元のリストかndarrayにします。

@@61@@

pandasのオブジェクトの`take`メソッドは、ブールインデックスで動作するようには作られていないことに注意してください。予期しない結果が返ることがあります。

@@62@@

最後に、性能について少し触れておきます。`take`メソッドは扱う入力の範囲が狭いので、ファンシーインデックスよりもかなり高速なことがあります。

@@63@@

@@64@@

## インデックスの種類 {#index-types}

これまでの節で、`MultiIndex`についてかなり詳しく説明しました。`DatetimeIndex`と`PeriodIndex`のドキュメントは[こちら](doc:user_guide/timeseries.html#timeseries-overview)、`TimedeltaIndex`のドキュメントは[こちら](doc:user_guide/timedeltas.html#timedeltas-index)にあります。

以降の節では、そのほかの種類のインデックスをいくつか取り上げます。

### CategoricalIndex {#categoricalindex}

[[CategoricalIndex]]は、重複のあるインデックス指定に役立つ種類のインデックスです。これは[[Categorical]]を包む入れ物で、重複する要素が多いインデックスの効率的なインデックス指定と保存を可能にします。

@@65@@

インデックスを設定すると、`CategoricalIndex`が作られます。

@@66@@

`__getitem__/.iloc/.loc`によるインデックス指定は、重複のある`Index`と同じように働きます。インデクサーはカテゴリーに含まれていなければ**なりません**。そうでない場合、操作は`KeyError`を送出します。

@@67@@

インデックス指定の後も、`CategoricalIndex`は**保たれます**。

@@68@@

インデックスを並べ替えると、カテゴリーの順序で並べ替えられます（`CategoricalDtype(list('cab'))`でインデックスを作ったので、並べ替えた順序は`cab`になります）。

@@69@@

インデックスに対するgroupby操作でも、インデックスの性質が保たれます。

@@70@@

再インデックスの操作は、渡したインデクサーの型に基づいた結果のインデックスを返します。リストを渡すと、普通の`Index`が返ります。`Categorical`でインデックス指定すると、**渡した**`Categorical` dtypeのカテゴリーに従った`CategoricalIndex`が返ります。これにより、**どんな**pandasのインデックスも再インデックスできるのと同じように、カテゴリーに**ない**値でも自由にインデックス指定できます。

@@71@@

@@72@@

:::warning

`CategoricalIndex`に対する形状の変更と比較の操作では、カテゴリーが同じでなければなりません。そうでない場合は`TypeError`が送出されます。

@@73@@

@@74@@

:::

### RangeIndex {#rangeindex}

[[RangeIndex]]は[[Index]]のサブクラスで、すべての[[DataFrame]]と[[Series]]オブジェクトのデフォルトのインデックスになります。`RangeIndex`は、単調な順序付き集合を表せる、`Index`の最適化された版です。Pythonの[range型](https://docs.python.org/ja/3/library/stdtypes.html#typesseq-range)に似ています。`RangeIndex`のdtypeは必ず`int64`です。

@@75@@

`RangeIndex`は、すべての[[DataFrame]]と[[Series]]オブジェクトのデフォルトのインデックスです。

@@76@@

`RangeIndex`は、dtypeが`int64`の[[Index]]と同じように動作します。`RangeIndex`に対する操作の結果を`RangeIndex`で表せず、かつ整数のdtypeになるべき場合は、`int64`の`Index`に変換されます。例を示します。

@@77@@

### 区間 {#intervals}

[[Interval]]は1つの区間を表し、区間の集まりは（対応するdtypeが[[IntervalDtype]]の）[[IntervalIndex]]に保持できます。これらによって、pandasは区間の表記に本格的に対応しています。`IntervalIndex`では独特なインデックス指定ができ、[[cut()]]と[[qcut()]]のカテゴリーの戻り値の型としても使われます。

#### `Interval`スカラー {#the-interval-scalar}

[[Interval]]は、左右の端点から作ります。

@@78@@

デフォルトでは、`Interval`は右側が閉じています。`closed`引数は、どちら側が含まれるかを制御します。`"right"`、`"left"`、`"both"`、`"neither"`のどれかを指定します。

@@79@@

端点とそこから導かれる量には、属性としてアクセスできます。

@@80@@

含まれるかどうかは`in`で調べます。`closed`の設定に従うので、端点は、その側が閉じている場合にだけ含まれます。

@@81@@

2つの区間は[[Interval.overlaps()]]で比較できます。開いた端点だけを共有する区間は、重なっているとはみなされません。

@@82@@

端点には[[Timestamp]]や[[Timedelta]]の値も使えるので、`Interval`は時間の範囲を表すのに役立ちます。

@@83@@

#### `IntervalIndex`によるインデックス指定 {#indexing-with-an-intervalindex}

`IntervalIndex`は、`Series`や`DataFrame`のインデックスとして使えます。

@@84@@

区間の端での`.loc`によるラベルのインデックス指定は、期待どおりに働き、その区間を選択します。

@@85@@

区間の中に*含まれる*ラベルを選択した場合も、その区間が選択されます。

@@86@@

`Interval`を使って選択すると、正確に一致するものだけが返ります。

@@87@@

`IntervalIndex`に正確には含まれていない`Interval`を選択しようとすると、`KeyError`が送出されます。

@@88@@

指定した`Interval`と重なるすべての`Interval`を選択するには、[[IntervalIndex.overlaps()|overlaps()]]メソッドを使ってブールインデクサーを作ります。

@@89@@

#### `cut`と`qcut`でデータを区間に分ける {#binning-data-with-cut-and-qcut}

[[cut()]]と[[qcut()]]はどちらも`Categorical`オブジェクトを返し、作った区間は、その`.categories`属性に`IntervalIndex`として保存されます。

@@90@@

[[cut()]]の`bins`引数には`IntervalIndex`も渡せるので、pandasの便利な慣用句が使えます。まず、データと、固定した数を設定した`bins`を[[cut()]]に渡して、区間を作ります。次に、その`.categories`の値を、以降の[[cut()]]の呼び出しで`bins`引数として渡し、同じ区間に分けたい新しいデータを渡します。

@@91@@

すべての区間の外にある値には、`NaN`が割り当てられます。

#### 区間の範囲の生成 {#generating-ranges-of-intervals}

一定の間隔の区間が必要な場合は、[[interval_range()]]関数を使うと、`start`、`end`、`periods`のさまざまな組み合わせで`IntervalIndex`を作れます。`interval_range`のデフォルトの間隔は、数値の区間では1、日時のような区間では暦日です。

@@92@@

`freq`引数を使うと、デフォルト以外の間隔を指定できます。日時のような区間では、さまざまな[頻度の別名](doc:user_guide/timeseries.html#timeseries-offset-aliases)を使えます。

@@93@@

さらに、`closed`引数を使って、区間のどちら側が閉じているかを指定できます。デフォルトでは、区間は右側が閉じています。

@@94@@

`start`、`end`、`periods`を指定すると、`start`から`end`まで（両端を含む）の等間隔の区間の範囲が作られます。結果の`IntervalIndex`の要素数は`periods`になります。

@@95@@

## インデックス指定についてのよくある質問 {#miscellaneous-indexing-faq}

### 整数によるインデックス指定 {#integer-indexing}

軸のラベルが整数の場合の、ラベルによるインデックス指定は、厄介な話題です。メーリングリストや、科学技術系Pythonコミュニティーのさまざまなメンバーの間で、盛んに議論されてきました。pandasの基本的な考え方は、整数の位置よりもラベルのほうが重要だというものです。そのため、軸のインデックスが整数の場合、`.loc`のような標準の道具では、ラベルによるインデックス指定*だけ*が可能です。次のコードは例外を送出します。

@@96@@

これは、曖昧さと見つけにくいバグを防ぐために意図して決めたことです（位置によるインデックス指定に「切り替える」動作をやめるようにAPIを変更したとき、多くのユーザーがバグを見つけたと報告しました）。

### 単調でないインデックスには正確な一致が必要 {#non-monotonic-indexes-require-exact-matches}

`Series`や`DataFrame`のインデックスが単調に増加または減少している場合、ラベルによるスライスの境界は、インデックスの範囲の外でもかまいません。これは、通常のPythonの`list`のスライスとよく似ています。インデックスが単調かどうかは、[[Index.is_monotonic_increasing|is_monotonic_increasing]]属性と[[Index.is_monotonic_decreasing|is_monotonic_decreasing]]属性で調べられます。

@@97@@

一方、インデックスが単調でない場合は、スライスの両方の境界が、インデックスの*重複しない*要素でなければなりません。

@@98@@

@@99@@

`Index.is_monotonic_increasing`と`Index.is_monotonic_decreasing`は、インデックスが広義単調かどうかだけを調べます。狭義単調かどうかを調べるには、どちらかと[[Index.is_unique|is_unique]]属性を組み合わせます。

@@100@@

### 端点は含まれる {#endpoints-are-inclusive}

標準のPythonのシーケンスのスライスでは、終了の端点は含まれませんが、pandasのラベルによるスライスでは**含まれます**。主な理由は、インデックスの特定のラベルの「後続」、つまり次の要素を簡単に決められないことが多いからです。たとえば、次の`Series`を考えます。

@@101@@

`c`から`e`までをスライスしたいとします。整数を使うと、次のようになります。

@@102@@

しかし、`c`と`e`しかわからない場合、インデックスの次の要素を決めるのは、少し複雑なことがあります。たとえば、次のコードは動作しません。

@@103@@

とてもよくある使い道は、時系列を2つの特定の日付で始めて終わるように制限することです。これを可能にするために、ラベルによるスライスでは両方の端点を含める設計にしました。

@@104@@

これはまさに「純粋さよりも実用性」というものですが、ラベルによるスライスが標準のPythonの整数のスライスとまったく同じように動作することを期待している場合は、注意が必要です。

### インデックス指定で元のSeriesのdtypeが変わる可能性 {#indexing-potentially-changes-underlying-series-dtype}

インデックス指定の操作によっては、`Series`のdtypeが変わることがあります。

@@105@@

@@106@@

これは、上の（再）インデックスの操作が知らないうちに`NaN`を挿入し、それに合わせて`dtype`が変わるためです。`numpy.logical_and`のような`numpy`の`ufunc`を使うときに、問題が起きることがあります。

詳しい議論は、[Issue #2388](https://github.com/pandas-dev/pandas/issues/2388)を参照してください。
