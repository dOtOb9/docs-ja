# 疎なデータ構造

pandasには、疎なデータを効率的に保存するためのデータ構造があります。これらは、一般的な「ほとんどが0」という意味で疎であるとは限りません。特定の値（`NaN`/欠損値。ただし、0を含む任意の値を選べます）に一致するデータを省いて「圧縮された」オブジェクトと考えられます。圧縮された値は、実際には配列に保存されません。

@@1@@

dtypeが`Sparse[float64, nan]`であることに注目してください。`nan`は、配列の中の`nan`である要素が実際には保存されず、`nan`でない要素だけが保存されることを意味します。`nan`でない要素のdtypeは`float64`です。

疎なオブジェクトがあるのは、メモリ効率のためです。ほとんどがNAの、大きな[[DataFrame]]があるとします。

@@2@@

見てのとおり、密度（「圧縮」されていない値の割合）は非常に低くなっています。この疎なオブジェクトは、（pickle化した）ディスク上でも、Pythonインタープリターの中でも、使うメモリがずっと少なくなります。

@@3@@

機能の面では、密なオブジェクトとほぼ同じ動作をするはずです。

## SparseArray {#sparsearray}

[[arrays.SparseArray]]は、疎な値の配列を保存するための[[api.extensions.ExtensionArray|ExtensionArray]]です（拡張配列について詳しくは、[dtype](doc:user_guide/basics.html#basics-dtypes)を参照してください）。`fill_value`と異なる値だけを保存する、1次元のndarrayのようなオブジェクトです。

@@4@@

疎な配列は、[`numpy.asarray()`](https://numpy.org/doc/stable/reference/generated/numpy.asarray.html)で通常の（密な）ndarrayに変換できます。

@@5@@

## SparseDtype {#sparsedtype}

`SparseArray.dtype`プロパティは、2つの情報を保存します。

1. 疎でない値のdtype
2. スカラーのfill_value（埋める値）

@@6@@

[[SparseDtype]]は、dtypeだけを渡して作れます。

@@7@@

この場合は、デフォルトの埋める値が使われます（NumPyのdtypeでは、多くの場合、そのdtypeの「欠損」を表す値です）。このデフォルトを変えるには、埋める値を明示的に渡します。

@@8@@

最後に、文字列の別名`'Sparse[dtype]'`を使うと、多くの場所で疎なdtypeを指定できます。

@@9@@

## 疎なデータのアクセサー {#sparse-accessor}

pandasには、文字列データの`.str`、カテゴリカルデータの`.cat`、日時のようなデータの`.dt`と同じような、`.sparse`アクセサーがあります。この名前空間には、疎なデータ専用の属性とメソッドがあります。

@@10@@

このアクセサーは、`SparseDtype`のデータだけで使えます。また、scipyのCOO行列から疎なデータを持つSeriesを作るために、[[Series]]クラス自体でも使えます。

[[DataFrame]]にも`.sparse`アクセサーが追加されました。詳しくは[疎なデータのアクセサーのAPI](doc:reference/frame.html#api-frame-sparse)を参照してください。

## 疎なデータの計算 {#sparse-calculation}

[[arrays.SparseArray]]にNumPyの[ufunc](https://numpy.org/doc/stable/reference/ufuncs.html)を適用でき、結果として[[arrays.SparseArray]]が得られます。

@@11@@

*ufunc*は`fill_value`にも適用されます。これは、密にしたときに正しい結果を得るために必要です。

@@12@@

**変換**

データを疎から密に変換するには、`.sparse`アクセサーを使います。

@@13@@

密から疎に変換するには、[[SparseDtype]]を指定して[[DataFrame.astype()]]を使います。

@@14@@

## `scipy.sparse`との連携 {#interaction-with-scipy-sparse}

疎な行列から、疎な値を持つ[[DataFrame]]を作るには、[[DataFrame.sparse.from_spmatrix()]]を使います。

@@15@@

すべての疎な形式に対応していますが、CSC（Compressed Sparse Column）形式でない行列は変換され、必要に応じてデータがコピーされます。[[DataFrame]]をCOO形式の疎なSciPyの行列に戻すには、[[DataFrame.sparse.to_coo()]]メソッドを使います。

@@16@@

[[Series.sparse.to_coo()]]は、[[MultiIndex]]をインデックスとする疎な値を持つ[[Series]]を、[`scipy.sparse.coo_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.coo_matrix.html)に変換します。

このメソッドには、2つ以上のレベルを持つ[[MultiIndex]]が必要です。

@@17@@

次の例では、`MultiIndex`の1番目と2番目のレベルが行のラベルを、3番目と4番目のレベルが列のラベルを定義するように指定して、[[Series]]を2次元配列の疎な表現に変換します。最終的な疎な表現で、列と行のラベルを並べ替えることも指定します。

@@18@@

行と列に異なるラベルを指定する（そして並べ替えない）と、異なる疎な行列になります。

@@19@@

`scipy.sparse.coo_matrix`から、疎な値を持つ[[Series]]を作るための便利なメソッド[[Series.sparse.from_coo()]]もあります。

@@20@@

（`dense_index=False`の）デフォルトの動作では、nullでない要素だけを含む[[Series]]が返ります。

@@21@@

`dense_index=True`を指定すると、行列の行と列の座標の直積がインデックスになります。疎な行列が十分に大きい（そして疎な）場合、（`dense_index=False`と比べて）かなりのメモリを使うことに注意してください。

@@22@@
