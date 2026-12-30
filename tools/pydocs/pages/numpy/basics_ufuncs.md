# ユニバーサル関数（ufunc）の基本

:::info[関連項目]

[ユニバーサル関数（ufunc）](doc:reference/ufuncs.html#ufuncs)

:::

ユニバーサル関数（略して[ufunc](doc:glossary.html#term-ufunc)）は、[[ndarray]]を要素ごとに処理する関数で、[配列のブロードキャスト](#broadcasting)、[型のキャスト](#type-casting-rules)などの標準的な機能をサポートしています。つまりufuncは、決まった数の特定の入力を受け取り、決まった数の特定の出力を生成する関数を「[ベクトル化した](doc:glossary.html#term-vectorization)」ラッパーです。

[一般化ufunc](doc:reference/c-api/generalized-ufuncs.html#c-api-generalized-ufuncs)もあります。これは、1つの要素のスカラーではなく、ベクトル（または配列）に対する関数です。たとえば、[[add|numpy.add]]は要素ごとに処理するufuncで、[[matmul|numpy.matmul]]はベクトルや行列を処理するgufuncです。

@@1@@

NumPyのユニバーサル関数は、[[ufunc|numpy.ufunc]]クラスのインスタンスです。組み込みの関数の多くは、コンパイルされたCのコードで実装されています。基本のufuncはスカラーを処理しますが、基本の要素が部分配列（ベクトル、行列など）で、ほかの次元に対してブロードキャストを行う、一般化された種類もあります。最も簡単な例は加算演算子です。

@@2@@

ファクトリー関数[[frompyfunc|numpy.frompyfunc]]を使うと、独自の[[ufunc|numpy.ufunc]]インスタンスを作ることもできます。

## ufuncのメソッド {#ufunc-methods}

すべてのufuncには5つのメソッドがあります。reduceのような4つのメソッド（[[ufunc.reduce|reduce]]、[[ufunc.accumulate|accumulate]]、[[ufunc.reduceat|reduceat]]、[[ufunc.outer|outer]]）と、インプレースの演算のための1つのメソッド（[[ufunc.at|at]]）です。詳しくは[ufuncのメソッド](doc:reference/ufuncs.html#ufuncs-methods)を参照してください。ただし、これらのメソッドが意味を持つのは、2つの入力引数を受け取り、1つの出力引数を返すufunc（内側のループが1つのスカラー値を処理するため、いわゆる「スカラー」ufunc）だけです。ほかのufuncでこれらのメソッドを呼び出そうとすると、[ValueError](https://docs.python.org/ja/3/library/exceptions.html#ValueError)が発生します。

たとえば、[[add|numpy.add]]は2つの入力を受け取って1つの出力を返すので、メソッドは動作します。

@@3@@

しかし、[[divmod|numpy.divmod]]は2つの出力（商と余り）を返すので、メソッドを呼び出すとエラーになります。

@@4@@

reduceのようなメソッドはすべて、*axis*キーワード、*dtype*キーワード、*out*キーワードを受け取り、配列の次元はすべて1以上でなければなりません。*axis*キーワードは、縮約を行う配列の軸を指定します（負の値は後ろから数えます）。通常は整数ですが、[[ufunc.reduce|numpy.ufunc.reduce]]では、複数の軸を一度に縮約するために`int`のタプルを、すべての軸を縮約するために`None`を指定することもできます。次に例を示します。

@@5@@

*dtype*キーワードを使うと、[[ufunc.reduce]]を単純に使ったときによく起こる問題に対処できます。ある特定のデータ型の配列の要素をすべて足し合わせたいのに、結果が配列のデータ型に収まらないことがあります。これは、1バイト整数の配列でよく起こります。*dtype*キーワードを使うと、縮約を行うデータ型（したがって出力の型）を変えられます。そのため、出力を、結果を扱うのに十分な精度のデータ型にできます。縮約の型を変えるのは、ほとんどの場合、利用者の責任です。例外が1つあります。「add」または「multiply」演算の縮約で*dtype*を指定しない場合、入力の型が整数（またはブール値）のデータ型で、[numpy.int_](doc:reference/arrays.scalars.html#numpy.int_)データ型より小さければ、内部で[int_](doc:reference/arrays.scalars.html#numpy.int_)（または[numpy.uint](doc:reference/arrays.scalars.html#numpy.uint)）データ型にアップキャストされます。前の例では次のようになります。

@@6@@

最後に、*out*キーワードを使うと、出力の配列（複数の出力を持つufuncでは、出力の配列のタプル）を指定できます。*out*を指定すると、*dtype*引数は内部の計算にだけ使われます。前の例の`x`を使うと、次のようになります。

@@7@@

ufuncには5つ目のメソッド[[ufunc.at|numpy.ufunc.at]]もあります。これを使うと、高度なインデックス指定を使ってインプレースの演算を行えます。高度なインデックス指定を使う次元では[バッファリング](#use-of-internal-buffers)が使われないので、高度なインデックスに同じ項目を複数回含めることができ、その項目に対する前の演算の結果に対して演算が行われます。

## 出力の型の決定 {#output-type-determination}

ufunc（またはそのメソッド）の入力引数が[[ndarray]]なら、出力も[[ndarray]]になります。例外は結果が0次元の場合で、このとき出力は[配列スカラー](doc:reference/arrays.scalars.html#arrays-scalars)に変換されます。`out=...`または`out=Ellipsis`を渡すと、これを避けられます。

入力引数の一部またはすべてが[[ndarray]]でない場合は、出力も[[ndarray]]にならないことがあります。実際、入力のどれかが[`__array_ufunc__`](doc:reference/arrays.classes.html#numpy.class.__array_ufunc__)メソッドを定義していると、制御は完全にその関数に渡されます。つまり、ufuncは[オーバーライド](#overriding-ufunc-behavior)されます。

ufuncをオーバーライドする入力がない場合、出力の配列はすべて、[`__array_wrap__`](doc:reference/arrays.classes.html#numpy.class.__array_wrap__)を定義していて、**かつ**、ユニバーサル関数のほかのどの入力よりも[`__array_priority__`](doc:reference/arrays.classes.html#numpy.class.__array_priority__)が高い入力（[[ndarray]]とスカラーを除く）の[`__array_wrap__`](doc:reference/arrays.classes.html#numpy.class.__array_wrap__)メソッドに渡されます。ndarrayのデフォルトの[`__array_priority__`](doc:reference/arrays.classes.html#numpy.class.__array_priority__)は0.0で、サブタイプのデフォルトの[`__array_priority__`](doc:reference/arrays.classes.html#numpy.class.__array_priority__)も0.0です。行列の[`__array_priority__`](doc:reference/arrays.classes.html#numpy.class.__array_priority__)は10.0です。

すべてのufuncは出力引数も受け取れます。出力引数は配列またはそのサブクラスでなければなりません。必要に応じて、結果は、渡された出力の配列のデータ型にキャストされます。出力に[`__array_wrap__`](doc:reference/arrays.classes.html#numpy.class.__array_wrap__)メソッドがある場合は、入力にあるものの代わりにそれが呼び出されます。

## ブロードキャスト {#broadcasting}

:::info[関連項目]

[ブロードキャストの基本](doc:user/basics.broadcasting.html)

:::

ユニバーサル関数は、入力の配列を受け取り、入力に対して要素ごとに中心となる関数を実行して、出力の配列を生成します（要素は一般にスカラーですが、一般化ufuncではベクトルやより高次の部分配列の場合もあります）。標準の[ブロードキャストの規則](doc:user/basics.broadcasting.html#general-broadcasting-rules)が適用されるので、形状が完全に同じでない入力も、うまく処理できます。

この規則により、入力の形状に大きさが1の次元があると、その次元に沿ったすべての計算に、その次元の最初のデータが使われます。つまり、[ufunc](doc:glossary.html#term-ufunc)のステップの仕組みは、その次元に沿っては進みません（その次元の[ストライド](doc:reference/arrays.ndarray.html#memory-layout)は0になります）。

## 型のキャストの規則 {#type-casting-rules}

:::note

NumPy 1.6.0で、出力の型を決める仕組みをカプセル化する、型昇格のAPIが作られました。詳しくは、関数[[result_type|numpy.result_type]]、[[promote_types|numpy.promote_types]]、[[min_scalar_type|numpy.min_scalar_type]]を参照してください。

:::

すべてのufuncの中心には、特定の型の組み合わせに対して実際の関数を実装した、ストライド付きの1次元のループがあります。ufuncを作るときには、内側のループの静的なリストと、それに対応する、ufuncが処理する型シグネチャのリストを渡します。ufuncの仕組みは、このリストを使って、特定の場合にどの内側のループを使うかを決めます。特定のufuncの[[ufunc.types|.types]]属性を見ると、どの型の組み合わせに内側のループが定義されているか、それらがどの出力の型を生成するかを調べられます（簡潔にするため、出力には[文字コード](doc:reference/arrays.scalars.html#arrays-scalars-character-codes)が使われます）。

渡された入力の型に対する中心のループの実装がufuncにない場合は、必ず1つ以上の入力をキャストしなければなりません。入力の型に対する実装が見つからない場合、アルゴリズムは、すべての入力を「安全に」キャストできる型シグネチャを持つ実装を探します。内部のループのリストの中で最初に見つかったものが選ばれ、必要な型のキャストをすべて行ったあとで実行されます。ufuncの内部のコピーは、（キャストの場合も）内部バッファの大きさ（利用者が設定できます）までに制限されることを思い出してください。

:::note

NumPyのユニバーサル関数は、型が混在したシグネチャを持てるほど柔軟です。そのため、たとえば、浮動小数点数と整数の値を扱うユニバーサル関数を定義できます。例として[[ldexp|numpy.ldexp]]を参照してください。

:::

上の説明のとおり、キャストの規則は、基本的に、あるデータ型を別のデータ型に「安全に」キャストできるのはいつか、という問いによって実装されています。この問いの答えは、Pythonで[[can_cast|can_cast(fromtype, totype)]]という関数を呼び出して調べられます。下の例は、内部でサポートしている24の型について、この呼び出しの結果を筆者の64ビットシステムで示したものです。例のコードを使うと、自分のシステムでこの表を生成できます。

**例**

64ビットシステムでの「安全にキャストできる」型の表を表示するコード片です。一般に、出力はシステムによって異なります。お使いのシステムでは、異なる表になるかもしれません。

@@8@@

完全を期して表に含めていますが、「S」、「U」、「V」の型はufuncで処理できないことに注意してください。また、32ビットシステムでは整数型の大きさが異なることがあり、表が少し変わることにも注意してください。

スカラーと配列が混在する演算では、別のキャストの規則が使われます。この規則により、スカラーが配列とは根本的に異なる種類のデータ（つまり、データ型の階層の中で別の階層に属するもの）でない限り、スカラーが配列を「アップキャスト」することはありません。この規則のおかげで、スカラー定数の精度が原因で大きな（精度の低い）配列がアップキャストされることを心配せずに、コードでスカラー定数を使えます（スカラー定数はPythonの型なので、ufuncでそれに応じて解釈されます）。

## 内部バッファの使用 {#use-of-internal-buffers}

内部では、整列されていないデータ、バイトスワップされたデータ、あるデータ型から別のデータ型に変換する必要があるデータのために、バッファが使われます。内部バッファの大きさは、スレッドごとに設定できます。ufuncのすべての入力と出力のデータを扱うために、指定した大きさのバッファが最大で$$2 (n_{\mathrm{inputs}} + n_{\mathrm{outputs}})$$個作られます。バッファのデフォルトの大きさは10,000要素です。バッファを使った計算が必要でも、入力の配列がすべてバッファの大きさより小さい場合は、条件を満たさない配列や型が正しくない配列は、計算の前にコピーされます。したがって、バッファの大きさを調整すると、さまざまなufuncの計算の速度が変わることがあります。この変数を設定する簡単なインターフェイスは、関数[[setbufsize|numpy.setbufsize]]で使えます。

## エラー処理 {#error-handling}

ユニバーサル関数は、（ゼロ除算など）ハードウェアの浮動小数点の特別なステータスレジスタを作動させることがあります。プラットフォームで使えれば、これらのレジスタは計算中に定期的に確認されます。エラー処理はスレッドごとに制御され、関数[[seterr|numpy.seterr]]と[[seterrcall|numpy.seterrcall]]を使って設定できます。

## ufuncの動作のオーバーライド {#overriding-ufunc-behavior}

クラス（ndarrayのサブクラスを含む）は、特定の特殊メソッドを定義すると、ufuncが自分をどう処理するかをオーバーライドできます。詳しくは[標準的な配列のサブクラス](doc:reference/arrays.classes.html#arrays-classes)を参照してください。
