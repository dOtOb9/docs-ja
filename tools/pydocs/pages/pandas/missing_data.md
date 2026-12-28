# 欠損データの扱い

## 「欠損」とみなされる値 {#values-considered-missing}

pandasは、データ型に応じて異なる番兵値を使って、欠損値（NAとも呼びます）を表します。

NumPyのデータ型では`numpy.nan`を使います。NumPyのデータ型を使う欠点は、元のデータ型が`np.float64`か`object`に変換されることです。

@@1@@

NumPyの`np.datetime64`、`np.timedelta64`と、[[PeriodDtype]]では[[NaT]]を使います。型付けの用途では、`api.typing.NaTType`を使ってください。

@@2@@

[[StringDtype]]、[[Int64Dtype]]（とほかのビット幅）、[[Float64Dtype]]（とほかのビット幅）、[[BooleanDtype]]、[[ArrowDtype]]では[[NA]]を使います。これらの型は、データの元のデータ型を保ちます。型付けの用途では、`api.typing.NAType`を使ってください。

@@3@@

これらの欠損値を検出するには、[[isna()]]メソッドか[[notna()]]メソッドを使います。

@@4@@

:::note

[[isna()]]と[[notna()]]は、`None`も欠損値とみなします。

@@5@@

:::

:::warning

`np.nan`、[[NaT]]、[[NA]]が等しいかどうかの比較は、`None`のようには動作しません。

@@6@@

そのため、これらの欠損値と[[DataFrame]]や[[Series]]が等しいかどうかを比較しても、[[isna()]]や[[notna()]]と同じ情報は得られません。

@@7@@

:::

## `NA`の意味 {#na-semantics}

:::note

[[NA]]は、NULL許容dtypeの欠損値の番兵値です。いくつかの特殊な場合の動作は、将来のリリースで変わる可能性があります。

:::

[[NA]]は、NULL許容dtypeの欠損値を表すためのスカラー（シングルトン）です。[[NA]]の目的は、（データ型によって`np.nan`、`None`、`pd.NaT`を使い分ける代わりに）どのデータ型でも一貫して使える「欠損」の印を提供することです。

たとえば、NULL許容整数dtypeの[[Series]]に欠損値がある場合は、[[NA]]が使われます。

@@8@@

