# NumPyとの相互運用性

NumPyのndarrayオブジェクトは、配列の構造を持つデータを操作するための高レベルのAPIと、[ストライドを使ったRAM上の格納方式](doc:reference/arrays.html#arrays)に基づくそのAPIの具体的な実装の両方を提供します。このAPIは強力でかなり汎用的ですが、具体的な実装には制限があります。データセットが大きくなり、NumPyがさまざまな新しい環境やアーキテクチャで使われるようになるにつれて、ストライドを使ったRAM上の格納方式が適さない場合が出てきました。そのため、さまざまなライブラリが、それぞれの用途のためにこのAPIを再実装してきました。これには、GPUの配列（[CuPy](https://cupy.dev/)）、疎な配列（[scipy.sparse](https://docs.scipy.org/doc/scipy/reference/sparse.html)、[PyData/Sparse](https://sparse.pydata.org/)）、並列の配列（[Dask](https://docs.dask.org/)の配列）のほか、[TensorFlow](https://www.tensorflow.org/)や[PyTorch](https://pytorch.org/)などの深層学習フレームワークにある、NumPyに似たさまざまな実装が含まれます。同じように、NumPyのAPIの上に機能を追加して構築されたプロジェクトも数多くあります。例えば、ラベルとインデックスの付いた配列（[XArray](https://xarray.dev/)）、自動微分（[JAX](https://jax.readthedocs.io/)）、マスク付き配列（[numpy.ma](doc:reference/maskedarray.generic.html#module-numpy.ma)）、物理単位（[astropy.units](https://docs.astropy.org/en/stable/units/)、[pint](https://pint.readthedocs.io/)、[unyt](https://unyt.readthedocs.io/)）などです。

それでも利用者は、使い慣れたNumPyのAPIでこれらの配列を操作し、移植の手間を最小限（理想的にはゼロ）に抑えて既存のコードを再利用したいと考えます。この目標のために、NumPyに合わせた高レベルのAPIを持つ多次元配列の実装向けに、さまざまなプロトコルが定義されています。

大まかに言うと、NumPyとの相互運用に使う機能は3つのグループに分けられます。

1. 外部のオブジェクトをndarrayに変換する方法
2. 実行をNumPyの関数から別の配列ライブラリに委ねる方法
3. NumPyの関数を使い、外部のオブジェクトのインスタンスを返す方法

以下で、これらの機能を説明します。

## 1. NumPyで任意のオブジェクトを使う {#1-using-arbitrary-objects-in-numpy}

NumPyのAPIの、相互運用性に関する1つ目の機能群は、可能な限り外部のオブジェクトをNumPyの配列として扱えるようにします。NumPyの関数が外部のオブジェクトに出会うと、次の順番で試します。

1. バッファプロトコル。[PythonのC APIのドキュメント](https://docs.python.org/ja/3/c-api/buffer.html)で説明されています。
2. `__array_interface__`プロトコル。[このページ](doc:reference/arrays.interface.html#arrays-interface)で説明されています。Pythonのバッファプロトコルの前身で、ほかのCの拡張からNumPyの配列の内容にアクセスする方法を定義しています。
3. `__array__()`メソッド。任意のオブジェクトに対して、自身を配列に変換するよう求めます。

バッファプロトコルと`__array_interface__`プロトコルでは、オブジェクトが自身のメモリレイアウトを記述し、残りはすべてNumPyが行います（可能であればコピーなしで）。それができない場合は、オブジェクト自身が`__array__()`から`ndarray`を返す責任を負います。

[DLPack](https://dmlc.github.io/dlpack/latest/index.html)は、言語やデバイスに依存しない方法で外部のオブジェクトをNumPyの配列に変換する、もう1つのプロトコルです。NumPyは、DLPackを使ってオブジェクトを暗黙にndarrayへ変換することはありません。その代わりに、`__dlpack__`メソッドを実装した任意のオブジェクトを受け取り、NumPyのndarray（通常は入力オブジェクトのデータバッファのビュー）を出力する関数[[from_dlpack|numpy.from_dlpack]]を提供しています。`__dlpack__`プロトコルの詳細は、[DLPackのPythonの仕様](https://dmlc.github.io/dlpack/latest/python_spec.html#python-spec)のページで説明されています。

### `dtype`の相互運用性 {#dtype-interoperability}

配列オブジェクトの`__array__()`と同じように、`__numpy_dtype__`を定義すると、独自のdtypeオブジェクトをNumPyと相互運用できるようになります。`__numpy_dtype__`は、NumPyのdtypeのインスタンスを返さなければなりません（`np.float64`はdtypeのインスタンスではなく、`np.dtype(np.float64)`がdtypeのインスタンスであることに注意してください）。

:::note[バージョン2.4で追加]
NumPy 2.4より前は、`.dtype`属性が同じように扱われていました。NumPy 2.4以降は両方を受け付け、`__numpy_dtype__`を実装していれば`.dtype`は調べられません。
:::

### 配列インターフェイスプロトコル {#the-array-interface-protocol}

[配列インターフェイスプロトコル](doc:reference/arrays.interface.html#arrays-interface)は、配列に似たオブジェクトが互いのデータバッファを再利用する方法を定義しています。その実装は、次の属性やメソッドが存在することに依存しています。

- `__array_interface__`：配列に似たオブジェクトの形状と要素の型、省略可能なデータバッファのアドレスとストライドを含むPythonの辞書
- `__array__()`：配列に似たオブジェクトの、NumPyのndarrayとしてのコピーかビューを返すメソッド

`__array_interface__`属性は、直接調べられます。

@@1@@

`__array_interface__`属性を使うと、オブジェクトのデータをインプレースで操作することもできます。

@@2@@

`arr`と`new_arr`が同じデータバッファを共有していることを確認できます。

@@3@@

### `__array__()`メソッド {#the-array-method}

[`__array__()`](doc:reference/arrays.classes.html#numpy.class.__array__)メソッドは、これを実装したNumPyに似たオブジェクト（配列、配列インターフェイスを公開する任意のオブジェクト、`__array__()`メソッドが配列を返すオブジェクト、入れ子のシーケンス）を、NumPyの配列として使えるようにします。可能であれば、`__array__()`を使って、配列に似たオブジェクトの、NumPyのndarrayとしてのビューを作成します。そうでなければ、データを新しいndarrayオブジェクトにコピーします。これは最適ではありません。配列をndarrayに強制変換すると、元のオブジェクトと、それが持っていた属性や動作が失われるため、性能の問題が生じたり、コピーが必要になったり、メタデータが失われたりすることがあるためです。

このメソッドのシグネチャは`__array__(self, dtype=None, copy=None)`にします。渡された`dtype`が`None`ではなく、オブジェクトのデータ型と異なる場合は、指定された型にキャストします。`copy`が`None`の場合は、`dtype`引数のために必要なときだけコピーを作成します。`copy=True`の場合は、常にコピーを作成します。`copy=False`の場合は、コピーが必要であれば例外を発生させます。

クラスが古いシグネチャ`__array__(self)`を実装している場合、`np.array(a)`を呼び出すと、`dtype`引数と`copy`引数がないという警告が出ます。

### DLPackプロトコル {#the-dlpack-protocol}

[DLPack](https://dmlc.github.io/dlpack/latest/index.html)プロトコルは、ストライドを使ったN次元配列オブジェクトのメモリレイアウトを定義しています。データの交換のために、次の構文を提供します。

1. 関数[[from_dlpack|numpy.from_dlpack]]。`__dlpack__`メソッドを持つ（配列）オブジェクトを受け取り、そのメソッドを使って、`x`のデータを含む新しい配列を構築します。
2. 配列オブジェクトの`__dlpack__(self, stream=None)`メソッドと`__dlpack_device__`メソッド。`from_dlpack`の中から呼び出され、配列がどのデバイスにあるかを問い合わせ（例えばGPUが複数ある場合に、正しいストリームを渡すために必要になることがあります）、データにアクセスします。

バッファプロトコルとは異なり、DLPackでは、CPU以外のデバイス（VulkanやGPUなど）にあるデータを含む配列を交換できます。NumPyはCPUしかサポートしていないため、データがCPU上にあるオブジェクトしか変換できません。しかし、[PyTorch](https://pytorch.org/)や[CuPy](https://cupy.dev/)のようなほかのライブラリは、このプロトコルを使ってGPU上のデータを交換できます。

## 2. 変換せずに外部のオブジェクトを操作する {#2-operating-on-foreign-objects-without-converting}

NumPyのAPIが定義する2つ目のメソッド群を使うと、実行をNumPyの関数から別の配列ライブラリに委ねられます。

次の関数を考えます。

@@4@@

[[exp|np.exp]]は[ufunc](doc:user/basics.ufuncs.html#ufuncs-basics)なので、ndarrayを要素ごとに操作します。一方、[[mean|np.mean]]は、配列の軸の1つに沿って操作します。

`f`は、NumPyのndarrayオブジェクトに直接適用できます。

@@5@@

この関数が、NumPyに似た任意の配列オブジェクトでも同じようにうまく動作するようにしたいとします。

NumPyでは、次のインターフェイスを通じて、クラスが、計算を独自の方法で処理したいことを示せます。

- `__array_ufunc__`：サードパーティのオブジェクトが、[ufunc](doc:user/basics.ufuncs.html#ufuncs-basics)をサポートし、オーバーライドできるようにします。
- `__array_function__`：ユニバーサル関数のための`__array_ufunc__`プロトコルの対象にならない、NumPyの機能全般を扱います。

外部のオブジェクトが`__array_ufunc__`プロトコルか`__array_function__`プロトコルを実装していれば、明示的に変換しなくても操作できます。

### `__array_ufunc__`プロトコル {#the-array-ufunc-protocol}

[ユニバーサル関数（略してufunc）](doc:user/basics.ufuncs.html#ufuncs-basics)は、決まった数の特定の入力を取り、決まった数の特定の出力を生成する関数を「ベクトル化」したラッパーです。すべての入力の引数がndarrayであるとは限らない場合、ufunc（とそのメソッド）の出力はndarrayになるとは限りません。実際、入力のどれかが`__array_ufunc__`メソッドを定義していると、制御は完全にその関数に渡ります。つまり、ufuncがオーバーライドされます。その（ndarrayではない）オブジェクトに定義された`__array_ufunc__`メソッドは、NumPyのufuncにアクセスできます。ufuncの構造は明確に定義されているため、外部の`__array_ufunc__`メソッドは、`.at()`や`.reduce()`などのufuncの属性を利用できます。

サブクラスは、デフォルトの`ndarray.__array_ufunc__`メソッドをオーバーライドすることで、NumPyのufuncが適用されたときの動作を変えられます。このメソッドはufuncの代わりに実行され、操作の結果を返すか、要求された操作が実装されていない場合は`NotImplemented`を返します。

### `__array_function__`プロトコル {#the-array-function-protocol}

下流のプロジェクトを支えられるだけの範囲のNumPyのAPIに対応するには、`__array_ufunc__`だけでは足りません。NumPyの関数の引数が制御を受け取り、実行を別の関数（例えばGPUや並列の実装）に振り向けることを、プロジェクト間で安全で一貫した方法で可能にするプロトコルを実装する必要があります。

`__array_function__`の意味は`__array_ufunc__`とよく似ています。ただし、操作は、ufuncのインスタンスとメソッドではなく、任意の呼び出し可能オブジェクトで指定されます。詳細は[NEP 18](https://numpy.org/neps/nep-0018-array-function-protocol.html)を参照してください。

## 3. 外部のオブジェクトを返す {#3-returning-foreign-objects}

3つ目の機能群は、NumPyの関数の実装を使い、戻り値を外部のオブジェクトのインスタンスに変換し直すためのものです。`__array_finalize__`メソッドと`__array_wrap__`メソッドは、NumPyの関数の戻り値の型を必要に応じて指定できるように、裏側で動作します。

`__array_finalize__`メソッドは、新しいインスタンスが作られるさまざまな方法にサブクラスが対応できるように、NumPyが提供している仕組みです。このメソッドは、ndarrayのサブクラス（サブタイプ）であるオブジェクトから、システムが内部で新しい配列を割り当てるたびに呼び出されます。構築後に属性を変更したり、「親」からメタ情報を更新したりするために使えます。

`__array_wrap__`メソッドは「処理を締めくくる」ものです。つまり、（利用者が定義した関数などの）任意のオブジェクトが、戻り値の型を設定し、属性やメタデータを更新できるようにします。これは`__array__`メソッドの逆と見ることができます。`__array_wrap__`を実装したすべてのオブジェクトの最後に、このメソッドが、*配列の優先度*が最も高い入力オブジェクトか、出力オブジェクトが指定されていればそのオブジェクトに対して呼び出されます。`__array_priority__`属性は、返すオブジェクトのPythonの型に複数の可能性がある状況で、どの型のオブジェクトを返すかを決めるために使われます。例えば、サブクラスはこのメソッドを使って、配列を利用者に返す前に、出力の配列をサブクラスのインスタンスに変換し、メタデータを更新できます。

これらのメソッドの詳細は、[ndarrayのサブクラス化](doc:user/basics.subclassing.html#basics-subclassing)と[ndarrayのサブタイプ化に固有の機能](doc:user/c-info.beyond-basics.html#specific-array-subtyping)を参照してください。

## 相互運用性の例 {#interoperability-examples}

### 例：pandasの`Series`オブジェクト {#example-pandas-series-objects}

次の例を考えます。

@@6@@

`ser`はndarrayでは**ありません**が、[`__array_ufunc__`プロトコルを実装している](https://pandas.pydata.org/docs/user_guide/dsintro.html#dataframe-interoperability-with-numpy-functions)ため、ndarrayであるかのようにufuncを適用できます。

@@7@@

ほかのndarrayとの演算もできます。

@@8@@

### 例：PyTorchのテンソル {#example-pytorch-tensors}

[PyTorch](https://pytorch.org/)は、GPUとCPUを使った深層学習のために最適化されたテンソルライブラリです。PyTorchの配列は、一般に*テンソル*と呼ばれます。テンソルはNumPyのndarrayに似ていますが、GPUやその他のハードウェアアクセラレーターで動作できる点が異なります。実際、テンソルとNumPyの配列は、同じメモリを共有できることが多く、その場合はデータをコピーする必要がありません。

@@9@@

`x_np`と`x_tensor`は異なる種類のオブジェクトであることに注意してください。

@@10@@

それでも、明示的に変換しなくても、PyTorchのテンソルをNumPyの配列として扱えます。

@@11@@

この関数の戻り値の型が、最初のデータの型と互換であることにも注目してください。

:::warning[警告]
このようにndarrayとテンソルを混在させると便利なことがありますが、推奨されません。CPU以外のテンソルでは動作せず、特殊なケースでは予想外の動作になります。ndarrayをテンソルに明示的に変換してください。
:::

:::note
PyTorchは、`__array_function__`も`__array_ufunc__`も実装していません。内部では、`Tensor.__array__()`メソッドが、テンソルのデータバッファのビューとしてNumPyのndarrayを返しています。詳細は、[こちらのイシュー](https://github.com/pytorch/pytorch/issues/24015)と[`__torch_function__`の実装](https://github.com/pytorch/pytorch/blob/master/torch/overrides.py)を参照してください。
:::

`torch.Tensor`はndarrayのサブクラスではありませんが、ここでも`__array_wrap__`が動作しているのを確認できます。

@@12@@

PyTorchは、NumPyの関数からテンソルを受け取れるように`__array_wrap__`を実装しています。これを直接変更すると、これらの関数が返すオブジェクトの型を制御できます。

### 例：CuPyの配列 {#example-cupy-arrays}

CuPyは、PythonからGPUで高速に計算するための、NumPyとSciPyに互換の配列ライブラリです。CuPyは、[NumPyのndarrayに相当するもの](https://docs.cupy.dev/en/stable/reference/ndarray.html)である`cupy.ndarray`を実装することで、NumPyのインターフェイスのサブセットを実装しています。

@@13@@

`cupy.ndarray`オブジェクトは、`__array_ufunc__`インターフェイスを実装しています。これにより、CuPyの配列にNumPyのufuncを適用できます（操作は、そのufuncに対応するCuPyのCUDA/ROCmの実装に委ねられます）。

@@14@@

これらの操作の戻り値の型が、最初の型と一致していることに注目してください。

@@15@@

詳細は、[CuPyのドキュメントのこのページ](https://docs.cupy.dev/en/stable/reference/ufunc.html)を参照してください。

`cupy.ndarray`は`__array_function__`インターフェイスも実装しているため、次のような操作もできます。

@@16@@

CuPyは、`cupy.ndarray`オブジェクトに対するNumPyの関数の多くを実装していますが、すべてではありません。詳細は、[CuPyのドキュメント](https://docs.cupy.dev/en/stable/user_guide/difference.html)を参照してください。

### 例：Daskの配列 {#example-dask-arrays}

Daskは、Pythonの並列計算のための柔軟なライブラリです。Dask Arrayは、ブロック化したアルゴリズムを使って大きな配列を多数の小さな配列に分割し、NumPyのndarrayインターフェイスのサブセットを実装しています。これにより、複数のコアを使って、メモリに収まらない配列の計算ができます。

Daskは、`__array__()`と`__array_ufunc__`をサポートしています。

@@17@@

:::note
Daskは遅延評価を行います。計算の結果は、`compute()`を呼び出して求めるまで計算されません。
:::

詳細は、[Dask Arrayのドキュメント](https://docs.dask.org/en/stable/array.html)と[Daskの配列とNumPyの配列の相互運用性の範囲](https://docs.dask.org/en/stable/array.html#scope)を参照してください。

### 例：DLPack {#example-dlpack}

いくつかのPythonのデータサイエンスライブラリが、`__dlpack__`プロトコルを実装しています。その中には、[PyTorch](https://pytorch.org/)と[CuPy](https://cupy.dev/)があります。このプロトコルを実装しているライブラリの完全な一覧は、[DLPackのドキュメントのこのページ](https://dmlc.github.io/dlpack/latest/index.html)にあります。

PyTorchのCPUのテンソルをNumPyの配列に変換します。

@@18@@

インポートした配列は読み取り専用なので、書き込みやインプレースの操作は失敗します。

@@19@@

インポートした配列をインプレースで操作するには、コピーを作成する必要がありますが、メモリを二重に使うことになります。非常に大きな配列では行わないでください。

@@20@@

:::note
NumPyはGPUデバイスをサポートしていないため、GPUのテンソルを、コピーなしで直接NumPyの配列に変換することはできません。ただし、DLPack v1以降では、`device`パラメーターによるデバイス間のコピーがサポートされています。

@@21@@

データバッファがあるデバイスを両方のライブラリがサポートしていれば、`__dlpack__`プロトコルを使えます（例えば[PyTorch](https://pytorch.org/)と[CuPy](https://cupy.dev/)）。

@@22@@
:::

同じように、NumPyの配列をPyTorchのテンソルに変換できます。

@@23@@

読み取り専用の配列はエクスポートできません。

@@24@@

## 参考資料 {#further-reading}

- [配列インターフェイスプロトコル](doc:reference/arrays.interface.html#arrays-interface)
- [独自の配列コンテナの作成](doc:user/basics.dispatch.html#basics-dispatch)
- [特別な属性とメソッド](doc:reference/arrays.classes.html#special-attributes-and-methods)（`__array_ufunc__`プロトコルと`__array_function__`プロトコルの詳細）
- [ndarrayのサブクラス化](doc:user/basics.subclassing.html#basics-subclassing)（`__array_wrap__`メソッドと`__array_finalize__`メソッドの詳細）
- [ndarrayのサブタイプ化に固有の機能](doc:user/c-info.beyond-basics.html#specific-array-subtyping)（`__array_finalize__`、`__array_wrap__`、`__array_priority__`の実装の詳細）
- [NumPyのロードマップ：相互運用性](https://numpy.org/neps/roadmap.html)
- [PyTorchのドキュメントの、NumPyとの橋渡しについての説明](https://pytorch.org/tutorials/beginner/blitz/tensor_tutorial.html#bridge-to-np-label)
