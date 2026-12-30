# データ型

:::info[関連項目]

[データ型オブジェクト](doc:reference/arrays.dtypes.html#arrays-dtypes)

:::

## 配列の型と型の変換 {#array-types-and-conversions-between-types}

NumPyは、Pythonよりもはるかに多様な数値型をサポートしています。この節では、どの型が使えるか、配列のデータ型をどう変更するかを示します。

NumPyの数値型は[[dtype|numpy.dtype]]（データ型）オブジェクトのインスタンスで、それぞれ固有の特性を持ちます。`import numpy as np`でNumPyをインポートすると、numpyのトップレベルAPIにあるスカラー型（[numpy.bool](doc:reference/arrays.scalars.html#numpy.bool)、[numpy.float32](doc:reference/arrays.scalars.html#numpy.float32)など）を使って、dtypeを指定した配列を作れます。

これらのスカラー型は、numpyの多くの関数やメソッドが受け取るdtypeキーワードの引数として使えます。次に例を示します。

@@1@@

配列の型は、文字コードで指定することもできます。次に例を示します。

@@2@@

バイト順などのパラメータの指定方法を含む、データ型オブジェクトの指定と作成について詳しくは、[データ型オブジェクトの指定と作成](doc:reference/arrays.dtypes.html#arrays-dtypes-constructing)を参照してください。

配列の型を調べるには、dtype属性を見ます。

@@3@@

dtypeオブジェクトには、ビット幅やバイト順などの型についての情報も入っています。データ型を間接的に使って、整数かどうかなど、型の性質を調べることもできます。

@@4@@

配列の型を変換するには、.astype()メソッドを使います。次に例を示します。

@@5@@

上の例では、[numpy.float64](doc:reference/arrays.scalars.html#numpy.float64)の代わりに、*Python*のfloatオブジェクトをdtypeとして使うこともできました。NumPyは、[int](https://docs.python.org/ja/3/library/functions.html#int)が[numpy.int_](doc:reference/arrays.scalars.html#numpy.int_)を、[bool](https://docs.python.org/ja/3/library/functions.html#bool)が[numpy.bool](doc:reference/arrays.scalars.html#numpy.bool)を、[float](https://docs.python.org/ja/3/library/functions.html#float)が[numpy.float64](doc:reference/arrays.scalars.html#numpy.float64)を、[complex](https://docs.python.org/ja/3/library/functions.html#complex)が[numpy.complex128](doc:reference/arrays.scalars.html#numpy.complex128)を指すことを知っています。ほかのデータ型には、対応するPythonの型はありません。

変換がオーバーフローすることもあります。たとえば、[numpy.int64](doc:reference/arrays.scalars.html#numpy.int64)の値300を[numpy.int8](doc:reference/arrays.scalars.html#numpy.int8)に変換する場合です。NumPyはCのキャストの規則に従うので、この値はオーバーフローして44（`300 - 256`）になります。このようなオーバーフローを避けたい場合は、`casting`引数に`same_value`を指定すると、オーバーフローが起きたときに処理を失敗させられます（[オーバーフローエラー](#overflow-errors)も参照）。

@@6@@

### 数値データ型 {#numerical-data-types}

基本の数値型は5つあり、ブール値（`bool`）、整数（`int`）、符号なし整数（`uint`）、浮動小数点数（`float`）、`complex`を表します。基本の数値型の名前とビットサイズの数値を組み合わせると、具体的な型になります。ビットサイズは、メモリ上で1つの値を表すのに必要なビット数です。たとえば、[numpy.float64](doc:reference/arrays.scalars.html#numpy.float64)は64ビットの浮動小数点データ型です。[numpy.int_](doc:reference/arrays.scalars.html#numpy.int_)や[numpy.intp](doc:reference/arrays.scalars.html#numpy.intp)など、一部の型のビットサイズは、プラットフォームによって異なります（例：32ビットと64ビットのCPUアーキテクチャ）。生のメモリを扱う（CやFortranなどの）低レベルのコードと連携するときは、このことを考慮に入れてください。

### 文字列とバイト列のデータ型 {#data-types-for-strings-and-bytes}

数値型に加えて、NumPyは、[numpy.str_](doc:reference/arrays.scalars.html#numpy.str_)のdtype（文字コードは`U`）によるUnicode文字列、[numpy.bytes_](doc:reference/arrays.scalars.html#numpy.bytes_)（文字コードは`S`）によるヌル終端のバイト列、[numpy.void](doc:reference/arrays.scalars.html#numpy.void)（文字コードは`V`）による任意のバイト列の格納もサポートしています。

これらはすべて*固定幅*のデータ型です。バイト単位またはUnicodeのコードポイント単位の幅をパラメータとし、配列の1つのデータ要素は、その幅に収まらなければなりません。つまり、このdtypeを使ってバイト列や文字列の配列を格納するには、最も長いテキストやバイト列の大きさを、前もって知っているか計算する必要があります。

例として、`"hello"`と`"world!"`という単語を格納する配列を作ります。

@@7@@

ここでは、データ型は最大6コードポイントの長さのUnicode文字列として検出されました。これは、両方の項目を切り詰めずに格納するのに十分な長さです。これより短い、または長いデータ型を指定すると、文字列は、指定した幅に収まるように、切り詰められるかゼロで埋められます。

@@8@@

バイト列のデータ型を使い、配列のバッファのバイトを出力するようNumPyに指示すると、ゼロ埋めの様子がもう少しはっきり分かります。

@@9@@

各項目は、追加の2つのヌルバイトで埋められています。ただし、NumPyは、意図的に格納された末尾のヌルと、埋めるためのヌルを区別できないことに注意してください。

@@10@@

末尾のヌルバイトを格納して元どおりに取り出す必要がある場合は、構造化されていないvoidデータ型を使う必要があります。

@@11@@

上に挙げていない高度な型は、[構造化配列](doc:user/basics.rec.html#structured-arrays)の節で説明しています。

## NumPyのデータ型とCのデータ型の関係 {#relationship-between-numpy-data-types-and-c-data-types}

NumPyには、ビットサイズを含む型名と、Cの型の名前に基づく型名の両方があります。Cの型の定義はプラットフォームに依存するので、NumPyを使うプログラムでプラットフォームに依存する動作を避けるには、ビットサイズを明示した型名を優先してください。

プラットフォームに依存するCの型で表すほうが自然なCのコードとの統合を簡単にするために、NumPyには、プラットフォームのCの型に対応する型の別名もあります。一部のdtypeには、Pythonの組み込みの型名との混同を避けるために、[numpy.bool_](doc:reference/arrays.scalars.html#numpy.bool_)のように末尾にアンダースコアが付いています。

| 正規のPython APIの名前 | Python APIの「Cのような」名前 | 実際のCの型 | 説明 |
| --- | --- | --- | --- |
| [numpy.bool](doc:reference/arrays.scalars.html#numpy.bool)または[numpy.bool_](doc:reference/arrays.scalars.html#numpy.bool_) | なし | `bool`（`stdbool.h`で定義） | 1バイトとして格納されるブール値（TrueまたはFalse）。 |
| [numpy.int8](doc:reference/arrays.scalars.html#numpy.int8) | [numpy.byte](doc:reference/arrays.scalars.html#numpy.byte) | `signed char` | プラットフォームで定義された8ビットの整数型。 |
| [numpy.uint8](doc:reference/arrays.scalars.html#numpy.uint8) | [numpy.ubyte](doc:reference/arrays.scalars.html#numpy.ubyte) | `unsigned char` | プラットフォームで定義された8ビットの符号なし整数型。 |
| [numpy.int16](doc:reference/arrays.scalars.html#numpy.int16) | [numpy.short](doc:reference/arrays.scalars.html#numpy.short) | `short` | プラットフォームで定義された16ビットの整数型。 |
| [numpy.uint16](doc:reference/arrays.scalars.html#numpy.uint16) | [numpy.ushort](doc:reference/arrays.scalars.html#numpy.ushort) | `unsigned short` | プラットフォームで定義された16ビットの符号なし整数型。 |
| [numpy.int32](doc:reference/arrays.scalars.html#numpy.int32) | [numpy.intc](doc:reference/arrays.scalars.html#numpy.intc) | `int` | プラットフォームで定義された32ビットの整数型。 |
| [numpy.uint32](doc:reference/arrays.scalars.html#numpy.uint32) | [numpy.uintc](doc:reference/arrays.scalars.html#numpy.uintc) | `unsigned int` | プラットフォームで定義された32ビットの符号なし整数型。 |
| [numpy.intp](doc:reference/arrays.scalars.html#numpy.intp) | なし | `ssize_t`/`Py_ssize_t` | プラットフォームで定義された、サイズが`size_t`の整数。サイズを表すときなどに使う。 |
| [numpy.uintp](doc:reference/arrays.scalars.html#numpy.uintp) | なし | `size_t` | プラットフォームで定義された、割り当ての最大サイズを格納できる整数型。 |
| なし | `'p'` | `intptr_t` | ポインタを保持できることが保証されている。文字コードのみ（PythonとC）。 |
| なし | `'P'` | `uintptr_t` | 符号なしでポインタを保持できることが保証されている。文字コードのみ（PythonとC）。 |
| [numpy.int32](doc:reference/arrays.scalars.html#numpy.int32)または[numpy.int64](doc:reference/arrays.scalars.html#numpy.int64) | [numpy.long](doc:reference/arrays.scalars.html#numpy.long) | `long` | プラットフォームで定義された32ビット以上の整数型。 |
| [numpy.uint32](doc:reference/arrays.scalars.html#numpy.uint32)または[numpy.uint64](doc:reference/arrays.scalars.html#numpy.uint64) | [numpy.ulong](doc:reference/arrays.scalars.html#numpy.ulong) | `unsigned long` | プラットフォームで定義された32ビット以上の符号なし整数型。 |
| なし | [numpy.longlong](doc:reference/arrays.scalars.html#numpy.longlong) | `long long` | プラットフォームで定義された64ビット以上の整数型。 |
| なし | [numpy.ulonglong](doc:reference/arrays.scalars.html#numpy.ulonglong) | `unsigned long long` | プラットフォームで定義された64ビット以上の符号なし整数型。 |
| [numpy.float16](doc:reference/arrays.scalars.html#numpy.float16) | [numpy.half](doc:reference/arrays.scalars.html#numpy.half) | なし | 半精度浮動小数点数：符号ビット、指数部5ビット、仮数部10ビット。 |
| [numpy.float32](doc:reference/arrays.scalars.html#numpy.float32) | [numpy.single](doc:reference/arrays.scalars.html#numpy.single) | `float` | プラットフォームで定義された単精度浮動小数点数：通常は符号ビット、指数部8ビット、仮数部23ビット。 |
| [numpy.float64](doc:reference/arrays.scalars.html#numpy.float64) | [numpy.double](doc:reference/arrays.scalars.html#numpy.double) | `double` | プラットフォームで定義された倍精度浮動小数点数：通常は符号ビット、指数部11ビット、仮数部52ビット。 |
| `numpy.float96`または[numpy.float128](doc:reference/arrays.scalars.html#numpy.float128) | [numpy.longdouble](doc:reference/arrays.scalars.html#numpy.longdouble) | `long double` | プラットフォームで定義された拡張精度浮動小数点数。 |
| [numpy.complex64](doc:reference/arrays.scalars.html#numpy.complex64) | [numpy.csingle](doc:reference/arrays.scalars.html#numpy.csingle) | `float complex` | 2つの単精度浮動小数点数（実部と虚部）で表す複素数。 |
| [numpy.complex128](doc:reference/arrays.scalars.html#numpy.complex128) | [numpy.cdouble](doc:reference/arrays.scalars.html#numpy.cdouble) | `double complex` | 2つの倍精度浮動小数点数（実部と虚部）で表す複素数。 |
| `numpy.complex192`または[numpy.complex256](doc:reference/arrays.scalars.html#numpy.complex256) | [numpy.clongdouble](doc:reference/arrays.scalars.html#numpy.clongdouble) | `long double complex` | 2つの拡張精度浮動小数点数（実部と虚部）で表す複素数。 |

これらの多くはプラットフォームに依存して定義されるため、固定サイズの別名も用意されています（[サイズ付きの別名](doc:reference/arrays.scalars.html#sized-aliases)を参照）。

## 配列スカラー {#array-scalars}

NumPyは一般に、配列の要素を配列スカラー（dtypeが関連付けられたスカラー）として返します。配列スカラーはPythonのスカラーとは異なりますが、ほとんどの場合は同じように使えます（主な例外はv2.xより古いPythonのバージョンで、整数の配列スカラーをリストやタプルのインデックスとして使えません）。例外もいくつかあります。たとえば、コードがスカラーのとても特殊な属性を必要とする場合や、値がPythonのスカラーかどうかを明示的に調べる場合です。一般に、このような問題は、対応するPythonの型の関数（例：[int](https://docs.python.org/ja/3/library/functions.html#int)、[float](https://docs.python.org/ja/3/library/functions.html#float)、[complex](https://docs.python.org/ja/3/library/functions.html#complex)、[str](https://docs.python.org/ja/3/library/stdtypes.html#str)）を使って、配列スカラーをPythonのスカラーに明示的に変換すれば、簡単に解決できます。

配列スカラーを使う一番の利点は、配列の型が保たれることです（Pythonには、`int16`などに対応するスカラー型がないことがあります）。そのため、配列スカラーを使うと、値が配列の中にあるかどうかにかかわらず、配列とスカラーの動作が必ず同じになります。NumPyのスカラーには、配列と同じメソッドの多くもあります。

## オーバーフローエラー {#overflow-errors}

NumPyの数値型はサイズが固定されているため、値がデータ型で使えるより多くのメモリを必要とする場合に、オーバーフローエラーが起こることがあります。たとえば、[[power|numpy.power]]は、64ビット整数では`100 ** 9`を正しく評価しますが、32ビット整数では-1486618624（誤り）を返します。

@@12@@

整数のオーバーフローについて、NumPyとPythonの整数型の動作は大きく異なります。NumPyの整数がPythonの[int](https://docs.python.org/ja/3/library/functions.html#int)と同じように動作すると期待している利用者は、混乱するかもしれません。NumPyと違って、Pythonの[int](https://docs.python.org/ja/3/library/functions.html#int)のサイズは可変です。つまり、Pythonの整数はどんな整数でも収まるように拡張でき、オーバーフローしません。

NumPyには、整数と浮動小数点数の最小値と最大値を確認するために、それぞれ[[iinfo|numpy.iinfo]]と[[finfo|numpy.finfo]]があります。

@@13@@

64ビット整数でも小さすぎる場合は、結果を浮動小数点数にキャストするとよいでしょう。浮動小数点数で表せる値の範囲は、より広くなりますが、正確ではありません。

@@14@@

## 浮動小数点の精度 {#floating-point-precision}

NumPyの多くの関数、特に`numpy.linalg`の関数は、浮動小数点演算を使います。コンピュータでの10進数の表し方のために、浮動小数点演算ではわずかな誤差が生じることがあります。たとえば、浮動小数点数を含む基本的な算術演算では、次のようになります。

@@15@@

このような場合は、厳密に等しいかどうかを調べるのではなく、[[isclose|np.isclose]]などの関数を使って値を比較することをおすすめします。

@@16@@

この例の[[isclose|np.isclose]]は、相対許容誤差を適用することで、浮動小数点の計算で生じるわずかな誤差を考慮します。小さなしきい値に収まる結果は、近いと見なされます。

計算の精度についての情報は、[Floating-Point Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)を参照してください。

## 拡張精度 {#extended-precision}

Pythonの浮動小数点数は、通常は64ビットの浮動小数点数で、[numpy.float64](doc:reference/arrays.scalars.html#numpy.float64)とほぼ同等です。特殊な状況では、より精度の高い浮動小数点数を使うと役立つことがあります。numpyでこれが可能かどうかは、ハードウェアと開発環境によって決まります。具体的には、x86マシンには80ビット精度のハードウェア浮動小数点があり、ほとんどのCコンパイラはこれを`long double`型として提供しています。しかし、（Windowsのビルドで標準の）MSVCでは、`long double`は`double`（64ビット）と同じです。NumPyは、コンパイラの`long double`を[numpy.longdouble](doc:reference/arrays.scalars.html#numpy.longdouble)（複素数は`np.clongdouble`）として使えるようにしています。使っているnumpyが何を提供しているかは、`np.finfo(np.longdouble)`で調べられます。

NumPyには、Cの`long double`より精度の高いdtypeはありません。特に、128ビットのIEEE四倍精度データ型（FORTRANの`REAL*16`）は使えません。

メモリを効率よく整列させるため、[numpy.longdouble](doc:reference/arrays.scalars.html#numpy.longdouble)は通常、96ビットか128ビットになるようにゼロのビットで埋めて格納されます。どちらが効率的かは、ハードウェアと開発環境によって決まります。通常、32ビットのシステムでは96ビットに、64ビットのシステムでは128ビットに埋められます。`np.longdouble`は、システムのデフォルトになるように埋められます。`np.float96`と`np.float128`は、特定の埋め方が必要な利用者のために用意されています。名前に反して、`np.float96`と`np.float128`の精度は`np.longdouble`と同じです。つまり、ほとんどのx86マシンでは80ビット、標準的なWindowsのビルドでは64ビットです。

[numpy.longdouble](doc:reference/arrays.scalars.html#numpy.longdouble)の精度がPythonの[float](https://docs.python.org/ja/3/library/functions.html#float)より高くても、Pythonは値を`float`に通すことが多いため、その追加の精度は失われやすいことに注意してください。たとえば、`%`書式化演算子は、引数を標準のPythonの型に変換する必要があります。そのため、小数点以下の桁数を多く指定しても、拡張精度を保つことはできません。`1 + np.finfo(np.longdouble).eps`という値でコードをテストすると役立つことがあります。
