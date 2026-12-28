# データ構造入門

まず、pandasの基本的なデータ構造の概要を、網羅的ではなく手短に紹介します。データ型、インデックス指定、軸のラベル付け、整列についての基本的な動作は、すべてのオブジェクトに共通です。始めるにあたって、NumPyをインポートし、pandasを名前空間に読み込みます。

@@1@@

根本にあるのは、**データの整列が本質的に備わっている**ことです。ラベルとデータの結び付きは、明示的に切らない限り切れません。

データ構造を簡単に紹介した後、機能とメソッドの大きな分類を、それぞれ別の節で説明します。

## Series {#series}

[[Series]]は、任意のデータ型（整数、文字列、浮動小数点数、Pythonオブジェクトなど）を保持できる、ラベル付きの1次元配列です。軸のラベルをまとめて**インデックス**と呼びます。[[Series]]を作る基本的な方法は、次の呼び出しです。

@@2@@

`data`には、さまざまなものを渡せます。

- Pythonの辞書
- ndarray
- スカラー値（5など）

渡す**index**は、軸のラベルのリストです。コンストラクターの動作は、**data**の型によって変わります。

### ndarrayから作る {#from-ndarray}

`data`がndarrayの場合、**index**の長さは**data**と同じでなければなりません。インデックスを渡さないと、`[0, ..., len(data) - 1]`という値のインデックスが作られます。

@@3@@

:::note

pandasは、重複するインデックスの値に対応しています。重複するインデックスの値に対応していない操作をしようとすると、その時点で例外が送出されます。

:::

### 辞書から作る {#from-dict}

[[Series]]は、辞書から作れます。

@@4@@

インデックスを渡すと、インデックスのラベルに対応するデータの値が取り出されます。

@@5@@

:::note

NaN（not a number）は、pandasで使われる標準的な欠損データの目印です。

:::

### スカラー値から作る {#from-scalar-value}

`data`がスカラー値の場合、**index**の長さに合わせて値が繰り返されます。**index**を渡さないと、デフォルトで`RangeIndex(1)`になります。

@@6@@

### Seriesはndarrayに似ている {#series-is-ndarray-like}

[[Series]]は[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)とよく似た動作をし、ほとんどのNumPy関数に引数として渡せます。ただし、スライスなどの操作では、インデックスもスライスされます。

@@7@@

:::note

