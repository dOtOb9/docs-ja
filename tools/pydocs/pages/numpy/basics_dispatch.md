# 独自の配列コンテナの作成

NumPyのディスパッチの仕組みは、numpyのバージョンv1.16で導入されました。numpyのAPIと互換性があり、numpyの機能の独自の実装を提供する、独自のN次元配列コンテナを作るための推奨の方法です。用途には、複数のノードに分散したN次元配列である[dask](https://docs.dask.org/en/stable/)の配列や、GPU上のN次元配列である[cupy](https://docs-cupy.chainer.org/en/stable/)の配列があります。

独自の配列コンテナの作成についての包括的なドキュメントは、次を参照してください。

- [NumPyとの相互運用性](doc:user/basics.interoperability.html#basics-interoperability)：`__array_ufunc__`プロトコルと`__array_function__`プロトコルを扱う、中心となるガイド
- [特別な属性とメソッド](doc:reference/arrays.classes.html#special-attributes-and-methods)：`__array__()`メソッドを実装するためのドキュメントと例は、`class.__array__()`を参照

NumPyは、`__array_ufunc__`プロトコルと`__array_function__`プロトコルを実装した独自の配列コンテナのテストに役立つユーティリティを、`numpy.testing.overrides`名前空間で提供しています。

NumPyの関数を`__array_ufunc__`でオーバーライドできるかどうかを調べるには、[[testing.overrides.allows_array_ufunc_override|allows_array_ufunc_override]]を使えます。

@@1@@

同様に、[[testing.overrides.allows_array_function_override|allows_array_function_override]]を使うと、関数を`__array_function__`でオーバーライドできるかどうかを調べられます。

NumPyのAPIでオーバーライドできるすべての関数の一覧も取得できます。`__array_function__`プロトコルをサポートする関数は[[testing.overrides.get_overridable_numpy_array_functions|get_overridable_numpy_array_functions]]で、`__array_ufunc__`プロトコルをサポートする関数は[[testing.overrides.get_overridable_numpy_ufuncs|get_overridable_numpy_ufuncs]]で得られます。どちらの関数も、NumPyの公開APIにある関数の集合を返します。利用者が定義したufuncや、NumPyに依存するほかのライブラリで定義されたufuncは、これらの集合に含まれません。

独自の配列コンテナのより本格的な例は、[daskのソースコード](https://github.com/dask/dask)と[cupyのソースコード](https://github.com/cupy/cupy)を参照してください。

[NEP 18](https://numpy.org/neps/nep-0018-array-function-protocol.html)も参照してください。
