# 性能の向上

チュートリアルのこの部分では、Cython、Numba、[[eval()|pandas.eval()]]を使って、pandasの[[DataFrame]]を操作する特定の関数を高速化する方法を調べます。一般に、CythonとNumbaを使うと、[[eval()|pandas.eval()]]を使うより大きく高速化できますが、ずっと多くのコードが必要になります。

:::note

性能の向上に関心がある場合は、このチュートリアルの手順に従うことに加えて、pandasの[推奨の依存ライブラリ](doc:getting_started/install.html#install-recommended-dependencies)をインストールすることを強くおすすめします。これらの依存ライブラリは、多くの場合デフォルトではインストールされませんが、あれば速度が向上します。

:::

## Cython（pandasのC拡張を書く） {#cython-writing-c-extensions-for-pandas}

多くの用途では、純粋なPythonとNumPyでpandasを書けば十分です。しかし、計算量の多い用途では、処理を[cython](https://cython.org/)に任せることで、かなり高速化できることがあります。

このチュートリアルは、Pythonでできる限りのリファクタリングを済ませていることを前提としています。たとえば、forループを取り除いたり、NumPyのベクトル化を利用したりすることです。まずPythonで最適化することには、常に価値があります。

このチュートリアルでは、遅い計算をCython化する「典型的な」手順を説明します。[Cythonのドキュメントの例](https://docs.cython.org/en/latest/src/quickstart/cythonize.html)を、pandasで使います。最終的なCython化した方法は、純粋なPythonの方法より約100倍高速です。

:::note[訳注]

このページの実行時間は、この訳のためにコードを実行し直して測ったものです。環境が違うため、本文に書かれた倍率とは一致しないことがあります。

:::

### 純粋なPython {#pure-python}

行ごとに関数を適用したい[[DataFrame]]があります。

@@1@@

純粋なPythonの関数は次のとおりです。

@@2@@

[[DataFrame.apply()]]を（行ごとに）使って、結果を得ます。

@@3@@

[IPythonのマジック関数prun](https://ipython.readthedocs.io/en/stable/interactive/magics.html#magic-prun)を使って、この操作のどこに時間がかかっているかを見てみましょう。

@@4@@

時間の大部分は`integrate_f`か`f`の中で使われているので、この2つの関数のCython化に力を注ぎます。

### 単純なCython {#plain-cython}

まず、CythonのマジックをIPythonにインポートする必要があります。

@@5@@

では、関数をそのままCythonにコピーしましょう。

@@6@@

@@7@@

これで、純粋なPythonの方法と比べて、性能が3分の1向上しました。

### Cの型の宣言 {#declaring-c-types}

関数の変数と戻り値の型に注釈を付け、`cdef`と`cpdef`を使うと、性能を向上させられます。

@@8@@

@@9@@

関数にCの型の注釈を付けると、元のPythonの実装と比べて、性能が10倍以上向上します。

### ndarrayを使う {#using-ndarray}

もう一度プロファイルを取ると、各行から[[Series]]を作り、インデックスとSeriesの両方から`__getitem__`を（各行で3回）呼び出すことに時間がかかっています。これらのPython関数の呼び出しはコストが高く、`np.ndarray`を渡すと改善できます。

@@10@@

@@11@@

この実装は、0の配列を作り、`integrate_f_typed`を各行に適用した結果を入れます。Cythonでは、[[Series]]オブジェクトをループするより、`ndarray`をループするほうが高速です。

`apply_integrate_f`は`np.ndarray`を受け取るように型付けされているので、この関数を使うには[[Series.to_numpy()]]の呼び出しが必要です。

@@12@@

前の実装と比べて、性能が10倍近く向上しました。

### コンパイラー指示子の無効化 {#disabling-compiler-directives}

時間の大部分は、`apply_integrate_f`で使われるようになりました。Cythonの`boundscheck`と`wraparound`の確認を無効にすると、さらに性能を高められます。

@@13@@

@@14@@

@@15@@

ただし、メモリのアクセスが確認されないので、ループのインデックス`i`が配列の無効な位置にアクセスすると、セグメンテーション違反が起こります。`boundscheck`と`wraparound`について詳しくは、Cythonのドキュメントの[コンパイラー指示子](https://cython.readthedocs.io/en/latest/src/userguide/source_files_and_compilation.html#compiler-directives)を参照してください。

## Numba（JITコンパイル） {#numba-jit-compilation}

Cythonのコードを静的にコンパイルする代わりに、[Numba](https://numba.pydata.org/)の動的な実行時（JIT）コンパイラーを使う方法があります。

Numbaでは、純粋なPythonの関数を書き、`@jit`でデコレートすると、ネイティブの機械語にJITコンパイルできます。性能は、C、C++、Fortranと同程度です。

Numbaは、インポート時、実行時、または（付属のpyccツールを使って）静的に、LLVMコンパイラー基盤を使って最適化された機械語を生成します。NumbaはPythonをCPUまたはGPUで動作するようにコンパイルでき、Pythonの科学技術ソフトウェア群と統合できるように設計されています。

:::note

`@jit`のコンパイルは、関数の実行時間にオーバーヘッドを加えるので、特に小さなデータセットでは、性能上の利点が得られないことがあります。関数を実行するたびにコンパイルのオーバーヘッドがかかるのを避けるために、関数の[キャッシュ](https://numba.readthedocs.io/en/stable/developer/caching.html)を検討してください。

:::

Numbaは、pandasで2つの方法で使えます。

1. pandasの一部のメソッドで、`engine="numba"`キーワードを指定する
2. `@jit`でデコレートした独自のPython関数を定義し、[[Series]]や[[DataFrame]]の基になるNumPy配列を（[[Series.to_numpy()]]を使って）関数に渡す

### pandasのNumbaエンジン {#pandas-numba-engine}

Numbaがインストールされていれば、pandasの一部のメソッドで`engine="numba"`を指定し、Numbaを使ってメソッドを実行できます。`engine="numba"`に対応するメソッドには、`engine_kwargs`キーワードもあります。これは辞書を受け取り、`@jit`デコレーターに渡す`"nogil"`キーと`"parallel"`キーをブール値で指定できます。`engine_kwargs`を指定しない場合、特に断りがなければ、デフォルトは`{"nogil": False, "parallel": False}`です。

:::note

性能に関しては、Numbaのエンジンを使って**関数を初めて実行するときは遅くなります**。Numbaで関数のコンパイルのオーバーヘッドがかかるからです。しかし、JITコンパイルされた関数はキャッシュされるので、以降の呼び出しは高速になります。一般に、Numbaのエンジンは、データ点が多い場合（たとえば100万以上）に高い性能を発揮します。

@@16@@

:::

コンピューターに複数のCPUがある場合は、`parallel`を`True`に設定して1つより多いCPUを利用すると、性能が最も大きく向上します。pandasは内部で、numbaを利用して[[DataFrame]]の列にわたる計算を並列化します。そのため、この性能上の利点があるのは、列の多い[[DataFrame]]の場合だけです。

@@17@@

### 独自の関数の例 {#custom-function-examples}

`@jit`でデコレートした独自のPython関数は、[[Series.to_numpy()]]でNumPy配列の表現を渡すと、pandasのオブジェクトで使えます。

@@18@@

@@19@@

この例では、Numbaを使うほうがCythonより高速でした。

Numbaを使って、ベクトルの観測を利用者が明示的にループする必要のない、ベクトル化された関数を書くこともできます。ベクトル化された関数は、自動的に各行に適用されます。各観測を2倍にする次の例を考えてみましょう。

@@20@@

@@21@@

### 注意点 {#caveats}

Numbaが最も得意とするのは、NumPy配列に数値関数を適用する関数の高速化です。対応していない[Python](https://numba.readthedocs.io/en/stable/reference/pysupported.html)や[NumPy](https://numba.readthedocs.io/en/stable/reference/numpysupported.html)のコードを含む関数を`@jit`でコンパイルしようとすると、コンパイルは[オブジェクトモード](https://numba.readthedocs.io/en/stable/glossary.html#term-object-mode)に戻り、おそらく関数は速くなりません。Numbaのモードの問題の解決方法について詳しくは、[Numbaのトラブルシューティングのページ](https://numba.readthedocs.io/en/stable/user/troubleshoot.html)を参照してください。

`parallel=True`を使う（たとえば`@jit(parallel=True)`）と、スレッドの層が安全でない動作をする場合に、`SIGABRT`が起こることがあります。`parallel=True`のJIT関数を実行する前に、[安全なスレッドの層を指定](https://numba.readthedocs.io/en/stable/user/threading-layer.html#selecting-a-threading-layer-for-safe-parallel-execution)できます。

一般に、Numbaの使用中にセグメンテーション違反（`SIGSEGV`）が起きた場合は、[Numbaのissueトラッカー](https://github.com/numba/numba/issues/new/choose)に報告してください。

## `eval()`による式の評価 {#expression-evaluation-via-eval}

トップレベルの関数[[eval()|pandas.eval()]]は、[[Series]]と[[DataFrame]]の式の評価を実装しています。式の評価では、操作を文字列で表せます。大きな[[DataFrame]]で十分に複雑な式の場合は、算術式とブール式をすべて一度に評価することで、性能が向上する可能性があります。

:::note

単純な式や、小さなDataFrameを含む式には、[[eval()]]を使わないでください。実際、小さな式やオブジェクトでは、[[eval()]]は普通のPythonより何桁も遅くなります。目安として、[[eval()]]を使うのは、行数が100,000を超える[[DataFrame]]があり、**しかも**式に複数の操作が含まれる場合だけにするとよいでしょう。単純な式（たとえば、1つの比較や算術演算）では、[[DataFrame]]の大きさに関係なく、[[eval()]]のオーバーヘッドが加わって遅くなります。

:::

### 対応している構文 {#supported-syntax}

[[eval()|pandas.eval()]]は、次の操作に対応しています。

- 左シフト（`<<`）と右シフト（`>>`）の演算子を除く算術演算（例：`df + 2 * pi / s ** 4 % 42 - the_golden_ratio`）
- 連鎖した比較を含む比較演算（例：`2 < df < df2`）
- ブール演算（例：`df < df2 and df3 < df4 or not df_bool`）
- `list`と`tuple`のリテラル（例：`[1, 2]`や`(1, 2)`）
- 属性へのアクセス（例：`df.a`）
- 添字の式（例：`df[0]`）
- 単純な変数の評価（例：`pd.eval("df")`）（あまり役には立ちません）
- 数学関数：`sin`、`cos`、`exp`、`log`、`expm1`、`log1p`、`sqrt`、`sinh`、`cosh`、`tanh`、`arcsin`、`arccos`、`arctan`、`arccosh`、`arcsinh`、`arctanh`、`abs`、`arctan2`、`log10`

次のPythonの構文は**使えません**。

- 式
    - 数学関数以外の関数の呼び出し
    - `is`/`is not`の操作
    - `if`式
    - `lambda`式
    - `list`/`set`/`dict`の内包表記
    - `dict`と`set`のリテラル式
    - `yield`式
    - ジェネレーター式
    - スカラー値だけからなるブール式
- 文
    - [単純文](https://docs.python.org/ja/3/reference/simple_stmts.html)も[複合文](https://docs.python.org/ja/3/reference/compound_stmts.html)も使えない。これには`for`、`while`、`if`が含まれる

### ローカル変数 {#local-variables}

式の中で使いたいローカル変数は、名前の前に`@`の文字を置いて、*明示的に参照*しなければなりません。この仕組みは、[[DataFrame.query()]]と[[DataFrame.eval()]]の両方で同じです。たとえば、次のようにします。

@@22@@

ローカル変数の前に`@`を付けないと、変数が定義されていないという例外が送出されます。

[[DataFrame.eval()]]と[[DataFrame.query()]]では、これにより、式の中で同じ名前のローカル変数と[[DataFrame]]の列を使えます。

@@23@@

:::warning

`@`の接頭辞がその文脈で定義されていないために使えない場合、[[eval()|pandas.eval()]]は例外を送出します。

@@24@@

この場合は、標準のPythonと同じように、変数をそのまま参照してください。

@@25@@

:::

### `pandas.eval()`のパーサー {#pandas-eval-parsers}

式の構文のパーサーは2種類あります。

デフォルトの`'pandas'`パーサーでは、クエリのような操作（比較、論理積、論理和）を、より直感的な構文で表せます。特に、演算子`&`と`|`の優先順位は、対応するブール演算`and`と`or`の優先順位と等しくなります。

たとえば、上の論理積は括弧なしで書けます。または、`'python'`パーサーを使って、Pythonの厳密な意味論に従わせることもできます。

@@26@@

同じ式を、[`and`](https://docs.python.org/ja/3/reference/expressions.html#and)という語でつなぐこともできます。

@@27@@

ここでの[`and`](https://docs.python.org/ja/3/reference/expressions.html#and)と[`or`](https://docs.python.org/ja/3/reference/expressions.html#or)の演算子の優先順位は、Pythonと同じです。

### `pandas.eval()`のエンジン {#pandas-eval-engines}

式のエンジンは2種類あります。

`'numexpr'`エンジンは、より性能の高いエンジンで、大きな[[DataFrame]]では、標準のPythonの構文と比べて性能が向上する可能性があります。このエンジンには、任意の依存ライブラリ`numexpr`をインストールする必要があります。

`'python'`エンジンは、ほかの評価エンジンと比べるテストを除いて、一般に役に**立ちません**。[[eval()]]を`engine='python'`で使っても、性能上の利点は**まったくなく**、かえって性能が悪くなることもあります。

@@28@@

@@29@@

### `DataFrame.eval()`メソッド {#the-dataframe-eval-method}

トップレベルの[[eval()|pandas.eval()]]関数に加えて、[[DataFrame]]の「文脈」で式を評価することもできます。

@@30@@

[[eval()|pandas.eval()]]で有効な式は、[[DataFrame.eval()]]でもすべて有効です。さらに、評価したい列の前に[[DataFrame]]の名前を付けなくてよいという利点があります。

加えて、式の中で列に代入できます。これにより、*数式による評価*ができます。代入先は、新しい列名でも既存の列名でもよく、有効なPythonの識別子でなければなりません。

@@31@@

新しい列や変更した列を持つ[[DataFrame]]のコピーが返り、元のフレームは変わりません。

@@32@@

複数行の文字列を使うと、複数の列に代入できます。

@@33@@

標準のPythonで同じことをするには、次のようにします。

@@34@@

### `eval()`の性能の比較 {#eval-performance-comparison}

[[eval()|pandas.eval()]]は、大きな配列を含む式に向いています。

@@35@@

[[DataFrame]]の算術演算：

@@36@@

@@37@@

[[DataFrame]]の比較：

@@38@@

@@39@@

軸がそろっていない[[DataFrame]]の算術演算：

@@40@@

@@41@@

:::note

次のような操作は、Pythonで行ってください。

@@42@@

`bool`型でも`np.bool_`型でもないスカラーのオペランドで、ブール演算やビット演算を行おうとすると、例外が送出されます。

:::

計算に使うフレームの大きさと、[[eval()|pandas.eval()]]の実行時間の関係を示すグラフです。2本の線は、2つの異なるエンジンです。

![フレームの行数と、2つのエンジンでのpandas.eval()の実行時間の関係を示すグラフ](./img/eval-perf.png)

[[eval()|pandas.eval()]]で`numexpr`エンジンを使う性能上の利点が得られるのは、[[DataFrame]]がおよそ100,000行を超える場合だけです。その場合でも、利点は式の複雑さによって変わります。式に含まれる操作が多いほど、高速化の可能性が大きくなります。単純な式（たとえば`df["a"] + df["b"]`）では、[[DataFrame]]の大きさに関係なく、標準のPythonやNumPyの操作のほうが高速です。[[eval()]]の解析とコンパイルのオーバーヘッドが、`numexpr`による利点を上回るからです。

このグラフは、`numpy.random.randn()`で生成した浮動小数点数の値を含む3列の[[DataFrame]]と、式`a + b * (c ** 2 + b ** 2 - a) / (a * c) ** 3`を使って作りました。

### `numexpr`による式の評価の制限 {#expression-evaluation-limitations-with-numexpr}

object dtypeになる式や、`NaT`があるために日時の操作を含む式は、Pythonの空間で評価しなければなりません。しかし、式の一部は`numexpr`で評価できます。例を示します。

@@43@@

比較の数値の部分（`nums == 1`）は`numexpr`が、オブジェクトの部分（`strings == 'a'`）はPythonが評価します。
