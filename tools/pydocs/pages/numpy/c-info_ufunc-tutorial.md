# 独自のufuncを書く

> 我に力あり！
>
> — *He-Man*

## 新しいユニバーサル関数の作成 {#creating-a-new-universal-function}

これを読む前に、[Pythonインタープリターの拡張と埋め込み](https://docs.python.org/ja/3/extending/index.html)の第1節のチュートリアルと[NumPyを拡張する方法](doc:user/c-info.how-to-extend.html)を読むか、ざっと目を通して、PythonのCの拡張の基礎を知っておくと役に立ちます。

umathモジュールは、多くのufuncを作成する、コンピューターが生成したCのモジュールです。ユニバーサル関数を作成する方法の例が、非常に多く含まれています。ufuncの仕組みを利用する独自のufuncを作成することも、難しくありません。入力に対して要素ごとに操作したい関数があるとします。新しいufuncを作成すると、次のことを扱える関数が得られます。

- ブロードキャスト
- N次元のループ
- メモリの使用量を最小限に抑えた自動的な型変換
- 省略可能な出力の配列

独自のufuncを作成することは難しくありません。必要なのは、サポートしたいデータ型ごとの1次元ループだけです。各1次元ループは特定のシグネチャを持たなければならず、固定サイズのデータ型のufuncしか使えません。組み込みのデータ型で動作する新しいufuncを作成するための関数の呼び出しを、以下で示します。ユーザー定義のデータ型のufuncを登録するには、別の仕組みを使います。

以降のいくつかの節で、独自のufuncを作成するために簡単に修正できるコードの例を示します。これらの例は、統計モデリングでよく使われる関数であるロジット関数を、段階的に完全なもの、または複雑なものにしていったものです。ロジットは、IEEE標準（具体的にはIEEE 754）の魔法のおかげで、以下で作成するロジット関数のすべてが自動的に次の動作をする点でも興味深い関数です。

@@1@@

関数を書く人が、infやnanを手動で伝播させなくてよいので、これは素晴らしいことです。

## ufuncではない拡張の例 {#example-non-ufunc-extension}

比較のためと、読者の理解に役立てるために、numpyを使わない、`logit`のCの拡張の簡単な実装を示します。

これには3つのファイルが必要です。1つ目は、実際のコードを含むCのファイルです。残りの2つは、モジュールの作成方法を記述するプロジェクトファイルです。

@@2@@

モジュールを作成するには、Pythonのパッケージと同じように進めます。まず、ビルドバックエンドを定義する`pyproject.toml`ファイルを作成し、次に、コードのコンパイル方法を記述する、そのバックエンド用の別のファイルを作成します。バックエンドには、numpy自体が使っている`meson-python`を推奨しますが、以下では、より古い`setuptools`を使う方法も示します。

<Tabs>
<TabItem value="meson" label="meson">

`pyproject.toml`と`meson.build`の例です。

@@3@@

@@4@@

</TabItem>
<TabItem value="setuptools" label="setuptools">

`pyproject.toml`と`setup.py`の例です。

@@5@@

@@6@@

</TabItem>
</Tabs>

どちらの場合も、次のコマンドで`spam`パッケージをビルドしてインストールできます。

@@7@@

`spam`モジュールをPythonにインポートすると、`spam.logit`でロジットを呼び出せます。上で使った関数は、そのままではnumpyの配列に適用できないことに注意してください。適用するには、[[vectorize|numpy.vectorize]]を呼び出さなければなりません。次に例を示します。

@@8@@

結果のロジット関数は高速ではありません。`numpy.vectorize`は、単に`spam.logit`をループで呼び出すだけです。ループはCのレベルで行われますが、numpyの配列は、絶えず解析されては作り直されます。これにはコストがかかります。筆者が`numpy.vectorize(spam.logit)`を以下で作成するロジットのufuncと比較したところ、ロジットのufuncのほうがほぼちょうど4倍高速でした。もちろん、関数の性質によって、高速化の度合いはこれより大きくも小さくもなります。

## 1つのdtypeのNumPyのufuncの例 {#example-numpy-ufunc-for-one-dtype}

簡単にするため、単一のdtypeである`'f8'`、つまり`double`のufuncを示します。前の節と同じように、まず`.c`ファイルを示し、次に、このufuncを含む`npufunc`モジュールの作成に使うファイルを示します。

ufuncの実際の計算に対応するコードの場所には、`/* BEGIN main ufunc computation */`と`/* END main ufunc computation */`の印が付いています。独自のufuncを作成するために変更しなければならないのは、主にこの2つの行の間のコードです。

@@9@@

モジュールの作成に必要なファイルについて、前の例との主な違いは、numpyへの依存関係を宣言する必要があることです。

<Tabs>
<TabItem value="meson" label="meson">

`pyproject.toml`と`meson.build`の例です。

@@10@@

@@11@@

</TabItem>
<TabItem value="setuptools" label="setuptools">

`pyproject.toml`と`setup.py`の例です。

@@12@@

@@13@@

</TabItem>
</Tabs>

これをインストールすると、次のようにインポートして使えます。

@@14@@

## 複数のdtypeのNumPyのufuncの例 {#example-numpy-ufunc-with-multiple-dtypes}

次に、上の例を、float、double、long doubleの内側のループを持つ完全な`logit`のufuncに拡張します。ここでは上と同じビルドファイルを使えますが、ソースファイルを`single_type_logit.c`から`multi_type_logit.c`に変える必要があります。

ufuncの実際の計算に対応するコードの場所には、`/* BEGIN main ufunc computation */`と`/* END main ufunc computation */`の印が付いています。独自のufuncを作成するために変更しなければならないのは、主にこの2つの行の間のコードです。

@@15@@

これをインストールすると、次のようにインポートして使えます。

@@16@@

:::note
独自のufuncで`float16`（半精度）をサポートするのは、Cでの表現が標準的でなく、変換が必要になるため、より複雑です。上のコードは`float16`の入力を処理できますが、`float32`に変換して処理します。そのため結果も`float32`になりますが、`npufunc.logit(a, out=np.empty_like(a))`のように適切な出力を渡すと、`float16`に変換し直せます。実際の`float16`のループの例は、numpyのソースコードを参照してください。
:::

## 複数の引数と戻り値を持つNumPyのufuncの例 {#example-numpy-ufunc-with-multiple-arguments-return-values}

複数の引数を持つufuncを作成することは難しくありません。ここでは、ロジットのufuncのコードを修正して、`(A * B, logit(A * B))`を計算します。簡単にするため、doubleのループだけを作成します。

ここでも、Cのコードだけを示します。モジュールの作成に必要なファイルは前と同じで、ソースファイル名を`multi_arg_logit.c`に置き換えるだけだからです。

Cのファイルは次のとおりです。生成されるufuncは、2つの引数`A`と`B`を取ります。最初の要素が`A * B`、2番目の要素が`logit(A * B)`のタプルを返します。ブロードキャストと、ufuncのその他のすべての性質を自動的にサポートすることに注目してください。

@@17@@

## 構造化配列のdtypeを引数に取るNumPyのufuncの例 {#example-numpy-ufunc-with-structured-array-dtype-arguments}

この例は、構造化配列のdtypeのufuncを作成する方法を示しています。例として、dtypeが`'u8,u8,u8'`の2つの配列を加算する簡単なufuncを示します。[[c:PyUFunc_FromFuncAndData]]の呼び出しでは、独自のdtypeや構造化配列のdtypeのufuncを登録できないため、手順はほかの例と少し異なります。ufuncの設定を完了するには、[[c:PyUFunc_RegisterLoopForDescr]]も呼び出す必要があります。

ここでも、Cのコードだけを示します。モジュールの作成に必要なファイルは前とまったく同じで、ソースファイルが`add_triplet.c`になるだけだからです。

@@18@@

使用例は次のとおりです。

@@19@@
