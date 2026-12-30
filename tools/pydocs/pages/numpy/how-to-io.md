# ファイルの読み書き

このページでは、よくある用途を取り上げます。入出力ルーチンのすべては、[入出力](doc:reference/routines.io.html#routines-io)を参照してください。

## テキストファイルと[CSV](https://en.wikipedia.org/wiki/Comma-separated_values)ファイルの読み込み {#reading-text-and-csv-files}

### 欠損値がない場合 {#with-no-missing-values}

[[loadtxt|numpy.loadtxt]]を使います。

### 欠損値がある場合 {#with-missing-values}

[[genfromtxt|numpy.genfromtxt]]を使います。

[[genfromtxt|numpy.genfromtxt]]は、次のどちらかを行います。

- **欠損値をマスクした**[マスク配列](doc:reference/maskedarray.generic.html#maskedarray-generic)を返す（`usemask=True`の場合）
- `filling_values`で指定した値で**欠損値を埋める**（デフォルトは、浮動小数点数では`np.nan`、整数では-1）

#### 空白以外の区切り文字を使う場合 {#with-non-whitespace-delimiters}

@@1@@

##### マスク配列の出力 {#masked-array-output}

@@2@@

##### 配列の出力 {#array-output}

@@3@@

##### 埋める値を指定した配列の出力 {#array-output-specified-fill-in-value}

@@4@@

#### 空白で区切られている場合 {#whitespace-delimited}

[[genfromtxt|numpy.genfromtxt]]は、次の場合に、空白で区切られた、欠損値のあるデータファイルも解析できます。

- **各フィールドの幅が固定されている**：`delimiter`引数に幅を指定します。

  @@5@@

- **特別な値（例：「x」）が欠損したフィールドを示す**：その値を`missing_values`引数に指定します。

  @@6@@

- **欠損値のある行を飛ばしたい**：`invalid_raise=False`に設定します。

  @@7@@

- **区切り文字の空白文字が、欠損データを示す空白と異なる**：たとえば、列が`\t`で区切られている場合、欠損データが1つ以上のスペースからなっていれば認識されます。

  @@8@@

## .npyまたは.npz形式のファイルの読み込み {#read-a-file-in-npy-or-npz-format}

選択肢は次のとおりです。

- [[load|numpy.load]]を使う。[[save|numpy.save]]、[[savez|numpy.savez]]、[[savez_compressed|numpy.savez_compressed]]のどれで生成したファイルも読み込める。

- メモリマッピングを使う。[[lib.format.open_memmap|numpy.lib.format.open_memmap]]を参照。

## NumPyで読み戻すファイルへの書き込み {#write-to-a-file-to-be-read-back-by-numpy}

### バイナリ {#binary}

[[save|numpy.save]]を使います。複数の配列を格納するには、[[savez|numpy.savez]]または[[savez_compressed|numpy.savez_compressed]]を使います。

dtypeにpickle化が必要なPythonオブジェクトが含まれている場合を除き、[セキュリティと移植性](#save-restore-using-a-pickle-file)のために`allow_pickle=False`に設定してください。

マスク配列は[現在は保存できません](doc:reference/generated/numpy.ma.MaskedArray.tofile.html)。そのほかの任意の配列のサブクラスも保存できません。

### 人が読める形式 {#human-readable}

[[save|numpy.save]]と[[savez|numpy.savez]]は、バイナリファイルを作ります。**人が読めるファイルを書き込む**には、[[savetxt|numpy.savetxt]]を使います。配列は1次元か2次元に限られ、複数のファイル用の`savetxtz`はありません。

### 大きな配列 {#large-arrays}

[大きな配列の書き込みと読み込み](#write-or-read-large-arrays)を参照してください。

## 任意の形式のバイナリファイル（「バイナリブロブ」）の読み込み {#read-an-arbitrarily-formatted-binary-file-binary-blob}

[構造化配列](doc:user/basics.rec.html)を使います。

**例：**

`.wav`ファイルのヘッダーは、`data_size`バイトの実際の音声データの前にある、44バイトのブロックです。

@@9@@

`.wav`ファイルのヘッダーをNumPyの構造化dtypeで表すと、次のようになります。

@@10@@

この`.wav`の例は、説明のためのものです。実際に`.wav`ファイルを読み込むには、Pythonの組み込みモジュール[wave](https://docs.python.org/ja/3/library/wave.html#module-wave)を使ってください。

（Pauli Virtanenの[Advanced NumPy](https://lectures.scientific-python.org/advanced/advanced_numpy/index.html#advanced-numpy)を改変したものです。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)でライセンスされています。）

## 大きな配列の書き込みと読み込み {#write-or-read-large-arrays}

**大きすぎてメモリに収まらない配列**は、メモリマッピングを使うと、メモリ上の通常の配列のように扱えます。

- [[ndarray.tofile|numpy.ndarray.tofile]]または[[ndarray.tobytes|numpy.ndarray.tobytes]]で書き込んだ生の配列データは、[[memmap|numpy.memmap]]で読み込めます。

  @@11@@

- [[save|numpy.save]]で出力した（つまり、numpyの形式を使った）ファイルは、[[load|numpy.load]]に`mmap_mode`キーワード引数を指定して読み込めます。

  @@12@@

メモリマッピングには、データのチャンク化や圧縮などの機能がありません。NumPyで使える、より機能の充実した形式とライブラリには、次のものがあります。

- **HDF5**：[h5py](https://www.h5py.org/)または[PyTables](https://www.pytables.org/)。
- **Zarr**：[Zarrのチュートリアル](https://zarr.readthedocs.io/en/stable/user-guide/arrays/#reading-and-writing-data)を参照。
- **NetCDF**：[scipy.io.netcdf_file](https://docs.scipy.org/doc/scipy/reference/generated/scipy.io.netcdf_file.html)。

memmap、Zarr、HDF5の長所と短所の比較は、[pythonspeed.com](https://pythonspeed.com/articles/mmap-vs-zarr-hdf5/)を参照してください。

## ほかの（NumPy以外の）ツールで読み込むファイルの書き込み {#write-files-for-reading-by-other-non-numpy-tools}

ほかのツールと**データを交換する**ための形式には、HDF5、Zarr、NetCDFがあります（[大きな配列の書き込みと読み込み](#write-or-read-large-arrays)を参照）。

## JSONファイルの書き込みと読み込み {#write-or-read-a-json-file}

NumPy配列とほとんどのNumPyスカラーは、直接[JSONにシリアル化](https://github.com/numpy/numpy/issues/12481)することが**できません**。代わりに、NumPyの型用の独自の[json.JSONEncoder](https://docs.python.org/ja/3/library/json.html#json.JSONEncoder)を使ってください。これは、好みの検索エンジンで見つけられます。

## pickleファイルを使った保存と復元 {#save-restore-using-a-pickle-file}

できるだけ避けてください。[pickle](https://docs.python.org/ja/3/library/pickle.html)は、誤ったデータや悪意を持って作られたデータに対して安全ではありません。

[[save|numpy.save]]と[[load|numpy.load]]を使ってください。配列のdtypeにPythonオブジェクトが含まれていてpickle化が必要な場合を除き、`allow_pickle=False`に設定してください。

[[load|numpy.load]]と`pickle`サブモジュールは、NumPy 1.26で作られたファイルの非pickle化もサポートしています。

## pandasのDataFrameからNumPy配列への変換 {#convert-from-a-pandas-dataframe-to-a-numpy-array}

[pandas.Series.to_numpy](https://pandas.pydata.org/docs/reference/api/pandas.Series.to_numpy.html)を参照してください。

## `tofile`と`fromfile`を使った保存と復元 {#save-restore-using-tofile-and-fromfile}

一般には、[[save|numpy.save]]と[[load|numpy.load]]を優先してください。

[[ndarray.tofile|numpy.ndarray.tofile]]と[[fromfile|numpy.fromfile]]では、エンディアンと精度の情報が失われるため、一時的な保存以外には適していません。
