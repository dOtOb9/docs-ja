# よくある質問（FAQ）

## DataFrameのメモリの使用量 {#dataframe-memory-usage}

[[DataFrame.info()|info()]]を呼び出すと、（インデックスを含む）[[DataFrame]]のメモリの使用量が表示されます。設定オプション`display.memory_usage`（[オプションの一覧](doc:user_guide/options.html#options-available)を参照）は、[[DataFrame.info()|info()]]メソッドを呼び出したときに、[[DataFrame]]のメモリの使用量を表示するかどうかを指定します。

たとえば、[[DataFrame.info()|info()]]を呼び出すと、次の[[DataFrame]]のメモリの使用量が表示されます。

@@1@@

`+`記号は、実際のメモリの使用量がもっと多い可能性があることを示します。pandasは、`dtype=object`の列の値が使うメモリを数えないからです。

`memory_usage='deep'`を渡すと、含まれるオブジェクトの使用量をすべて計算に入れた、より正確なメモリの使用量が報告されます。このように詳しく調べるのはコストが高くなることがあるため、省略可能になっています。

@@2@@

デフォルトでは、表示オプションは`True`に設定されています。[[DataFrame.info()|info()]]を呼び出すときに`memory_usage`引数を渡すと、明示的に変えられます。

各列のメモリの使用量は、[[DataFrame.memory_usage()|memory_usage()]]メソッドを呼び出して調べられます。列名をインデックスとし、各列のメモリの使用量をバイト単位で示す[[Series]]が返ります。上の[[DataFrame]]では、[[DataFrame.memory_usage()|memory_usage()]]メソッドを使って、各列のメモリの使用量とメモリの合計の使用量を調べられます。

@@3@@

デフォルトでは、返される[[Series]]に、[[DataFrame]]のインデックスのメモリの使用量が示されます。`index=False`引数を渡すと、インデックスのメモリの使用量を表示しないようにできます。

@@4@@

[[DataFrame.info()|info()]]メソッドが表示するメモリの使用量は、[[DataFrame.memory_usage()|memory_usage()]]メソッドを使って求めた[[DataFrame]]のメモリの使用量を、人が読みやすい単位（2進数の表現。つまり1KB = 1024バイト）に書式化したものです。

[カテゴリカルのメモリの使用量](doc:user_guide/categorical.html#categorical-memory)も参照してください。

## pandasでのif文と真偽値の判定 {#using-if-truth-statements-with-pandas}

pandasは、何かを`bool`に変換しようとするとエラーを送出するという、NumPyの慣例に従います。これは、`if`文や、ブール演算`and`、`or`、`not`を使うときに起こります。次のコードの結果がどうなるべきかは、はっきりしません。

@@5@@

長さが0でないので`True`になるべきでしょうか。それとも、`False`の値があるので`False`になるべきでしょうか。はっきりしないので、pandasは代わりに`ValueError`を送出します。

@@6@@

[[DataFrame.any()|any()]]、[[DataFrame.all()|all()]]、[[DataFrame.empty|empty]]を使うなどして、[[DataFrame]]で何をしたいかを明示的に選ぶ必要があります。または、pandasのオブジェクトが`None`かどうかを調べたいこともあるでしょう。

@@7@@

値の中に`True`があるかどうかを調べるには、次のようにします。

@@8@@

### ビットごとのブール演算 {#bitwise-boolean}

`==`や`!=`のようなブール演算子は、スカラーと比較すると要素ごとの比較を行い、ブール値の[[Series]]を返します。

@@9@@

ほかの例は、[ブール値の比較](doc:user_guide/basics.html#basics-compare)を参照してください。

### `in`演算子の使用 {#using-the-in-operator}

[[Series]]にPythonの`in`演算子を使うと、値に含まれるかどうかではなく、**インデックス**に含まれるかどうかが調べられます。

@@10@@

この動作が意外に思えるなら、Pythonの辞書に`in`を使うと、値ではなくキーが調べられることを思い出してください。[[Series]]は辞書のようなものです。値に含まれるかどうかを調べるには、[[Series.isin()|isin()]]メソッドを使います。

@@11@@

[[DataFrame]]でも同じように、`in`は列の軸に適用され、列名のリストに含まれるかどうかを調べます。

## ユーザー定義関数（UDF）のメソッドでの変更 {#mutating-with-user-defined-function-udf-methods}

この節は、UDFを取るpandasのメソッドに当てはまります。特に、[[DataFrame.apply()]]、[[DataFrame.aggregate()]]、[[DataFrame.transform()]]、[[DataFrame.filter()]]メソッドです。

反復している間に入れ物を変更してはいけないというのは、プログラミングの一般的な規則です。変更するとイテレーターが無効になり、予期しない動作になります。次の例を考えてみましょう。

@@12@@

おそらく、結果は`[1, 3, 5]`になると予想したでしょう。UDFを取るpandasのメソッドを使うとき、pandasは内部で[[DataFrame]]などのpandasのオブジェクトを反復していることがよくあります。そのため、UDFが[[DataFrame]]を変更すると、予期しない動作になる可能性があります。

[[DataFrame.apply()]]を使った似た例を示します。

@@13@@

この問題を解決するには、反復している入れ物が変更されないように、コピーを作ります。

@@14@@

@@15@@

## NumPyの型での欠損値の表現 {#missing-value-representation-for-numpy-types}

### NumPyの型での`NA`の表現としての`np.nan` {#np-nan-as-the-na-representation-for-numpy-types}

NumPyにもPythonにも、`NA`（欠損値）に対する根本からの対応がないため、`NA`を表す方法としては次のものが考えられました。

- *マスク付き配列*による方法。データの配列と、値があるか欠けているかを示すブール値の配列を使う
- どのdtypeでも`NA`を表すために、特別な番兵値、ビットパターン、番兵値の集まりを使う

NumPyの型の`NA`の値としては、特別な値`np.nan`（非数）が選ばれました。[[DataFrame.isna()]]や[[DataFrame.notna()]]のようなAPIの関数を使うと、どのdtypeでもNAの値を検出できます。しかし、この選択には、[整数のNAへの対応](#support-for-integer-na)で示すように、欠損のある整数データが浮動小数点数型に変換されるという欠点があります。

### NumPyの型での`NA`による型の昇格 {#na-type-promotions-for-numpy-types}

[[Series.reindex()|reindex()]]などの方法で、既存の[[Series]]や[[DataFrame]]にNAを入れると、ブール型と整数型は、NAを保存するために別のdtypeに昇格します。昇格を次の表にまとめます。

| 型の分類 | NAを保存するための昇格後のdtype |
| --- | --- |
| `floating` | 変更なし |
| `object` | 変更なし |
| `integer` | `float64`に変換 |
| `boolean` | `object`に変換 |

### 整数の`NA`への対応 {#support-for-integer-na}

NumPyに高性能な`NA`への対応が根本から組み込まれていないため、最も大きな影響を受けるのは、整数の配列でNAを表せないことです。例を示します。

@@16@@

このトレードオフは、主にメモリと性能のためであり、結果の[[Series]]が「数値」のままであるようにするためでもあります。

欠損値があるかもしれない整数を表す必要がある場合は、pandasやpyarrowが提供する、NULL許容整数の拡張dtypeのどれかを使ってください。

- [[Int8Dtype]]
- [[Int16Dtype]]
- [[Int32Dtype]]
- [[Int64Dtype]]
- [[ArrowDtype]]

@@17@@

詳しくは、[NULL許容整数データ型](doc:user_guide/integer_na.html#integer-na)と[PyArrowの機能](doc:user_guide/pyarrow.html#pyarrow)を参照してください。

### NumPyをRのようにしない理由 {#why-not-make-numpy-like-r}

NumPyも、統計に特化したプログラミング言語[R](https://www.r-project.org/)にある`NA`への対応をまねればよい、という提案が多く寄せられてきました。そうしない理由の1つは、[NumPyの型の階層](https://numpy.org/doc/stable/user/basics.types.html)にあります。

一方、R言語にある組み込みのデータ型は、`integer`、`numeric`（浮動小数点数）、`character`、`boolean`というわずかなものだけです。`NA`型は、欠損値として使う特別なビットパターンを型ごとに確保することで実装されています。NumPyの型の階層全体でこれを行うことも可能でしょうが、（特に8ビットと16ビットのデータ型では）より大きなトレードオフになり、実装も大がかりになります。

ただし、[[Int64Dtype]]のようなマスク付きのNumPyの型や、PyArrowの型（[[ArrowDtype]]）を使うと、Rの`NA`の動作を利用できます。

## 整数のオーバーフロー {#integer-overflow}

pandasは、Pythonの任意精度の整数ではなく、NumPyの固定幅の整数型（デフォルトは`int64`）を使います。そのため、整数の算術演算では、エラーが送出されず、気づかないうちにオーバーフローすることがあります。

@@18@@

これらの整数の積は`int64`の範囲を超えるので、結果は気づかないうちに循環します。

@@19@@

これを、任意精度の整数を使い、正しい結果になる純粋なPythonと比べてみてください。

@@20@@

この動作はNumPyから来ていて、[[Series.prod()|prod()]]だけでなく、すべての整数の算術演算（加算、減算、乗算など）に影響します。詳しくは、[オーバーフローエラーについてのNumPyのドキュメント](https://numpy.org/doc/stable/user/basics.types.html#overflow-errors)を参照してください。

計算が`int64`の範囲を超えるかもしれない場合は、先に`float64`に変換するか（非常に大きな値では精度が落ちます）、`object` dtypeでPythonの組み込みの整数を使えます。

@@21@@

## NumPyとの互換性のためのキーワード引数 {#numpy-compatibility-kwargs}

pandasの多くのメソッドは、NumPyのAPIとの互換性を保つために、（多くの場合`**kwargs`として渡される）追加のキーワード引数を受け付けます。pandasのオブジェクトをNumPyの関数に渡すと（たとえば`np.sum(df)`）、NumPyは、`out`や`keepdims`のような独自の引数をpandasのメソッドに渡すことがよくあります。エラーを防ぐために、pandasは、これらのキーワードがデフォルト値で渡された場合に受け付けます。

これまでのpandasは、これらの追加の引数の多くを無視していましたが、現在は厳密に検証します（つまり、デフォルト値で渡されていることを確認します）。NumPyとの互換性に必要ない場合は、非推奨にしています。pandasが実装していない引数を渡すと、エラーが送出されるか、非推奨の警告が出ます。pandasのメソッドのシグネチャに明記されている引数だけを使ってください。

## NumPyとの違い {#differences-with-numpy}

[[Series]]と[[DataFrame]]オブジェクトの[[DataFrame.var()|var()]]は、`N-1`で正規化して[母分散の不偏推定量](https://en.wikipedia.org/wiki/Bias_of_an_estimator)を求めます。一方、NumPyの[`numpy.var()`](https://numpy.org/doc/stable/reference/generated/numpy.var.html)は、Nで正規化して標本の分散を求めます。[[DataFrame.cov()|cov()]]は、pandasでもNumPyでも`N-1`で正規化することに注意してください。

## スレッドセーフ性 {#thread-safety}

pandasは、100%スレッドセーフではありません。既知の問題は、[[DataFrame.copy()|copy()]]メソッドに関係しています。スレッド間で共有する[[DataFrame]]オブジェクトを何度もコピーする場合は、データのコピーを行うスレッドの中でロックを保持することをおすすめします。

詳しくは[こちらのリンク](https://stackoverflow.com/questions/13592618/python-pandas-dataframe-thread-safe)を参照してください。

## バイト順の問題 {#byte-ordering-issues}

ときには、Pythonを実行しているマシンとはバイト順の異なるマシンで作られたデータを扱うことがあります。この問題のよくある症状は、次のようなエラーです。

@@22@@

この問題に対処するには、[[Series]]や[[DataFrame]]のコンストラクターに渡す*前に*、次のような方法で、元のNumPy配列をシステムのネイティブなバイト順に変換します。

@@23@@

詳しくは、[バイト順についてのNumPyのドキュメント](https://numpy.org/doc/stable/user/byteswapping.html)を参照してください。

## `DataFrame`や`Series`の中へのリストの保存 {#storing-lists-inside-a-dataframe-or-series}

`DataFrame`や`Series`のセルに、Pythonのリスト（などのコレクション）を保存することはできますが、避けるのが最善です。リストを含む列のdtypeは`object`になります。各セルが別々のPythonオブジェクトへの参照を保持するので、ネイティブなdtypeの列よりずっと多くのメモリを使い、その列に対する操作では、pandasのベクトル化された処理を使えません。リストはハッシュ可能でないので、このような列は、グループ化やマージのキーとしても使えません。また、[[DataFrame.drop_duplicates()|drop_duplicates()]]のように、値をハッシュする必要があるメソッドは`TypeError`を送出します。

@@24@@

代わりに、リストの要素ごとに1行にする「縦長」の形式を使ってください。リストを値とする既存のセルは、[[DataFrame.explode()|explode()]]で変換できます。

@@25@@

これで、各要素がネイティブな型の列の1行になり、通常のベクトル化された操作、グループ化、結合をすべて使えるようになります。計算の最後に入れ子の表現が必要な場合は、`agg(list)`でリストを作り直せます。

@@26@@

区切り文字でつないだ文字列の列では、途中でリストを作らずに、`.str`メソッドで直接、列や指示変数に分割してください。

@@27@@