現在のpandasは、[[DataFrame]]や[[Series]]で、[[NA]]を使うこれらのデータ型をデフォルトでは使いません。そのため、dtypeを明示的に指定する必要があります。これらのdtypeに変換する簡単な方法は、[変換の節](#conversion)で説明します。

### 算術演算と比較演算での伝播 {#propagation-in-arithmetic-and-comparison-operations}

一般に、[[NA]]を含む演算では、欠損値が*伝わります*。オペランドの1つが不明なら、演算の結果も不明です。

たとえば[[NA]]は、`np.nan`と同じように算術演算で伝わります。

@@9@@

オペランドの1つが`NA`でも、結果がわかる特別な場合がいくつかあります。

@@10@@

等しいかどうかの判定や比較演算でも、[[NA]]は伝わります。これは`np.nan`の動作とは異なります。`np.nan`との比較は、必ず`False`を返します。

@@11@@

値が[[NA]]と等しいかどうかを調べるには、[[isna()]]を使います。

@@12@@

:::note

この基本的な伝播の規則の例外は、（平均や最小値などの）*集約*です。pandasは、デフォルトで欠損値を飛ばします。詳しくは[計算の節](#calculations-with-missing-data)を参照してください。

:::

### 論理演算 {#logical-operations}

論理演算では、[[NA]]は[3値論理](https://ja.wikipedia.org/wiki/3値論理)（*クリーネの論理*。R、SQL、Juliaと同様）の規則に従います。この論理では、論理的に必要な場合にだけ欠損値が伝わります。

たとえば、論理和（`|`）の演算では、オペランドの1つが`True`なら、もう一方の値に関係なく（つまり、欠損値が`True`でも`False`でも）、結果は`True`だとすでにわかっています。この場合、[[NA]]は伝わりません。

@@13@@

一方、オペランドの1つが`False`なら、結果はもう一方のオペランドの値によって決まります。そのため、この場合は[[NA]]が伝わります。

@@14@@

論理積（`&`）の演算の動作も、同じような考え方で導けます（今度は、オペランドの1つがすでに`False`なら、[[NA]]は伝わりません）。

@@15@@

@@16@@

### ブール値の文脈での`NA` {#na-in-a-boolean-context}

NAの実際の値は不明なので、NAをブール値に変換するのは曖昧です。

@@17@@

つまり、[[NA]]は、`if condition: ...`のようにブール値として評価される文脈では使えません。`condition`が[[NA]]になる可能性がある場合です。このような場合は、[[isna()]]を使って[[NA]]かどうかを確認するか、たとえば事前に欠損値を埋めて、`condition`が[[NA]]になるのを避けます。

同じ理由で、Pythonのキーワード`and`、`or`、`not`は[[NA]]に使えません。これらのキーワードは必ずオペランドに`bool()`を呼び出し、その動作を変えられないので、同じ`TypeError`が送出されます。`and`と`or`が`bool()`を呼び出すのは左のオペランドだけなので、オペランドの位置によって結果が異なります。

@@18@@

代わりに、ビット演算子`&`、`|`、`~`を使ってください。これらは`__and__`、`__or__`、`__invert__`を呼び出し、上で説明したクリーネの論理に従います。

`if`文で[[Series]]や[[DataFrame]]オブジェクトを使うときにも、似た状況が生じます。[pandasでのif文と真偽値の判定](doc:user_guide/gotchas.html#gotchas-truth)を参照してください。

NULL許容の配列をNumPyに変換すると、結果のobject dtypeの配列に[[NA]]が残ります。そのため、ブール値の結果を作らなければならないNumPyの操作でも、同じ`TypeError`になります。よくあるのは、要素ごとの比較です。NumPyは要素の組をそれぞれ比較し、欠損している要素については[[NA]]を受け取り、結果をbool dtypeに変換するときに失敗します。

@@19@@

`ExtensionArray.to_numpy()`に`na_value`を明示的に渡すと、`None`や`np.nan`のように、NumPyが比較できる値に置き換えられます。

@@20@@

### NumPyのufunc {#numpy-ufuncs}

[[NA]]は、NumPyの`__array_ufunc__`プロトコルを実装しています。ほとんどのufuncは`NA`に対して動作し、一般に`NA`を返します。

@@21@@

:::warning

現在、ndarrayと`NA`を含むufuncは、NAの値で埋められたobject dtypeを返します。

@@22@@

この戻り値の型は、将来、別の配列の型を返すように変わる可能性があります。

:::

ufuncについて詳しくは、[DataFrameとNumPyの関数の相互運用性](doc:user_guide/dsintro.html#dsintro-numpy-interop)を参照してください。

#### 変換 {#conversion}

`np.nan`を使う[[DataFrame]]や[[Series]]がある場合は、それぞれ[[DataFrame.convert_dtypes()]]と[[Series.convert_dtypes()]]を使うと、[[Int64Dtype]]や[[ArrowDtype]]のような、[[NA]]に対応したNULL許容データ型を使うようにデータを変換できます。データ型が推測されるIOメソッドでデータセットを読み込んだ後に、特に役立ちます。

@@23@@

## 欠損データの挿入 {#inserting-missing-data}

[[Series]]や[[DataFrame]]に代入するだけで、欠損値を挿入できます。使われる欠損値の番兵値は、dtypeに基づいて選ばれます。

@@24@@

`object`型では、渡した値がそのまま使われます。

@@25@@

## 欠損データを含む計算 {#calculations-with-missing-data}

pandasのオブジェクトの間の算術演算では、欠損値が伝わります。

@@26@@

[データ構造の概要](doc:user_guide/basics.html#basics-stats)で説明した（[Series](doc:reference/series.html#api-series-stats)と[DataFrame](doc:reference/frame.html#api-dataframe-stats)の一覧にある）記述統計と計算のメソッドは、どれも欠損データを考慮します。

デフォルトの動作は、多くのNumPyの集約関数とは異なります。たとえば、[[Series.std()]]や[[DataFrame.std()]]のようなpandasの集約は、デフォルトで欠損値を飛ばします。一方、[`numpy.std()`](https://numpy.org/doc/stable/reference/generated/numpy.std.html)は、入力に`nan`の値が含まれると`nan`を返します。pandasの集約に欠損値を含めるには、`skipna=False`を渡します。

@@27@@

データを合計するとき、NAの値や空のデータは0として扱われます。

@@28@@

積を求めるとき、NAの値や空のデータは1として扱われます。

@@29@@

[[DataFrame.cumsum()|cumsum()]]や[[DataFrame.cumprod()|cumprod()]]のような累積のメソッドは、デフォルトでNAの値を無視しますが、結果の配列にはNAの値を残します。この動作を変えて、NAの値を計算に含めるには、`skipna=False`を使います。

@@30@@

## 欠損データを取り除く {#dropping-missing-data}

[[DataFrame.dropna()|dropna()]]は、欠損データのある行や列を取り除きます。

@@31@@

## 欠損データを埋める {#filling-missing-data}

### 値で埋める {#filling-by-value}

[[DataFrame.fillna()|fillna()]]は、NAの値をNAでないデータに置き換えます。

NAをスカラー値で置き換えます。

@@32@@

辞書を使って、NAを列ごとに異なる値で置き換えます。

@@33@@

データがobject dtypeの場合は、どの種類のNAの値にするかを制御できます。

@@34@@

ただし、dtypeがobjectでない場合は、どれもそのdtypeの適切なNAの値に置き換えられます。

@@35@@

隙間を前の値または後ろの値で埋めます。

@@36@@

<Anchor id="missing-data-fillna-limit" />

埋めるNAの値の数を制限します。

@@37@@

元のオブジェクトと埋めるオブジェクトの間で、インデックスと列が整列する[[Series]]や[[DataFrame]]の対応する値で、NAの値を置き換えられます。

@@38@@

:::note

[[DataFrame.where()]]を使ってNAの値を埋めることもできます。上と同じ結果になります。

@@39@@

:::

### 補間 {#interpolation}

[[DataFrame.interpolate()]]と[[Series.interpolate()]]は、さまざまな補間の方法を使ってNAの値を埋めます。

@@40@@

@@41@@

`method="time"`を設定すると、[[DatetimeIndex]]の中の[[Timestamp]]に対して相対的に補間できます。

@@42@@

浮動小数点数のインデックスでは、`method='values'`を使います。

@@43@@

[scipy](https://scipy.org/)がインストールされている場合は、`method`に1次元の補間ルーチンの名前を渡せます。名前は、scipyの補間の[ドキュメント](https://docs.scipy.org/doc/scipy/reference/interpolate.html#univariate-interpolation)と[リファレンスガイド](https://docs.scipy.org/doc/scipy/tutorial/interpolate.html)に書かれています。適切な補間の方法は、データの種類によって異なります。

:::tip

増加の速さが増していく時系列を扱う場合は、`method='barycentric'`を使います。

累積分布関数を近似する値がある場合は、`method='pchip'`を使います。

滑らかなグラフを描く目的で欠損値を埋めるには、`method='akima'`を使います。

@@44@@

:::

多項式やスプラインの近似で補間する場合は、近似の次数も指定しなければなりません。

@@45@@

いくつかの方法を比べます。

@@46@@

[[Series.reindex()]]でデータを広げ、新しい観測値を補間します。

@@47@@

#### 補間の制限 {#interpolation-limits}

[[DataFrame.interpolate()|interpolate()]]には`limit`キーワード引数があり、最後の有効な観測値の後に埋める、連続する`NaN`の値の数を制限できます。

@@48@@

`limit`は、各隙間の中で埋める連続した`NaN`の値の数の上限を決めるものであり、制限より長い隙間を飛ばすわけではないことに注意してください。`limit`より多くの`NaN`の値が連続する隙間は、上の`5`と`13`の間の3つの`NaN`の値のように、*部分的に*埋められます。このような隙間を完全にそのまま残すには、後でマスクして取り除きます。

デフォルトでは、`NaN`の値は前方向（`forward`）に埋められます。`limit_direction`引数を使うと、後ろ方向（`backward`）、または両方向（`both`）に埋められます。

@@49@@

デフォルトでは、`NaN`の値が既存の有効な値に囲まれているか、その外側にあるかに関係なく埋められます。`limit_area`引数を使うと、埋める範囲を内側か外側の値に制限できます。

@@50@@

### 値の置き換え {#replacing-values}

[[Series.replace()]]と[[DataFrame.replace()]]は、[[Series.fillna()]]や[[DataFrame.fillna()]]と同じように、欠損値を置き換えたり挿入したりするために使えます。

@@51@@

リストを渡すと、複数の値を置き換えられます。

@@52@@

対応付けの辞書を使って置き換えます。

@@53@@

#### 正規表現による置き換え {#regular-expression-replacement}

:::note

`r'hello world'`のように`r`という文字を前に付けたPythonの文字列は、[「raw」文字列](https://docs.python.org/ja/3/reference/lexical_analysis.html#string-and-bytes-literals)です。バックスラッシュの意味が、この接頭辞のない文字列とは異なります。raw文字列の中のバックスラッシュは、エスケープされたバックスラッシュと解釈されます。たとえば、`r'\' == '\\'`です。

:::

「.」を`NaN`で置き換えます。

@@54@@

周りの空白も取り除く正規表現を使って、「.」を`NaN`で置き換えます。

@@55@@

正規表現のリストで置き換えます。

@@56@@

対応付けの辞書の中の正規表現で置き換えます。

@@57@@

`regex`キーワードを使って、正規表現の入れ子の辞書を渡します。

@@58@@

一致したものをスカラーで置き換える、正規表現のリストを渡します。

@@59@@

正規表現の例はどれも、`to_replace`引数の代わりに`regex`引数として渡すこともできます。この場合、`value`引数を名前で明示的に渡すか、`regex`を入れ子の辞書にしなければなりません。

@@60@@

:::note

`re.compile`で作った正規表現オブジェクトも、有効な入力です。

:::