`s.iloc[[4, 3, 1]]`のような配列によるインデックス指定は、[インデックス指定の節](doc:user_guide/indexing.html#indexing)で説明します。

:::

NumPy配列と同じように、pandasの[[Series]]も1つの[[Series.dtype|dtype]]を持ちます。

@@8@@

多くの場合、これはNumPyのdtypeです。ただし、pandasとサードパーティのライブラリは、NumPyの型システムをいくつかの点で拡張しています。その場合、dtypeは[[api.extensions.ExtensionDtype|ExtensionDtype]]になります。pandasの中の例には、[カテゴリカルデータ](doc:user_guide/categorical.html#categorical)や[NULL許容整数データ型](doc:user_guide/integer_na.html#integer-na)があります。詳しくは[dtype](doc:user_guide/basics.html#basics-dtypes)を参照してください。

[[Series]]の元になっている実際の配列が必要な場合は、[[Series.array]]を使います。

@@9@@

配列へのアクセスは、インデックスなしで操作を行う必要がある場合（たとえば、[自動的な整列](#data-alignment-and-arithmetic)を無効にする場合）に役立ちます。

[[Series.array]]は、必ず[[api.extensions.ExtensionArray|ExtensionArray]]になります。簡単に言うと、ExtensionArrayは、[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html)のような1つ以上の*具体的な*配列を包む薄いラッパーです。pandasは、[[api.extensions.ExtensionArray|ExtensionArray]]を受け取って、[[Series]]や[[DataFrame]]の列に格納できます。詳しくは[dtype](doc:user_guide/basics.html#basics-dtypes)を参照してください。

[[Series]]はndarrayに似ていますが、*本物の*ndarrayが必要な場合は、[[Series.to_numpy()]]を使います。

@@10@@

[[Series]]の元が[[api.extensions.ExtensionArray|ExtensionArray]]であっても、[[Series.to_numpy()]]はNumPyのndarrayを返します。

### Seriesは辞書に似ている {#series-is-dict-like}

[[Series]]は、インデックスのラベルで値を取得したり設定したりできる点で、固定長の辞書にも似ています。

@@11@@

ラベルがインデックスに含まれていない場合は、例外が送出されます。

@@12@@

[[Series.get()]]メソッドを使うと、存在しないラベルに対して、Noneまたは指定したデフォルト値が返ります。

@@13@@

これらのラベルには、[属性](doc:user_guide/indexing.html#indexing-attribute-access)としてもアクセスできます。

### Seriesのベクトル化した操作とラベルの整列 {#vectorized-operations-and-label-alignment-with-series}

NumPy配列をそのまま扱うとき、普通は、値を1つずつループで処理する必要はありません。pandasの[[Series]]を扱うときも同じです。[[Series]]は、ndarrayを受け取るほとんどのNumPyメソッドにも渡せます。

@@14@@

[[Series]]とndarrayの大きな違いは、[[Series]]どうしの演算では、ラベルをもとにデータが自動的に整列されることです。そのため、計算に使う[[Series]]のラベルが同じかどうかを気にせずに、計算を書けます。

@@15@@

整列していない[[Series]]どうしの演算の結果は、使われたインデックスの**和集合**を持ちます。どちらかの[[Series]]にラベルが見つからない場合、結果は欠損値`NaN`になります。データの整列を明示的に行わずにコードを書けるので、対話的なデータ分析や研究の自由度と柔軟性が大きく高まります。ラベル付きデータを扱う関連ツールの大多数とpandasを分けるのが、pandasのデータ構造に組み込まれたこの整列機能です。

:::note

一般に、インデックスの異なるオブジェクトどうしの演算のデフォルトの結果は、情報が失われるのを避けるために、インデックスの**和集合**になるようにしました。データが欠損していても、インデックスのラベルがあることは、普通、計算の一部として重要な情報です。もちろん、**dropna**関数を使って、欠損データのあるラベルを取り除くこともできます。

:::

### name属性 {#name-attribute}

[[Series]]には`name`属性もあります。

@@16@@

[[Series]]の`name`は、多くの場合、自動的に設定されます。特に、[[DataFrame]]から1つの列を選択すると、`name`に列ラベルが設定されます。

[[Series.rename()|pandas.Series.rename()]]メソッドで、[[Series]]の名前を変えられます。

@@17@@

`s`と`s2`は、別のオブジェクトを指すことに注意してください。

## DataFrame {#dataframe}

[[DataFrame]]は、列ごとに異なる型を持てる、ラベル付きの2次元データ構造です。表計算ソフトのシートやSQLのテーブル、またはSeriesオブジェクトの辞書のようなものと考えられます。一般に、pandasで最もよく使われるオブジェクトです。Seriesと同じように、DataFrameもさまざまな種類の入力を受け付けます。

- 1次元のndarray、リスト、辞書、または[[Series]]の辞書
- 2次元のnumpy.ndarray
- [構造化配列またはレコード配列](https://numpy.org/doc/stable/user/basics.rec.html)
- [[Series]]
- 別の[[DataFrame]]

データと一緒に、**index**（行ラベル）と**columns**（列ラベル）の引数も渡せます。インデックスや列を渡すと、できあがるDataFrameのインデックスや列は、必ずそのとおりになります。したがって、Seriesの辞書と特定のインデックスを渡すと、渡したインデックスに一致しないデータはすべて捨てられます。

軸のラベルを渡さないと、常識的な規則に基づいて入力データから作られます。

### Seriesの辞書または辞書の辞書から作る {#from-dict-of-series-or-dicts}

結果の**インデックス**は、各Seriesのインデックスの**和集合**になります。入れ子の辞書がある場合は、先にSeriesに変換されます。列を渡さないと、辞書のキーを順に並べたリストが列になります。

@@18@@

行と列のラベルには、それぞれ**index**属性と**columns**属性でアクセスできます。

:::note

データの辞書と一緒に特定の列の組を渡すと、渡した列が辞書のキーより優先されます。

:::

@@19@@

### ndarrayまたはリストの辞書から作る {#from-dict-of-ndarrays-lists}

すべてのndarrayの長さが同じでなければなりません。インデックスを渡す場合は、その長さも配列と同じでなければなりません。インデックスを渡さないと、結果は`range(n)`になります。`n`は配列の長さです。

@@20@@

### 構造化配列またはレコード配列から作る {#from-structured-or-record-array}

この場合は、配列の辞書とまったく同じように扱われます。

@@21@@

:::note

DataFrameは、2次元のNumPyのndarrayとまったく同じように動作することを意図していません。

:::

### 辞書のリストから作る {#from-a-list-of-dicts}

@@22@@

### タプルの辞書から作る {#from-a-dict-of-tuples}

タプルの辞書を渡すと、MultiIndexを持つフレームが自動的に作られます。

@@23@@

### Seriesから作る {#from-a-series}

結果は、入力のSeriesと同じインデックスを持ち、列が1つのDataFrameになります。列名は、ほかの列名を指定しない場合に限り、Seriesの元の名前になります。

@@24@@

### 名前付きタプルのリストから作る {#from-a-list-of-namedtuples}

リストの最初の`namedtuple`のフィールド名が、[[DataFrame]]の列になります。残りの名前付きタプル（またはタプル）は単純に展開され、その値が[[DataFrame]]の行に入ります。すべて、最初の`namedtuple`と同じ長さでなければなりません。長さの異なるものを渡すことは非推奨です。

@@25@@

### データクラスのリストから作る {#from-a-list-of-dataclasses}

[PEP 557](https://www.python.org/dev/peps/pep-0557)で導入されたデータクラスを、DataFrameのコンストラクターに渡せます。データクラスのリストを渡すのは、辞書のリストを渡すのと同じです。

リストの値はすべてデータクラスでなければならないことに注意してください。リストに異なる型が混ざっていると、`TypeError`になります。

@@26@@

**欠損データ**

欠損データを含むDataFrameを作るには、`np.nan`で欠損値を表します。または、DataFrameのコンストラクターのdata引数に`numpy.MaskedArray`を渡すと、マスクされた要素が欠損値とみなされます。詳しくは[欠損データ](doc:user_guide/missing_data.html#missing-data)を参照してください。構造化dtypeのマスク配列には対応していないことに注意してください。そこからDataFrameを作ろうとすると、エラーが送出されます。

### 別のコンストラクター {#alternate-constructors}

**DataFrame.from_dict**

[[DataFrame.from_dict()]]は、辞書の辞書、または配列のようなシーケンスの辞書を受け取り、DataFrameを返します。`orient`引数を除いて、[[DataFrame]]コンストラクターと同じように動作します。`orient`はデフォルトで`'columns'`ですが、辞書のキーを行ラベルとして使うために`'index'`に設定できます。

@@27@@

`orient='index'`を渡すと、キーが行ラベルになります。この場合は、列名も渡せます。

@@28@@

**DataFrame.from_records**

[[DataFrame.from_records()]]は、タプルのリストか、構造化dtypeのndarrayを受け取ります。通常の[[DataFrame]]コンストラクターと同じように動作しますが、できあがるDataFrameのインデックスを、構造化dtypeの特定のフィールドにできます。

@@29@@

### 列の選択、追加、削除 {#column-selection-addition-deletion}

[[DataFrame]]は、意味の上では、同じインデックスを持つ[[Series]]オブジェクトの辞書のように扱えます。列の取得、設定、削除には、対応する辞書の操作と同じ構文を使います。

@@30@@

列は、辞書と同じように、削除（del）したり取り出し（pop）たりできます。

@@31@@

スカラー値を挿入すると、その値が列全体に行き渡ります。

@@32@@

[[DataFrame]]と同じインデックスを持たない[[Series]]を挿入すると、DataFrameのインデックスに合わせられます。

@@33@@

ndarrayをそのまま挿入できますが、長さはDataFrameのインデックスの長さと一致していなければなりません。

デフォルトでは、列は末尾に挿入されます。[[DataFrame.insert()]]を使うと、列の特定の位置に挿入できます。

@@34@@

### メソッドチェーンの中で新しい列を代入する {#assigning-new-columns-in-method-chains}

[dplyr](https://dplyr.tidyverse.org/reference/mutate.html)の`mutate`に着想を得て、DataFrameには[[DataFrame.assign()|assign()]]メソッドがあります。既存の列をもとに、新しい列を簡単に作れます。

@@35@@

上の例では、あらかじめ計算した値を挿入しました。代入先のDataFrameに対して評価される、引数が1つの関数を渡すこともできます。

@@36@@

または、[[col()|pandas.col()]]を使います。

@@37@@

[[DataFrame.assign()|assign()]]は**必ず**データのコピーを返し、元のDataFrameは変更しません。

挿入する値そのものではなく呼び出し可能オブジェクトを渡すのは、手元にDataFrameへの参照がないときに役立ちます。操作のチェーンの中で[[DataFrame.assign()|assign()]]を使うときによくあることです。たとえば、がく片の長さ（Sepal Length）が5より大きい観測だけにDataFrameを絞り込み、比を計算して、グラフにできます。

@@38@@

関数を渡しているので、関数は代入先のDataFrameに対して計算されます。重要なのは、このDataFrameが、がく片の長さが5より大きい行に絞り込まれたものだという点です。先に絞り込みが行われ、次に比が計算されます。これは、*絞り込んだ*DataFrameへの参照が手元にない例です。

[[DataFrame.assign()|assign()]]の関数シグネチャは、単に`**kwargs`です。キーは新しいフィールドの列名で、値は、挿入する値（[[Series]]やNumPy配列など）か、[[DataFrame]]に対して呼び出される引数が1つの関数です。新しい値を挿入した、元の[[DataFrame]]の*コピー*が返ります。

`**kwargs`の順序は保たれます。そのため、*依存する*代入ができます。`**kwargs`の後のほうの式から、同じ[[DataFrame.assign()|assign()]]の中で先に作った列を参照できます。

@@39@@

2つ目の式の`x['C']`は、新しく作られた列を参照します。これは`dfa['A'] + dfa['B']`と同じです。

### メソッドチェーンの中で列を選択する {#selecting-columns-in-method-chains}

[[DataFrame.select()]]は、`[]`による選択と同じように、指定した列を持つDataFrameを返します。ただし、メソッドなので、チェーンの中で自然に組み合わせられます。列は、個別の引数としても、1つのリストとしても指定できます。

@@40@@

[[col()|pandas.col()]]の式や、キーワード引数として渡した呼び出し可能オブジェクトで、列を計算することもできます。位置引数の式では元の列の名前が保たれ、キーワード引数では結果の列に名前が付きます。

@@41@@

[[DataFrame.assign()|assign()]]と同じように、後のほうの引数から、同じ呼び出しの中で先に計算した列を参照できます。ただし、結果に含まれるのは、要求した列だけです。

@@42@@

詳しくは[selectメソッド](doc:user_guide/indexing.html#indexing-select)を参照してください。

### インデックス指定と選択 {#indexing-selection}

インデックス指定の基本は次のとおりです。

| 操作 | 構文 | 結果 |
| --- | --- | --- |
| 列を選択する | `df[col]` | Series |
| ラベルで行を選択する | `df.loc[label]` | Series |
| 整数の位置で行を選択する | `df.iloc[loc]` | Series |
| 行をスライスする | `df[5:10]` | DataFrame |
| ブールベクトルで行を選択する | `df[bool_vec]` | DataFrame |

たとえば行を選択すると、[[DataFrame]]の列をインデックスとする[[Series]]が返ります。

@@43@@

ラベルに基づく高度なインデックス指定とスライスについて詳しくは、[インデックス指定の節](doc:user_guide/indexing.html#indexing)を参照してください。新しいラベルの組に合わせる再インデックスの基本は、[再インデックスの節](doc:user_guide/basics.html#basics-reindexing)で説明します。

### データの整列と算術演算 {#data-alignment-and-arithmetic}

[[DataFrame]]オブジェクトどうしのデータは、**列とインデックス（行ラベル）の両方**で自動的に整列されます。ここでも、結果のオブジェクトは、列ラベルと行ラベルの和集合を持ちます。

@@44@@

[[DataFrame]]と[[Series]]の間で演算すると、デフォルトでは、[[Series]]の**インデックス**が[[DataFrame]]の**列**に整列され、行ごとに[ブロードキャスト](https://numpy.org/doc/stable/user/basics.broadcasting.html)されます。例を示します。

@@45@@

対応付けとブロードキャストの動作を明示的に制御するには、[柔軟な二項演算](doc:user_guide/basics.html#basics-binop)の節を参照してください。

スカラーとの算術演算は、要素ごとに行われます。

@@46@@

ブール演算子も、要素ごとに働きます。

@@47@@

### 転置 {#transposing}

転置するには、ndarrayと同じように、`T`属性か[[DataFrame.transpose()]]を使います。

@@48@@

### DataFrameとNumPy関数の相互運用 {#dataframe-interoperability-with-numpy-functions}

ほとんどのNumPy関数は、[[Series]]や[[DataFrame]]に対して直接呼び出せます。

@@49@@

[[DataFrame]]は、ndarrayの代わりにそのまま使えることを意図したものではありません。インデックス指定の意味やデータモデルが、n次元配列とはかなり異なるところがあるからです。

[[Series]]は`__array_ufunc__`を実装しているので、NumPyの[ユニバーサル関数](https://numpy.org/doc/stable/reference/ufuncs.html)と一緒に使えます。

ufuncは、[[Series]]の元になっている配列に適用されます。

@@50@@

複数の[[Series]]をufuncに渡すと、演算の前に整列されます。

ライブラリのほかの部分と同じように、pandasは、複数の入力を持つufuncでも、ラベル付きの入力を自動的に整列します。たとえば、ラベルの順序が異なる2つの[[Series]]に[`numpy.remainder()`](https://numpy.org/doc/stable/reference/generated/numpy.remainder.html)を使うと、演算の前に整列されます。

@@51@@

いつものように、2つのインデックスの和集合が取られ、重ならない値は欠損値で埋められます。

@@52@@

二項のufuncを[[Series]]と[[Index]]に適用すると、[[Series]]の実装が優先され、[[Series]]が返ります。

@@53@@

NumPyのufuncは、ndarray以外の配列を元にした[[Series]]（たとえば[[arrays.SparseArray]]。[疎データの計算](doc:user_guide/sparse.html#sparse-calculation)を参照）にも安全に適用できます。可能な場合は、元のデータをndarrayに変換せずにufuncが適用されます。

### コンソールでの表示 {#console-display}

非常に大きな[[DataFrame]]は、コンソールに表示するときに省略されます。[[DataFrame.info()|info()]]で要約を表示することもできます（**baseball**データセットは、Rの**plyr**パッケージのものです）。

@@54@@

一方、[[DataFrame.to_string()]]を使うと、[[DataFrame]]を表の形で表した文字列が返ります。ただし、コンソールの幅に収まるとは限りません。

@@55@@

幅の広いDataFrameは、デフォルトでは複数の行に分けて表示されます。

@@56@@

`display.width`オプションを設定すると、1行に表示する幅を変えられます。

@@57@@

`display.max_colwidth`を設定すると、各列の最大幅を調整できます。

@@58@@

`expand_frame_repr`オプションで、この機能を無効にすることもできます。無効にすると、表が1つのブロックとして表示されます。

### DataFrameの列への属性アクセスとIPythonの補完 {#dataframe-column-attribute-access-and-ipython-completion}

[[DataFrame]]の列ラベルがPythonの変数名として有効なら、その列に属性のようにアクセスできます。

@@59@@

列は[IPython](https://ipython.org)の補完の仕組みにもつながっているので、タブ補完できます。

@@60@@
