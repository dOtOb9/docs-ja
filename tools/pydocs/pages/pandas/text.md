# テキストデータの扱い

:::note[バージョン3.0で変更]

文字列の推測と動作は、pandas 3.0で大きく変わりました。[文字列の移行ガイド](doc:user_guide/migration.html#string-migration-guide)を参照してください。

:::

## テキストのデータ型 {#text-data-types}

pandasでテキストデータを保存する方法は2つあります。

1. 拡張型[[StringDtype]]
2. NumPyの`object` dtype

テキストデータの保存には、`dtype="str"`という別名（文字列のdtypeが推測されるときのデフォルト）で[[StringDtype]]を使うことをおすすめします。詳しくは後で説明します。

pandas 1.0より前は、`object` dtypeしか選べませんでした。これには多くの問題がありました。

1. `object` dtypeの配列には、文字列と文字列でないものを、誤って*混ぜて*保存できてしまいます。専用のdtypeがあるほうがよいです。
2. `object` dtypeでは、[[DataFrame.select_dtypes()]]のような、dtypeごとの操作がうまく働きません。テキスト*だけ*を選択し、テキストでないobject dtypeの列を除外する、明確な方法がありません。
3. コードを読むとき、`object` dtypeの配列の内容は、`'string'`ほど明確ではありません。

PyArrowを保存先として[[StringDtype]]を使うと（後述）、`object` dtypeの配列と比べて、特定の操作のメモリと時間が大きく改善されます。PyArrowを保存先として使わない場合、[[StringDtype]]の性能は`object`とほぼ同じです。この場合についても、将来の改良で[[StringDtype]]の性能が大きく上がり、メモリのオーバーヘッドが減ると見込んでいます。

:::note[バージョン3.0で変更]

pandasが文字列の集まりのdtypeを推測するときのデフォルトは、`dtype='str'`になりました。NAの値には`np.nan`が使われます。PyArrowがインストールされていればPyArrowの文字列の配列に、インストールされていなければNumPyの`object`配列に基づきます。

:::

@@1@@

## `StringDtype`の明示的な指定 {#specifying-stringdtype-explicitly}

dtypeを明示的に指定したい場合は、一般に、NAの値を`np.nan`にしたければ別名`dtype="str"`を、`pd.NA`にしたければ別名`dtype="string"`を使うことをおすすめします。

@@2@@

どちらの別名を指定しても、文字列でないデータは文字列に変換されます。

@@3@@

既存のpandasのデータから変換することもできます。

@@4@@

ただし、使える[[StringDtype]]の種類は4つあります。詳しくは、下の[StringDtypeの4つの種類](#the-four-stringdtype-variants)の節を参照してください。

## 文字列メソッド {#string-methods}

SeriesとIndexには、配列の各要素を簡単に操作できる、文字列処理のメソッドがそろっています。おそらく最も重要なのは、これらのメソッドが欠損値/NAの値を自動的に除外することです。`str`属性からアクセスでき、一般に、対応する（スカラーの）組み込みの文字列メソッドと同じ名前が付いています。

@@5@@

@@6@@

Indexの文字列メソッドは、DataFrameの列を整えたり変換したりするのに特に役立ちます。たとえば、列名の前後に空白があることがあります。

@@7@@

`df.columns`はIndexオブジェクトなので、`.str`アクセサーを使えます。

@@8@@

これらの文字列メソッドを使って、必要に応じて列名を整えられます。ここでは、前後の空白を取り除き、すべての名前を小文字にし、残った空白をアンダースコアに置き換えます。

@@9@@

:::note

多くの要素が繰り返されている`Series`がある場合（つまり、`Series`の重複しない要素の数が、`Series`の長さよりずっと小さい場合）は、元の`Series`を`category`型に変換してから、`.str.<method>`や`.dt.<property>`を使うほうが速いことがあります。性能の違いは、`category`型の`Series`では、文字列の操作が`Series`の各要素ではなく`.categories`に対して行われることから生じます。

ただし、文字列の`.categories`を持つ`category`型の`Series`には、文字列型の`Series`と比べていくつかの制限があります（たとえば、文字列どうしを足せません。`s`が`category`型の`Series`の場合、`s + " " + s`は動作しません）。また、`list`型の要素を操作する`.str`のメソッドは、このような`Series`では使えません。

:::

:::warning

Seriesの型は推測され、使える型（つまり文字列）のうちの1つになります。

一般に、`.str`アクセサーは文字列だけに使うことを想定しています。ごくわずかな例外を除いて、ほかの使い方には対応しておらず、将来使えなくなる可能性があります。

:::

## 文字列の分割と置換 {#splitting-and-replacing-strings}

`split`のようなメソッドは、リストのSeriesを返します。

@@10@@

分割したリストの要素には、`get`や`[]`表記を使ってアクセスできます。

@@11@@

`expand`を使うと、簡単に展開してDataFrameを返せます。

@@12@@

元の`Series`が[[StringDtype]]の場合、出力の列もすべて[[StringDtype]]になります。

分割の回数を制限することもできます。

@@13@@

`rsplit`は`split`に似ていますが、逆方向、つまり文字列の末尾から先頭に向かって動作します。

@@14@@

`replace`では、[正規表現](https://docs.python.org/ja/3/library/re.html)を使うこともできます。

@@15@@

:::note[バージョン2.0で変更]

`regex=True`の場合、1文字のパターンも正規表現として扱われるようになりました。

:::

@@16@@

（[`str.replace()`](https://docs.python.org/ja/3/library/stdtypes.html#str.replace)と同じように）文字列をそのまま置換したい場合は、各文字をエスケープする代わりに、省略可能な`regex`引数を`False`に設定できます。この場合、`pat`と`repl`はどちらも文字列でなければなりません。

@@17@@

`replace`メソッドには、置換する値として呼び出し可能オブジェクトも渡せます。[`re.sub()`](https://docs.python.org/ja/3/library/re.html#re.sub)を使って、すべての`pat`に対して呼び出されます。呼び出し可能オブジェクトは、1つの位置引数（正規表現のオブジェクト）を受け取り、文字列を返すものにします。

@@18@@

`replace`メソッドには、パターンとして、[`re.compile()`](https://docs.python.org/ja/3/library/re.html#re.compile)でコンパイルした正規表現オブジェクトも渡せます。フラグは、すべてコンパイルした正規表現オブジェクトに含めておきます。

@@19@@

コンパイルした正規表現オブジェクトを使って`replace`を呼び出すときに`flags`引数を渡すと、`ValueError`が送出されます。

@@20@@

`removeprefix`と`removesuffix`の効果は、[Python 3.9](https://docs.python.org/ja/3/library/stdtypes.html#str.removeprefix)で追加された`str.removeprefix`と`str.removesuffix`と同じです。

@@21@@

## 連結 {#concatenation}

`Series`や`Index`を、それ自体やほかのものと連結する方法はいくつかあります。どれも[[Series.str.cat()|cat()]]、または`Index.str.cat`に基づいています。

### 1つのSeriesを1つの文字列に連結する {#concatenating-a-single-series-into-a-string}

`Series`（または`Index`）の内容を連結できます。

@@22@@

区切り文字のキーワード`sep`を指定しない場合、デフォルトは空文字列`sep=''`になります。

@@23@@

デフォルトでは、欠損値は無視されます。`na_rep`を使うと、欠損値を表す文字列を指定できます。

@@24@@

### Seriesとリストのようなものを連結してSeriesにする {#concatenating-a-series-and-something-list-like-into-a-series}

[[Series.str.cat()|cat()]]の最初の引数には、呼び出し元の`Series`（または`Index`）と長さが一致すれば、リストのようなオブジェクトを渡せます。

@@25@@

`na_rep`を指定し*ない*限り、どちらかに欠損値があると、結果も欠損値になります。

@@26@@

### Seriesと配列のようなものを連結してSeriesにする {#concatenating-a-series-and-something-array-like-into-a-series}

`others`引数には、2次元のものも渡せます。この場合、行の数は、呼び出し元の`Series`（または`Index`）の長さと一致しなければなりません。

@@27@@

### Seriesとインデックスを持つオブジェクトを整列しながら連結してSeriesにする {#concatenating-a-series-and-an-indexed-object-into-a-series-with-alignment}

`Series`や`DataFrame`との連結では、`join`キーワードを設定して、連結の前にインデックスを整列できます。

@@28@@

`join`には、通常のオプション（`'left'`、`'outer'`、`'inner'`、`'right'`のどれか）を使えます。特に、整列を行えば、長さが一致している必要はなくなります。

@@29@@

`others`が`DataFrame`の場合も、同じ整列を使えます。

@@30@@

### Seriesと多くのオブジェクトを連結してSeriesにする {#concatenating-a-series-and-many-objects-into-a-series}

複数の配列のようなもの（具体的には、`Series`、`Index`、1次元の`np.ndarray`）を、リストのような入れ物（イテレーター、`dict`のビューなども含みます）に入れて渡せます。

@@31@@

渡したリストのようなものの中の、インデックスを持たない要素（`np.ndarray`など）は、すべて、呼び出し元の`Series`（または`Index`）と長さが一致しなければなりません。しかし、`Series`と`Index`の長さは、（`join=None`で整列を無効にしない限り）任意でかまいません。

@@32@@

異なるインデックスを含むリストのような`others`に`join='right'`を使うと、これらのインデックスの和集合が、最終的な連結の基準として使われます。

@@33@@

## `.str`によるインデックス指定 {#indexing-with-str}

`[]`表記を使って、位置で直接インデックス指定できます。文字列の末尾より後ろを指定すると、結果は`NaN`になります。

@@34@@

## 部分文字列の抽出 {#extracting-substrings}

### 各文字列の最初の一致を抽出する（extract） {#extract-first-match-in-each-subject-extract}

`extract`メソッドには、少なくとも1つのキャプチャグループを持つ[正規表現](https://docs.python.org/ja/3/library/re.html)を渡します。

2つ以上のグループを持つ正規表現で抽出すると、グループごとに1列のDataFrameが返ります。

@@35@@

一致しない要素の行は、`NaN`で埋められます。そのため、`get()`でタプルにアクセスしたり、`re.match`オブジェクトを使ったりしなくても、雑然とした文字列のSeriesを、整った、またはもっと役に立つ文字列の、同じインデックスを持つSeriesやDataFrameに「変換」できます。一致するものがなく、結果が`NaN`だけの場合でも、結果のdtypeは必ずobjectになります。

次のような名前付きのグループや、

@@36@@

次のような省略可能なグループも使えます。

@@37@@

正規表現のキャプチャグループに名前があれば、列名として使われます。なければ、キャプチャグループの番号が使われることに注意してください。

1つのグループを持つ正規表現で抽出すると、`expand=True`の場合は、1列の`DataFrame`が返ります。

@@38@@

`expand=False`の場合は、Seriesが返ります。

@@39@@

ちょうど1つのキャプチャグループを持つ正規表現を使って`Index`で呼び出すと、`expand=True`の場合は、1列の`DataFrame`が返ります。

@@40@@

`expand=False`の場合は、`Index`が返ります。

@@41@@

2つ以上のキャプチャグループを持つ正規表現を使って`Index`で呼び出すと、`expand=True`の場合は、`DataFrame`が返ります。

@@42@@

`expand=False`の場合は、`ValueError`が送出されます。

@@43@@

次の表は、`extract(expand=False)`の動作をまとめたものです（最初の列は入力、最初の行は正規表現のグループの数を示します）。

|  | 1グループ | 2グループ以上 |
| --- | --- | --- |
| Index | Index | ValueError |
| Series | Series | DataFrame |

### 各文字列のすべての一致を抽出する（extractall） {#extract-all-matches-in-each-subject-extractall}

最初の一致だけを返す`extract`とは違い、

@@44@@

`extractall`メソッドは、すべての一致を返します。`extractall`の結果は、必ず行に`MultiIndex`を持つ`DataFrame`になります。`MultiIndex`の最後のレベルには`match`という名前が付き、文字列の中での順序を示します。

@@45@@

Seriesの各文字列にちょうど1つの一致がある場合、

@@46@@

`extractall(pat).xs(0, level='match')`は、`extract(pat)`と同じ結果になります。

@@47@@

`Index`でも`.str.extractall`を使えます。デフォルトのインデックス（0から始まるもの）を持つ`Series.str.extractall`と同じ結果の`DataFrame`が返ります。

@@48@@

## パターンに一致する、またはパターンを含む文字列の検査 {#testing-for-strings-that-match-or-contain-a-pattern}

要素がパターンを含むかどうかを調べられます。

@@49@@

要素がパターンに一致するかどうかも調べられます。

@@50@@

@@51@@

:::note

`match`、`fullmatch`、`contains`の違いは厳密さです。`fullmatch`は、文字列全体が正規表現に一致するかどうかを調べます。`match`は、文字列の最初の文字から始まる、正規表現の一致があるかどうかを調べます。`contains`は、文字列の中の任意の位置に、正規表現の一致があるかどうかを調べます。

これら3つの一致の方法に対応する`re`パッケージの関数は、それぞれ[re.fullmatch](https://docs.python.org/ja/3/library/re.html#re.fullmatch)、[re.match](https://docs.python.org/ja/3/library/re.html#re.match)、[re.search](https://docs.python.org/ja/3/library/re.html#re.search)です。

:::

`match`、`fullmatch`、`contains`、`startswith`、`endswith`のようなメソッドには追加の`na`引数があり、欠損値をTrueかFalseとみなすことができます。

@@52@@

## 指示変数の作成 {#creating-indicator-variables}

文字列の列からダミー変数を取り出せます。たとえば、`'|'`で区切られている場合は次のようにします。

@@53@@

文字列の`Index`でも`get_dummies`を使え、`MultiIndex`が返ります。

@@54@@

[[get_dummies()]]も参照してください。

## 動作の違い {#behavior-differences}

動作の違いは、主にNAの値の種類によって生じます。

### NAの値が`np.nan`の`StringDtype` {#stringdtype-with-np-nan-na-values}

1. `dtype="object"`と同じように、**整数**を出力する[文字列アクセサーのメソッド](doc:reference/series.html#api-series-str)は、NAの値があるかどうかによって、dtypeがintかfloatのNumPy配列を返します。**ブール値**を出力するメソッドは、dtypeがboolのNumPy配列を返し、NAの値は`False`になります。

   @@55@@

   NAの値がある場合、出力のdtypeはfloat64になります。しかし、**ブール値**の出力では、NAの値に対する結果は`False`になります。

   @@56@@

2. [[Series.str.decode()]]のような一部の文字列メソッドは使えません。元の配列に入れられるのは文字列だけで、バイト列は入れられないからです。
3. 比較演算は、dtypeがboolのNumPy配列を返します。欠損値は、[`np.nan`](https://numpy.org/doc/stable/reference/constants.html#numpy.nan)と同じように、比較すると必ず等しくないと判定されます。

### NAの値が`pd.NA`の`StringDtype` {#stringdtype-with-pd-na-na-values}

1. **整数**を出力する[文字列アクセサーのメソッド](doc:reference/series.html#api-series-str)は、（NAの値があるかどうかによって）intやfloatのdtypeを返すのではなく、必ずNULL許容整数のdtypeを返します。**ブール値**を出力するメソッドは、NULL許容ブールのdtypeを返します。

   @@57@@

   どちらの出力も`Int64` dtypeです。ブール値を返すメソッドも同じです。

   @@58@@

2. [[Series.str.decode()]]のような一部の文字列メソッドは使えません。元の配列に入れられるのは文字列だけで、バイト列は入れられないからです。
3. 比較演算は、`bool` dtypeのオブジェクトではなく、[[BooleanDtype]]のオブジェクトを返します。欠損値は、[`numpy.nan`](https://numpy.org/doc/stable/reference/constants.html#numpy.nan)のように必ず等しくないと判定されるのではなく、比較演算の中で伝わります。

:::warning[重要]

このドキュメントのこの後の内容は、`'str'`、`'string'`、`object` dtypeのすべてに同じように当てはまります。

:::

## `StringDtype`の4つの種類 {#the-four-stringdtype-variants}

ユーザーが使える[[StringDtype]]の種類は4つあり、[[StringDtype]]の`storage`引数と`na_value`引数で決まります。実行時には、`StringDtype.storage`属性と`StringDtype.na_value`属性で確認できます。

### 保存先がPython、値が`np.nan` {#python-storage-with-np-nan-values}

:::note

これは、*PyArrowがインストールされていないとき*の`dtype='str'`と同じです。

:::

実装にはNumPyのobject配列が使われ、Pythonの文字列オブジェクトが直接保存されます。そのため、ここでの保存先は`'python'`と呼ばれます。この配列のNAの値は、`np.nan`として表され、`np.nan`として動作します。

@@59@@

最後の3つの値は、すべてpandasによってNAの値と推測され、`np.nan`として保存されることに注意してください。

### 保存先がPyArrow、値が`np.nan` {#pyarrow-storage-with-np-nan-values}

:::note

これは、*PyArrowがインストールされているとき*の`dtype='str'`と同じです。

:::

実装にはPyArrowの配列が使われますが、この配列のNAの値は、`np.nan`として表され、`np.nan`として動作します。

@@60@@

最後の3つの値は、すべてpandasによってNAの値と推測され、`np.nan`として保存されることに注意してください。

### 保存先がPython、値が`pd.NA` {#python-storage-with-pd-na-values}

:::note

これは、*PyArrowがインストールされていないとき*の`dtype='string'`と同じです。

:::

実装にはNumPyのobject配列が使われ、Pythonの文字列オブジェクトが直接保存されます。そのため、ここでの保存先は`'python'`と呼ばれます。この配列のNAの値は、`pd.NA`として表され、`pd.NA`として動作します。

@@61@@

最後の3つの値は、すべてpandasによってNAの値と推測され、`pd.NA`として保存されることに注意してください。

### 保存先がPyArrow、値が`pd.NA` {#pyarrow-storage-with-pd-na-values}

:::note

これは、*PyArrowがインストールされているとき*の`dtype='string'`と同じです。

:::

実装にはPyArrowの配列が使われます。この配列のNAの値は、`pd.NA`として表され、`pd.NA`として動作します。

@@62@@

最後の3つの値は、すべてpandasによってNAの値と推測され、`pd.NA`として保存されることに注意してください。

## メソッドのまとめ {#method-summary}

| メソッド | 説明 |
| --- | --- |
| [[Series.str.cat()\|cat()]] | 文字列を連結する |
| [[Series.str.split()\|split()]] | 区切り文字で文字列を分割する |
| [[Series.str.rsplit()\|rsplit()]] | 文字列の末尾から、区切り文字で文字列を分割する |
| [[Series.str.get()\|get()]] | 各要素の中をインデックス指定する（i番目の要素を取り出す） |
| [[Series.str.join()\|join()]] | Seriesの各要素の中の文字列を、渡した区切り文字でつなぐ |
| [[Series.str.get_dummies()\|get_dummies()]] | 区切り文字で文字列を分割し、ダミー変数のDataFrameを返す |
| [[Series.str.contains()\|contains()]] | 各文字列がパターンや正規表現を含むかどうかを示すブール値の配列を返す |
| [[Series.str.replace()\|replace()]] | パターン、正規表現、文字列が現れる箇所を、別の文字列か、それを渡した呼び出し可能オブジェクトの戻り値で置き換える |
| [[Series.str.removeprefix()\|removeprefix()]] | 文字列から接頭辞を取り除く。文字列が接頭辞で始まる場合にだけ取り除く |
| [[Series.str.removesuffix()\|removesuffix()]] | 文字列から接尾辞を取り除く。文字列が接尾辞で終わる場合にだけ取り除く |
| [[Series.str.repeat()\|repeat()]] | 値を繰り返す（`s.str.repeat(3)`は`x * 3`と同じ） |
| [[Series.str.pad()\|pad()]] | 文字列の端に空白を追加する |
| [[Series.str.center()\|center()]] | `str.center`と同じ |
| [[Series.str.ljust()\|ljust()]] | `str.ljust`と同じ |
| [[Series.str.rjust()\|rjust()]] | `str.rjust`と同じ |
| [[Series.str.zfill()\|zfill()]] | `str.zfill`と同じ |
| [[Series.str.wrap()\|wrap()]] | 長い文字列を、指定した幅より短い行に分割する |
| [[Series.str.slice()\|slice()]] | Seriesの各文字列をスライスする |
| [[Series.str.slice_replace()\|slice_replace()]] | 各文字列のスライスを、渡した値で置き換える |
| [[Series.str.count()\|count()]] | パターンが現れる回数を数える |
| [[Series.str.startswith()\|startswith()]] | 各要素に対する`str.startswith(pat)`と同じ |
| [[Series.str.endswith()\|endswith()]] | 各要素に対する`str.endswith(pat)`と同じ |
| [[Series.str.findall()\|findall()]] | 各文字列について、パターンや正規表現が現れるすべての箇所のリストを求める |
| [[Series.str.match()\|match()]] | 各要素に対して`re.match`を呼び出し、一致したグループをリストとして返す |
| [[Series.str.extract()\|extract()]] | 各要素に対して`re.search`を呼び出し、要素ごとに1行、正規表現のキャプチャグループごとに1列のDataFrameを返す |
| [[Series.str.extractall()\|extractall()]] | 各要素に対して`re.findall`を呼び出し、一致ごとに1行、正規表現のキャプチャグループごとに1列のDataFrameを返す |
| [[Series.str.len()\|len()]] | 文字列の長さを求める |
| [[Series.str.strip()\|strip()]] | `str.strip`と同じ |
| [[Series.str.rstrip()\|rstrip()]] | `str.rstrip`と同じ |
| [[Series.str.lstrip()\|lstrip()]] | `str.lstrip`と同じ |
| [[Series.str.partition()\|partition()]] | `str.partition`と同じ |
| [[Series.str.rpartition()\|rpartition()]] | `str.rpartition`と同じ |
| [[Series.str.lower()\|lower()]] | `str.lower`と同じ |
| [[Series.str.casefold()\|casefold()]] | `str.casefold`と同じ |
| [[Series.str.upper()\|upper()]] | `str.upper`と同じ |
| [[Series.str.find()\|find()]] | `str.find`と同じ |
| [[Series.str.rfind()\|rfind()]] | `str.rfind`と同じ |
| [[Series.str.index()\|index()]] | `str.index`と同じ |
| [[Series.str.rindex()\|rindex()]] | `str.rindex`と同じ |
| [[Series.str.capitalize()\|capitalize()]] | `str.capitalize`と同じ |
| [[Series.str.swapcase()\|swapcase()]] | `str.swapcase`と同じ |
| [[Series.str.normalize()\|normalize()]] | Unicodeの正規形を返す。`unicodedata.normalize`と同じ |
| [[Series.str.translate()\|translate()]] | `str.translate`と同じ |
| [[Series.str.isalnum()\|isalnum()]] | `str.isalnum`と同じ |
| [[Series.str.isalpha()\|isalpha()]] | `str.isalpha`と同じ |
| [[Series.str.isdigit()\|isdigit()]] | `str.isdigit`と同じ |
| [[Series.str.isspace()\|isspace()]] | `str.isspace`と同じ |
| [[Series.str.islower()\|islower()]] | `str.islower`と同じ |
| [[Series.str.isupper()\|isupper()]] | `str.isupper`と同じ |
| [[Series.str.istitle()\|istitle()]] | `str.istitle`と同じ |
| [[Series.str.isnumeric()\|isnumeric()]] | `str.isnumeric`と同じ |
| [[Series.str.isdecimal()\|isdecimal()]] | `str.isdecimal`と同じ |
