# カテゴリカルデータ

pandasのカテゴリカルデータ型を紹介します。Rの`factor`との簡単な比較も含みます。

`Categorical`は、統計学のカテゴリカル変数に対応するpandasのデータ型です。カテゴリカル変数が取りうる値（`categories`。Rでは`levels`）の数は限られていて、普通は固定されています。例としては、性別、社会階級、血液型、国籍、観測時刻、リッカート尺度による評価などがあります。

統計学のカテゴリカル変数とは違い、カテゴリカルデータには順序があることがあります（たとえば「強く同意する」と「同意する」、「最初の観測」と「2番目の観測」）。しかし、数値演算（加算や除算など）はできません。

カテゴリカルデータの値は、すべて`categories`に含まれるか、`np.nan`です。順序は、値の辞書順ではなく、`categories`の順序で決まります。内部のデータ構造は、`categories`の配列と、`categories`の配列の中の実際の値を指す整数の配列`codes`からなります。

カテゴリカルデータ型は、次のような場合に役立ちます。

- 少数の異なる値だけからなる文字列の変数の場合。このような文字列の変数をカテゴリカル変数に変換すると、メモリを節約できます。[メモリの使用量](#memory-usage)の節を参照してください。
- 変数の辞書順が論理的な順序（「one」、「two」、「three」）と同じでない場合。カテゴリカルに変換してカテゴリーの順序を指定すると、並べ替えと最小値、最大値で、辞書順の代わりに論理的な順序が使われます。[並べ替えと順序](#sorting-and-order)の節を参照してください。
- この列をカテゴリカル変数として扱うべきだと、ほかのPythonライブラリに伝える場合（たとえば、適切な統計手法やグラフの種類を使うため）。

[カテゴリカルのAPIのドキュメント](doc:reference/arrays.html#api-arrays-categorical)も参照してください。

## オブジェクトの作成 {#object-creation}

### Seriesの作成 {#series-creation}

カテゴリカルの`Series`や`DataFrame`の列は、いくつかの方法で作れます。

`Series`を作るときに`dtype="category"`を指定します。

@@1@@

既存の`Series`や列を`category` dtypeに変換します。

@@2@@

[[cut()]]のように、データを離散的な区間に分ける特別な関数を使います。ドキュメントの[cutの例](doc:user_guide/reshaping.html#reshaping-tile-cut)を参照してください。

@@3@@

[[Categorical|pandas.Categorical]]オブジェクトを`Series`に渡すか、`DataFrame`に代入します。

@@4@@

カテゴリカルデータは、専用の`category` [dtype](doc:user_guide/basics.html#basics-dtypes)を持ちます。

@@5@@

### DataFrameの作成 {#dataframe-creation}

1つの列をカテゴリカルに変換した前の節と同じように、`DataFrame`のすべての列を、作成時または作成後に、まとめてカテゴリカルに変換できます。

作成時に行うには、`DataFrame`のコンストラクターで`dtype="category"`を指定します。

@@6@@

各列に存在するカテゴリーは異なることに注意してください。変換は列ごとに行われるので、その列に存在するラベルだけがカテゴリーになります。

@@7@@

同じように、[[DataFrame.astype()]]を使って、既存の`DataFrame`のすべての列をまとめて変換できます。

@@8@@

この変換も、列ごとに行われます。

@@9@@

### 動作の制御 {#controlling-behavior}

`dtype='category'`を渡した上の例では、デフォルトの動作を使いました。

1. カテゴリーはデータから推測される
2. カテゴリーに順序はない

これらの動作を制御するには、`'category'`を渡す代わりに、[[CategoricalDtype]]のインスタンスを使います。

@@10@@

同じように、`DataFrame`で`CategoricalDtype`を使うと、すべての列でカテゴリーを一致させられます。

@@11@@

:::note

`DataFrame`全体のすべてのラベルを各列のカテゴリーとして使う、表全体の変換を行うには、`categories = pd.unique(df.to_numpy().ravel())`で`categories`引数をプログラムから決められます。

:::

すでに`codes`と`categories`がある場合は、[[Categorical.from_codes()|from_codes()]]コンストラクターを使うと、通常のコンストラクターで行われる因子化の段階を省けます。

@@12@@

### 元のデータに戻す {#regaining-original-data}

元の`Series`やNumPy配列に戻すには、`Series.astype(original_dtype)`か`np.asarray(categorical)`を使います。

@@13@@

:::note

Rの`factor`関数とは違い、カテゴリカルデータは入力の値を文字列に変換しません。カテゴリーのデータ型は、元の値と同じになります。

:::

:::note

Rの`factor`関数とは違い、現在は、作成時にラベルを割り当てたり変更したりする方法はありません。作成後にカテゴリーを変更するには、`categories`を使います。

:::

## CategoricalDtype {#categoricaldtype}

カテゴリカルの型は、次の2つで完全に記述されます。

1. `categories`：重複しない値のシーケンス。欠損値は含まない
2. `ordered`：ブール値

この情報は[[CategoricalDtype]]に保存できます。`categories`引数は省略可能です。省略した場合は、[[Categorical|pandas.Categorical]]が作られるときに、データに存在するものから実際のカテゴリーが推測されます。デフォルトでは、カテゴリーに順序はないとみなされます。

@@14@@

[[CategoricalDtype]]は、[[read_csv()]]、[[DataFrame.astype()]]、`Series`のコンストラクターなど、pandasが`dtype`を受け取るところならどこでも使えます。

:::note

カテゴリーに順序がなく、配列に存在する値の集まりと等しいというデフォルトの動作でよければ、便利な方法として、[[CategoricalDtype]]の代わりに文字列`'category'`を使えます。つまり、`dtype='category'`は`dtype=CategoricalDtype()`と同じです。

:::

### 等しいかどうかの判定 {#equality-semantics}

[[CategoricalDtype]]の2つのインスタンスは、カテゴリーと順序が同じなら等しいと判定されます。順序のない2つのカテゴリカルを比較する場合、`categories`の並び順は考慮されません。dtypeの異なるカテゴリーは同じではないことに注意してください。

@@15@@

`CategoricalDtype`のすべてのインスタンスは、文字列`'category'`と等しいと判定されます。

@@16@@

特に、2つの空の`CategoricalDtype`インスタンスを比較するときは、`categories_dtype`を考慮する必要があることに注意してください。

@@17@@

## 要約 {#description}

カテゴリカルデータに[[DataFrame.describe()|describe()]]を使うと、`string`型の`Series`や`DataFrame`と似た出力になります。

@@18@@

## カテゴリーの操作 {#working-with-categories}

カテゴリカルデータには`categories`プロパティと`ordered`プロパティがあり、取りうる値の一覧と、順序に意味があるかどうかを示します。これらのプロパティには、`s.cat.categories`と`s.cat.ordered`でアクセスできます。カテゴリーと順序を自分で指定しない場合は、渡した引数から推測されます。

@@19@@

カテゴリーを特定の順序で渡すこともできます。

@@20@@

:::note

新しいカテゴリカルデータには、自動的に順序が付くことは**ありません**。順序のある`Categorical`にするには、`ordered=True`を明示的に渡さなければなりません。

:::

:::note

[[Series.unique()|unique()]]の結果は、`Series.cat.categories`と必ずしも同じではありません。`Series.unique()`には保証されていることが2つあるからです。カテゴリーを現れた順に返すことと、実際に存在する値だけを含むことです。

@@21@@

:::

### カテゴリーの名前の変更 {#renaming-categories}

カテゴリーの名前を変えるには、[[Categorical.rename_categories()|rename_categories()]]メソッドを使います。

@@22@@

:::note

Rの`factor`とは違い、カテゴリカルデータのカテゴリーには、文字列以外の型も使えます。

:::

カテゴリーは重複してはいけません。重複があると、`ValueError`が送出されます。

@@23@@

カテゴリーは`NaN`であってもいけません。その場合も`ValueError`が送出されます。

@@24@@

複数のカテゴリーを1つにまとめるには、[[Series.replace()]]で値を置き換えてから、使われなくなったカテゴリーを[[Series.cat.remove_unused_categories()|remove_unused_categories()]]で取り除きます。

@@25@@

### 新しいカテゴリーの追加 {#appending-new-categories}

カテゴリーを追加するには、[[Categorical.add_categories()|add_categories()]]メソッドを使います。

@@26@@

### カテゴリーの削除 {#removing-categories}

カテゴリーを取り除くには、[[Categorical.remove_categories()|remove_categories()]]メソッドを使います。取り除かれた値は、`np.nan`に置き換えられます。

@@27@@

### 使われていないカテゴリーの削除 {#removing-unused-categories}

使われていないカテゴリーを取り除くこともできます。

@@28@@

### カテゴリーの設定 {#setting-categories}

カテゴリーの削除と追加を1つの段階で行いたい場合（速度の面で少し有利です）や、単にカテゴリーをあらかじめ定義した尺度に設定したい場合は、[[Categorical.set_categories()|set_categories()]]を使います。

@@29@@

:::note

[[Categorical.set_categories()]]は、あるカテゴリーが意図的に省かれたのか、綴りの間違いや（Python 3での）型の違い（たとえば、NumPyのS1 dtypeとPythonの文字列）のせいなのかを判断できないことに注意してください。予想外の動作になることがあります！

:::

## 並べ替えと順序 {#sorting-and-order}

カテゴリカルデータに順序がある場合（`s.cat.ordered == True`）、カテゴリーの順序に意味があり、特定の操作を行えます。カテゴリカルに順序がない場合、`.min()/.max()`は`TypeError`を送出します。

@@30@@

`as_ordered()`を使うとカテゴリカルデータを順序ありに、`as_unordered()`を使うと順序なしに設定できます。デフォルトでは、どちらも*新しい*オブジェクトを返します。

@@31@@

並べ替えでは、データ型に本来ある辞書順ではなく、カテゴリーで定義された順序が使われます。これは、文字列や数値データにも当てはまります。

@@32@@

### 順序の変更 {#reordering}

カテゴリーの順序は、[[Categorical.reorder_categories()]]メソッドと[[Categorical.set_categories()]]メソッドで変えられます。[[Categorical.reorder_categories()]]では、古いカテゴリーがすべて新しいカテゴリーに含まれていなければならず、新しいカテゴリーは追加できません。これにより、並べ替えの順序は、必ずカテゴリーの順序と同じになります。

@@33@@

:::note

新しいカテゴリーの割り当てと、カテゴリーの順序の変更の違いに注意してください。前者はカテゴリーの名前を変えるので、`Series`の個々の値も変わります。しかし、最初の位置のものが最後に並べ替えられていたなら、名前を変えた値も最後に並べ替えられます。順序の変更では、その後の値の並べ替え方が変わりますが、`Series`の個々の値は変わりません。

:::

:::note

`Categorical`に順序がない場合、[[Series.min()]]と[[Series.max()]]は`TypeError`を送出します。`+`、`-`、`*`、`/`のような数値演算と、それに基づく操作（たとえば[[Series.median()]]。配列の長さが偶数の場合、2つの値の平均を計算する必要があります）は動作せず、`TypeError`が送出されます。

:::

### 複数の列による並べ替え {#multi-column-sorting}

カテゴリカルdtypeの列は、複数の列による並べ替えで、ほかの列と同じように使われます。カテゴリカルの順序は、その列の`categories`で決まります。

@@34@@

`categories`の順序を変えると、その後の並べ替えも変わります。

@@35@@

## 比較 {#comparisons}

カテゴリカルデータをほかのオブジェクトと比較できるのは、次の3つの場合です。

- 等しいかどうか（`==`と`!=`）を、カテゴリカルデータと同じ長さのリストのようなオブジェクト（リスト、Series、配列など）と比較する
- `ordered==True`で`categories`が同じ場合に、カテゴリカルデータを別のカテゴリカルのSeriesと比較する（`==`、`!=`、`>`、`>=`、`<`、`<=`のすべて）
- カテゴリカルデータをスカラーと比較する（すべての比較）

そのほかの比較、特に、カテゴリーの異なる2つのカテゴリカルの「等しいかどうか以外」の比較や、カテゴリカルとリストのようなオブジェクトの「等しいかどうか以外」の比較では、`TypeError`が送出されます。

:::note

カテゴリカルデータを、`Series`、`np.array`、`list`、カテゴリーや順序の異なるカテゴリカルデータと「等しいかどうか以外」で比較すると、`TypeError`が送出されます。独自のカテゴリーの順序は、順序を考慮する場合と考慮しない場合の2通りに解釈できるからです。

:::

@@36@@

カテゴリーと順序が同じカテゴリカルや、スカラーとの比較は動作します。

@@37@@

等しいかどうかの比較は、同じ長さのリストのようなオブジェクトや、スカラーに対して動作します。

@@38@@

次の例は、カテゴリーが同じでないので動作しません。

@@39@@

カテゴリカルのSeriesを、カテゴリカルデータでないリストのようなオブジェクトと「等しいかどうか以外」で比較したい場合は、カテゴリカルデータを明示的に元の値に戻す必要があります。

@@40@@

カテゴリーが同じで、順序のない2つのカテゴリカルを比較する場合、並び順は考慮されません。

@@41@@

## 操作 {#operations}

カテゴリカルデータでは、[[Series.min()]]、[[Series.max()]]、[[Series.mode()]]のほかに、次の操作を行えます。

[[Series.value_counts()]]のような`Series`のメソッドは、データに存在しないカテゴリーがあっても、すべてのカテゴリーを使います。

@@42@@

[[DataFrame.sum()]]のような`DataFrame`のメソッドも、`observed=False`の場合は「使われていない」カテゴリーを表示します。

@@43@@

groupbyも、`observed=False`の場合は「使われていない」カテゴリーを表示します。

@@44@@

ピボットテーブルは次のとおりです。

@@45@@

## データの加工 {#data-munging}

最適化されたpandasのデータアクセスメソッド`.loc`、`.iloc`、`.at`、`.iat`は、普通どおりに動作します。違いは、（取得での）戻り値の型と、代入できるのがすでに`categories`にある値だけであることです。

### 取得 {#getting}

スライスの操作が`DataFrame`か`Series`型の列を返す場合は、`category` dtypeが保たれます。

@@46@@

カテゴリー型が保たれない例は、1つの行を取り出す場合です。結果の`Series`のdtypeは`object`になります。

@@47@@

カテゴリカルデータから1つの項目を返す場合も、長さ「1」のカテゴリカルではなく、値が返ります。

@@48@@

:::note

これは、`factor(c(1,2,3))[1]`が1つの値の`factor`を返す、Rの`factor`関数とは異なります。

:::

`category`型の、1つの値の`Series`を取得するには、値が1つのリストを渡します。

@@49@@

### 文字列と日時のアクセサー {#string-and-datetime-accessors}

`s.cat.categories`が適切な型なら、`.dt`アクセサーと`.str`アクセサーを使えます。

@@50@@

:::note

返される`Series`（または`DataFrame`）の型は、（`category`型ではなく！）その型の`Series`に対して`.str.<method>`や`.dt.<method>`を使った場合と同じです。

:::

つまり、`Series`のアクセサーのメソッドやプロパティが返す値と、この`Series`を`category`型に変換したもののアクセサーのメソッドやプロパティが返す値は、等しくなります。

@@51@@

:::note

処理は`categories`に対して行われ、その後で新しい`Series`が作られます。多くの要素が繰り返されている文字列型の`Series`の場合（つまり、`Series`の重複しない要素の数が、`Series`の長さよりずっと小さい場合）、これは性能に影響します。この場合は、元の`Series`を`category`型に変換してから`.str.<method>`や`.dt.<property>`を使うほうが、速いことがあります。

:::

### 設定 {#setting}

カテゴリカルの列（または`Series`）への値の設定は、値が`categories`に含まれている限り動作します。

@@52@@

カテゴリカルデータを代入して値を設定する場合も、`categories`が一致するかどうかが確認されます。

@@53@@

ほかの型の列の一部に`Categorical`を代入すると、値が使われます。

@@54@@

:::note

上の例では、`.loc`/`.iloc`を使って、既存のカテゴリカルの列の*中に*値を設定しています。この場合は`category` dtypeが保たれます。代わりに`df["cats"] = value`で列全体に代入すると、列が**置き換えられる**ので、dtypeは保たれず、`value`から推測されます。詳しくは[列の代入とその場での設定の違い](doc:user_guide/indexing.html#indexing-column-assignment-vs-in-place)を参照してください。

:::

### マージと連結 {#merging-concatenation}

デフォルトでは、同じカテゴリーを含む`Series`や`DataFrame`を結合すると、`category` dtypeになります。そうでない場合、結果は元のカテゴリーのdtypeによって決まります。カテゴリカルでないdtypeになるマージは、メモリの使用量が多くなりがちです。必ず`category`の結果にするには、`union_categories=True`、`.astype`、`union_categoricals`のどれかを使います。

@@55@@

次の表は、`Categorical`をマージした結果をまとめたものです。

| 引数1 | 引数2 | 同一 | 結果 |
| --- | --- | --- | --- |
| category | category | True | category |
| category (object) | category (object) | False | object（dtypeは推測される） |
| category (int) | category (float) | False | float（dtypeは推測される） |

### 和集合 {#unioning}

カテゴリーが必ずしも同じでないカテゴリカルを結合したい場合は、[[api.types.union_categoricals()|union_categoricals()]]関数を使うと、カテゴリカルのリストのようなものを結合できます。新しいカテゴリーは、結合するカテゴリーの和集合になります。

@@56@@

デフォルトでは、結果のカテゴリーは、データに現れる順序になります。カテゴリーを辞書順に並べ替えたい場合は、`sort_categories=True`引数を使います。

@@57@@

`union_categoricals`は、カテゴリーと順序の情報が同じ2つのカテゴリカルを結合する「簡単な」場合（たとえば、`append`でもできる場合）にも使えます。

@@58@@

次の例は、カテゴリーに順序があり、同一でないため、`TypeError`を送出します。

@@59@@

カテゴリーや順序が異なる、順序のあるカテゴリカルは、`ignore_order=True`引数を使うと結合できます。

@@60@@

[[api.types.union_categoricals()|union_categoricals()]]は、`CategoricalIndex`や、カテゴリカルデータを含む`Series`でも使えます。ただし、結果の配列は、必ず普通の`Categorical`になることに注意してください。

@@61@@

:::note

`union_categoricals`は、カテゴリカルを結合するときに、カテゴリーの整数のコードを割り当て直すことがあります。普通はこれで問題ありませんが、カテゴリーの正確な番号に依存している場合は注意してください。

@@62@@

:::

## データの読み書き {#getting-data-in-out}

`category` dtypeを含むデータは、`HDFStore`に書き込めます。例と注意点は[こちら](doc:user_guide/io.html#io-hdf5-categorical)を参照してください。

*Stata*形式のファイルへの書き込みと、ファイルからの読み込みもできます。例と注意点は[こちら](doc:user_guide/io.html#io-stata-categorical)を参照してください。

CSVファイルに書き込むとデータが変換され、カテゴリカルについての情報（カテゴリーと順序）は実質的にすべて失われます。そのため、CSVファイルを読み戻した場合は、関係する列を`category`に変換し直し、正しいカテゴリーとその順序を割り当てる必要があります。

@@63@@

`to_sql`でSQLデータベースに書き込む場合も同じです。

## 欠損データ {#missing-data}

pandasは、主に`np.nan`の値を使って欠損データを表します。デフォルトでは、計算に含まれません。[欠損データの扱い](doc:user_guide/missing_data.html#missing-data)を参照してください。

欠損値は、Categoricalの`categories`に含めるべきでは**なく**、`values`だけに含めてください。NaNはほかの値とは異なり、いつでも現れうるものと理解されています。Categoricalの`codes`を扱う場合、欠損値のコードは必ず`-1`になります。

@@64@@

[[Series.isna()|isna()]]、[[Series.fillna()|fillna()]]、[[Series.dropna()|dropna()]]などの欠損データを扱うメソッドは、すべて普通どおりに動作します。

@@65@@

## Rの`factor`との違い {#differences-to-r-s-factor}

Rのfactor関数とは、次のような違いがあります。

- Rの`levels`は`categories`と呼ばれる
- Rの`levels`は必ず文字列型だが、pandasの`categories`はどのdtypeにもできる
- 作成時にラベルを指定することはできない。後で`s.cat.rename_categories(new_labels)`を使う
- Rの`factor`関数とは違い、カテゴリカルデータだけを入力として新しいカテゴリカルのSeriesを作っても、使われていないカテゴリーは*取り除かれず*、渡したものと等しい新しいカテゴリカルのSeriesが作られる
- Rでは`levels`（pandasの`categories`）に欠損値を含められる。pandasでは`NaN`のカテゴリーは使えないが、`values`に欠損値が含まれるのはかまわない

## 注意点 {#gotchas}

### メモリの使用量 {#memory-usage}

`Categorical`のメモリの使用量は、カテゴリーの数*と大きさ*に、データの長さを加えたものに比例します。一方、`object` dtypeは、オブジェクトの大きさとデータの長さの積に比例します。

@@66@@

:::note

カテゴリーの数がデータの長さに近づくと、`Categorical`は、同じ内容の`object` dtypeの表現とほぼ同じか、それ以上のメモリを使います。

@@67@@

:::

### `Categorical`は`numpy`の配列ではない {#categorical-is-not-a-numpy-array}

現在、カテゴリカルデータと元の`Categorical`は、低レベルのNumPy配列のdtypeではなく、Pythonのオブジェクトとして実装されています。これにより、いくつかの問題が生じます。

NumPy自体は、新しい`dtype`を知りません。

@@68@@

dtypeの比較は動作します。

@@69@@

Seriesにカテゴリカルデータが含まれるかどうかを調べるには、`hasattr(s, 'cat')`を使います。

@@70@@

`category`型の`Series`に対するNumPyの関数は、動作しないのが正しい動作です。（`.categories`が数値の場合でも）`Categorical`は数値データではないからです。

@@71@@

:::note

このような関数が動作した場合は、[https://github.com/pandas-dev/pandas](https://github.com/pandas-dev/pandas)にバグを報告してください！

:::

### applyでのdtype {#dtype-in-apply}

現在のpandasは、apply関数の中でdtypeを保ちません。行に沿って適用すると、`object` `dtype`の`Series`を受け取ります（行を取得するのと同じです。1つの要素を取得すると基本的な型が返ります）。列に沿って適用した場合も、objectに変換されます。`NaN`の値は影響を受けません。関数を適用する前に、`fillna`を使って欠損値を処理できます。

@@72@@

### カテゴリカルインデックス {#categorical-index}

`CategoricalIndex`は、重複のあるインデックス指定に役立つ種類のインデックスです。これは`Categorical`を包む入れ物で、重複する要素が多いインデックスの効率的なインデックス指定と保存を可能にします。もっと詳しい説明は、[高度なインデックス指定のドキュメント](doc:user_guide/advanced.html#advanced-categoricalindex)を参照してください。

インデックスを設定すると、`CategoricalIndex`が作られます。

@@73@@
