# IOツール（テキスト、CSV、HDF5など）

pandasのI/O APIは、[[read_csv()|pandas.read_csv()]]のように呼び出すトップレベルの`reader`（読み込み）関数群で、一般にpandasのオブジェクトを返します。対応する`writer`（書き込み）関数は、[[DataFrame.to_csv()]]のように呼び出すオブジェクトのメソッドです。使える`reader`と`writer`を次の表に示します。

| 形式の種類 | データの説明 | reader | writer |
| --- | --- | --- | --- |
| テキスト | [CSV](https://ja.wikipedia.org/wiki/Comma-Separated_Values) | [read_csv](#csv-text-files) | [to_csv](#writing-to-csv-format) |
| テキスト | 固定幅のテキストファイル | [read_fwf](#files-with-fixed-width-columns) | なし |
| テキスト | [JSON](https://www.json.org/) | [read_json](#reading-json) | [to_json](#writing-json) |
| テキスト | [HTML](https://en.wikipedia.org/wiki/HTML) | [read_html](#reading-html-content) | [to_html](#writing-to-html-files) |
| テキスト | [LaTeX](https://en.wikipedia.org/wiki/LaTeX) | なし | [Styler.to_latex](#latex) |
| テキスト | [XML](https://www.w3.org/standards/xml/core) | [read_xml](#reading-xml) | [to_xml](#writing-xml) |
| テキスト | ローカルのクリップボード | [read_clipboard](#clipboard) | [to_clipboard](#clipboard) |
| バイナリ | [MS Excel](https://en.wikipedia.org/wiki/Microsoft_Excel) | [read_excel](#reading-excel-files) | [to_excel](#writing-excel-files) |
| バイナリ | [OpenDocument](http://opendocumentformat.org) | [read_excel](#opendocument-spreadsheets) | なし |
| バイナリ | [HDF5形式](https://support.hdfgroup.org/documentation/hdf5/latest/_intro_h_d_f5.html) | [read_hdf](#hdf5-pytables) | [to_hdf](#hdf5-pytables) |
| バイナリ | [Feather形式](https://github.com/wesm/feather) | [read_feather](#feather) | [to_feather](#feather) |
| バイナリ | [Parquet形式](https://parquet.apache.org/) | [read_parquet](#parquet) | [to_parquet](#parquet) |
| バイナリ | [Apache Iceberg](https://iceberg.apache.org/) | [read_iceberg](#iceberg) | [to_iceberg](#iceberg) |
| バイナリ | [ORC形式](https://orc.apache.org/) | [read_orc](#orc) | [to_orc](#orc) |
| バイナリ | [Stata](https://en.wikipedia.org/wiki/Stata) | [read_stata](#reading-from-stata-format) | [to_stata](#writing-to-stata-format) |
| バイナリ | [SAS](https://en.wikipedia.org/wiki/SAS_(software)) | [read_sas](#sas-formats) | なし |
| バイナリ | [SPSS](https://en.wikipedia.org/wiki/SPSS) | [read_spss](#spss-formats) | なし |
| バイナリ | [PythonのPickle形式](https://docs.python.org/ja/3/library/pickle.html) | [read_pickle](#pickling) | [to_pickle](#pickling) |
| SQL | [SQL](https://ja.wikipedia.org/wiki/SQL) | [read_sql](#sql-queries) | [to_sql](#sql-queries) |

これらのIOメソッドの一部を大まかに比べた性能の比較は、[こちら](#performance-considerations)にあります。

:::note

`StringIO`クラスを使う例では、Python 3用に`from io import StringIO`でインポートしてください。

:::

## CSVとテキストファイル {#csv-text-files}

テキストファイル（フラットファイルとも呼ばれます）を読み込むための主力の関数は、[[read_csv()]]です。高度な使い方については、[クックブック](doc:user_guide/cookbook.html#cookbook-csv)を参照してください。

### 解析のオプション {#parsing-options}

[[read_csv()]]は、次の一般的な引数を受け付けます。

#### 基本 {#basic}

- `filepath_or_buffer`：各種。ファイルへのパス（[`str`](https://docs.python.org/ja/3/library/stdtypes.html#str)、[`pathlib.Path`](https://docs.python.org/ja/3/library/pathlib.html#pathlib.Path)）、URL（http、ftp、S3の場所を含む）、または`read()`メソッドを持つ任意のオブジェクト（開いたファイルや[`StringIO`](https://docs.python.org/ja/3/library/io.html#io.StringIO)など）。
- `sep`：str。デフォルトは、[[read_csv()]]では`','`、[[read_table()]]では`\t`。使う区切り文字。`sep=None`にすると、Python組み込みの検出ツールである[`csv.Sniffer`](https://docs.python.org/ja/3/library/csv.html#csv.Sniffer)を使って、ファイルの最初の有効な行から区切り文字を検出します。これはPythonの解析エンジンだけが対応していて、自動的にそのエンジンが使われます。さらに、1文字より長く、`'\s+'`でない区切り文字は、正規表現として解釈され、Pythonの解析エンジンが必ず使われます。正規表現の区切り文字は、引用符で囲まれたデータを無視しやすいことに注意してください。正規表現の例：`'\\r\\t'`。
- `delimiter`：str、省略可能。sepの別の引数名。

#### 列とインデックスの位置と名前 {#column-and-index-locations-and-names}

- `header`：intまたはintのリスト。デフォルトは`'infer'`。列名として使い、データの開始位置とする行番号。デフォルトの動作では、列名を推測します。名前を渡さない場合、動作は`header=0`と同じで、列名はファイルの最初の行から推測されます。列名を明示的に渡した場合、動作は`header=None`と同じです。既存の名前を置き換えるには、明示的に`header=0`を渡します。

  headerには、列のMultiIndexに使う行の位置を指定するintのリストも渡せます（例：`[0,1,3]`）。間にある、指定されていない行は飛ばされます（この例の2は飛ばされます）。`skip_blank_lines=True`の場合、この引数はコメント行と空行を無視するので、header=0は、ファイルの最初の行ではなく、データの最初の行を表すことに注意してください。
- `names`：配列のようなもの。デフォルトは`None`。使う列名のリスト。ファイルにヘッダー行がない場合は、明示的に`header=None`を渡してください。このリストに重複があってはいけません。
- `index_col`：int、str、int/strのシーケンス、またはFalse。省略可能。デフォルトは`None`。`DataFrame`の行のラベルとして使う列。文字列の名前か列の番号で指定します。int/strのシーケンスを指定すると、MultiIndexが使われます。

  :::note

  `index_col=False`を使うと、最初の列をインデックスとして使わ*ない*ようにpandasに強制できます。たとえば、各行の終わりに区切り文字のある、形式の崩れたファイルの場合です。

  :::

  デフォルト値の`None`では、pandasが推測します。列のヘッダー行のフィールドの数が、データファイルの本体のフィールドの数と等しい場合は、デフォルトのインデックスが使われます。本体のフィールドの数のほうが多い場合は、本体の残りのフィールドの数がヘッダーのフィールドの数と等しくなるように、最初の列がインデックスとして使われます。

  ヘッダーの後の最初の行を使って、インデックスに入る列の数が決められます。以降の行の列の数が最初の行より少ない場合は、`NaN`で埋められます。

  これは`usecols`で避けられます。列がそのまま使われ、末尾のデータは無視されます。
- `usecols`：リストのようなもの、または呼び出し可能オブジェクト。デフォルトは`None`。列の一部を返します。リストのようなものの場合、すべての要素は、位置（つまり、文書の列の整数の番号）か、`names`で指定した列名または文書のヘッダー行から推測した列名に対応する文字列でなければなりません。`names`を指定した場合、文書のヘッダー行は考慮されません。たとえば、有効なリストのような`usecols`引数は、`[0, 1, 2]`や`['foo', 'bar', 'baz']`です。

  要素の順序は無視されるので、`usecols=[0, 1]`は`[1, 0]`と同じです。要素の順序を保って`data`からDataFrameを作るには、列を`['foo', 'bar']`の順にする場合は`pd.read_csv(data, usecols=['foo', 'bar'])[['foo', 'bar']]`を、`['bar', 'foo']`の順にする場合は`pd.read_csv(data, usecols=['foo', 'bar'])[['bar', 'foo']]`を使います。

  呼び出し可能オブジェクトの場合は、列名に対して関数が評価され、関数がTrueと評価された名前が返ります。

  @@1@@

  cエンジンを使う場合、この引数を使うと、解析時間がずっと短くなり、メモリの使用量も少なくなります。Pythonエンジンは、どの列を取り除くかを決める前にデータを読み込みます。

#### 解析の一般的な設定 {#general-parsing-configuration}

- `dtype`：型の名前、または列 → 型の辞書。デフォルトは`None`。データまたは列のデータ型。例：`{'a': np.float64, 'b': np.int32, 'c': 'Int64'}`。適切な`na_values`の設定とともに`str`か`object`を使うと、dtypeを解釈せずにそのまま保ちます。convertersを指定した場合は、dtypeの変換の**代わりに**それが適用されます。入力としてdefaultdictを指定すると、明示的に挙げていない列のdtypeをデフォルトの値で決められます。
- `dtype_backend`：\{"numpy_nullable", "pyarrow"\}。デフォルトは、NumPyに基づくDataFrame。使うdtype_backend。たとえば、DataFrameでNumPy配列を使うかどうかを決めます。「numpy_nullable」を設定すると、NULL許容の実装があるすべてのdtypeでNULL許容のdtypeが使われ、「pyarrow」を設定すると、すべてのdtypeでpyarrowが使われます。

  dtype_backendは、まだ実験的な機能です。バージョン2.0で追加されました。
- `engine`：\{`'c'`, `'python'`, `'pyarrow'`\}。使う解析エンジン。Cエンジンとpyarrowエンジンのほうが高速で、pythonエンジンのほうが現在は機能がそろっています。pyarrowエンジンはマルチスレッドで動作し、Cエンジンは[十分に大きいファイル](#reading-large-files-in-parallel)を並列に読み込みます。「pyarrow」エンジンでは、一部の機能が未対応か、正しく動作しないことがあります。
- `converters`：辞書。デフォルトは`None`。特定の列の値を変換する関数の辞書。キーは整数か列のラベルです。関数はファイルから読み込んだ生のテキストに適用されるので、空のフィールドは空文字列`''`として渡されます。その後、関数が返した値に`na_values`と`keep_default_na`が適用されます。
- `true_values`：リスト。デフォルトは`None`。`True`とみなす値。
- `false_values`：リスト。デフォルトは`None`。`False`とみなす値。
- `skipinitialspace`：ブール値。デフォルトは`False`。区切り文字の後の空白を飛ばします。
- `skiprows`：リストのようなもの、または整数。デフォルトは`None`。ファイルの先頭で飛ばす行の番号（0から始まる）、または飛ばす行の数（int）。

  呼び出し可能オブジェクトの場合は、行の番号に対して関数が評価され、行を飛ばす場合はTrueを、そうでない場合はFalseを返します。

  @@2@@
- `skipfooter`：int。デフォルトは`0`。ファイルの末尾で飛ばす行の数（engine='c'では未対応）。
- `nrows`：int。デフォルトは`None`。読み込むファイルの行数。大きなファイルを部分的に読み込むのに便利です。
- `low_memory`：ブール値。デフォルトは`True`。内部でファイルをチャンクに分けて処理します。解析中のメモリの使用量は少なくなりますが、異なる型が混ざって推測される可能性があります。型が混ざらないようにするには、`False`に設定するか、`dtype`引数で型を指定してください。どちらの場合も、ファイル全体が1つの`DataFrame`に読み込まれることに注意してください。データをチャンクで返すには、`chunksize`引数か`iterator`引数を使います。（Cの解析器でだけ有効です）
- `memory_map`：ブール値。デフォルトはFalse。`filepath_or_buffer`にファイルパスを指定した場合、ファイルオブジェクトを直接メモリにマップし、そこから直接データにアクセスします。このオプションを使うと、I/Oのオーバーヘッドがなくなるので、性能が向上する可能性があります。

#### NAと欠損データの扱い {#na-and-missing-data-handling}

- `na_values`：スカラー、str、リストのようなもの、または辞書。デフォルトは`None`。NA/NaNとして認識する追加の文字列。辞書を渡すと、列ごとのNAの値を指定できます。デフォルトでNaNと解釈される値の一覧は、下の[NAの値の定数](#na-values)を参照してください。
- `keep_default_na`：ブール値。デフォルトは`True`。データを解析するときに、デフォルトのNaNの値を含めるかどうか。`na_values`を渡すかどうかによって、次のように動作します。
  - `keep_default_na`が`True`で、`na_values`を指定した場合、解析に使うデフォルトのNaNの値に`na_values`が加えられます。
  - `keep_default_na`が`True`で、`na_values`を指定しない場合、解析にはデフォルトのNaNの値だけが使われます。
  - `keep_default_na`が`False`で、`na_values`を指定した場合、解析には`na_values`で指定したNaNの値だけが使われます。
  - `keep_default_na`が`False`で、`na_values`を指定しない場合、どの文字列もNaNとして解析されません。

  `na_filter`に`False`を渡すと、`keep_default_na`引数と`na_values`引数は無視されることに注意してください。
- `na_filter`：ブール値。デフォルトは`True`。欠損値の印（空文字列とna_valuesの値）を検出します。NAのないデータでは、`na_filter=False`を渡すと、大きなファイルを読み込む性能が向上する可能性があります。
- `verbose`：ブール値。デフォルトは`False`。数値でない列に入れられたNAの値の数を表示します。
- `skip_blank_lines`：ブール値。デフォルトは`True`。`True`の場合、空行をNaNの値と解釈せずに飛ばします。

#### 日時の扱い {#datetime-handling}

- `parse_dates`：ブール値、またはintか名前のリスト。デフォルトは`False`。
  - `True`の場合 → インデックスの解析を試みます。
  - `[1, 2, 3]`の場合 → 列1、2、3を、それぞれ別々の日付の列として解析を試みます。

  :::note

  iso8601形式の日付には、高速な処理の経路があります。

  :::
- `date_format`：str、または列 → 書式の辞書。デフォルトは`None`。`parse_dates`とともに使うと、この書式に従って日付を解析します。もっと複雑な場合は、`object`として読み込んでから、必要に応じて[[to_datetime()]]を適用してください。バージョン2.0.0で追加されました。
- `dayfirst`：ブール値。デフォルトは`False`。DD/MM形式の日付。国際的な形式とヨーロッパの形式です。
- `cache_dates`：ブール値。デフォルトはTrue。Trueの場合、変換済みの重複しない日付のキャッシュを使って、日時の変換を適用します。重複する日付の文字列、特にタイムゾーンのオフセットがあるものを解析するときに、かなり高速になる可能性があります。

#### 反復 {#iteration}

- `iterator`：ブール値。デフォルトは`False`。反復や、`get_chunk()`によるチャンクの取得のために、`TextFileReader`オブジェクトを返します。
- `chunksize`：int。デフォルトは`None`。反復のために`TextFileReader`オブジェクトを返します。下の[反復とチャンク](#iterating-through-files-chunk-by-chunk)を参照してください。

#### 引用符、圧縮、ファイル形式 {#quoting-compression-and-file-format}

- `compression`：\{`'infer'`, `'gzip'`, `'bz2'`, `'zip'`, `'xz'`, `'zstd'`, `None`, `dict`\}。デフォルトは`'infer'`。ディスク上のデータをその場で展開するためのもの。「infer」の場合、`filepath_or_buffer`がパスのようなもので、「.gz」、「.bz2」、「.zip」、「.xz」、「.zst」で終わるなら、それぞれgzip、bz2、zip、xz、zstandardを使い、それ以外なら展開しません。「zip」を使う場合、ZIPファイルに含まれる読み込み対象のデータファイルは1つだけでなければなりません。展開しない場合は`None`に設定します。キー`'method'`を\{`'zip'`, `'gzip'`, `'bz2'`, `'zstd'`\}のどれかに設定した辞書も渡せます。そのほかのキーと値の組は、`zipfile.ZipFile`、`gzip.GzipFile`、`bz2.BZ2File`、`zstandard.ZstdDecompressor`に渡されます。たとえば、`compression={'method': 'gzip', 'compresslevel': 1, 'mtime': 1}`を渡すと、圧縮が速くなり、再現可能なgzipアーカイブを作れます。
- `thousands`：str。デフォルトは`None`。桁区切りの文字。
- `decimal`：str。デフォルトは`'.'`。小数点として認識する文字。たとえば、ヨーロッパのデータでは`','`を使います。
- `float_precision`：文字列。デフォルトはNone。Cエンジンが浮動小数点数の値に使う変換器を指定します。選択肢は、通常の変換器の`None`、高精度の変換器の`high`、往復できる変換器の`round_trip`です。
- `lineterminator`：str（長さ1）。デフォルトは`None`。ファイルを行に分ける文字。Cの解析器でだけ有効です。
- `quotechar`：str（長さ1）。引用符で囲まれた項目の始まりと終わりを表す文字。引用符で囲まれた項目には区切り文字を含めることができ、その区切り文字は無視されます。
- `quoting`：int、または`csv.QUOTE_*`のインスタンス。デフォルトは`0`。`csv.QUOTE_*`定数に従って、フィールドの引用符の動作を制御します。`QUOTE_MINIMAL`（0）、`QUOTE_ALL`（1）、`QUOTE_NONNUMERIC`（2）、`QUOTE_NONE`（3）のどれかを使います。
- `doublequote`：ブール値。デフォルトは`True`。`quotechar`を指定し、`quoting`が`QUOTE_NONE`でない場合に、フィールドの**中**の連続する2つの`quotechar`を、1つの`quotechar`と解釈するかどうかを指定します。
- `escapechar`：str（長さ1）。デフォルトは`None`。quotingが`QUOTE_NONE`のときに、区切り文字をエスケープするために使う1文字の文字列。
- `comment`：str。デフォルトは`None`。行の残りを解析しないことを示します。行の先頭にある場合は、その行全体が無視されます。この引数は1文字でなければなりません。（`skip_blank_lines=True`である限り）空行と同じように、行全体がコメントの行は、`header`引数では無視されますが、`skiprows`では無視されません。たとえば、`comment='#'`で、「#empty\na,b,c\n1,2,3」を`header=0`で解析すると、「a,b,c」がヘッダーとして扱われます。
- `encoding`：str。デフォルトは`None`。UTFの読み書きで使うエンコーディング（例：`'utf-8'`）。[Pythonの標準エンコーディングの一覧](https://docs.python.org/ja/3/library/codecs.html#standard-encodings)。
- `dialect`：str、または[`csv.Dialect`](https://docs.python.org/ja/3/library/csv.html#csv.Dialect)のインスタンス。デフォルトは`None`。指定すると、この引数は、`delimiter`、`doublequote`、`escapechar`、`skipinitialspace`、`quotechar`、`quoting`引数の値（デフォルトかどうかに関係なく）を上書きします。値を上書きする必要がある場合は、ParserWarningが出ます。詳しくは、[`csv.Dialect`](https://docs.python.org/ja/3/library/csv.html#csv.Dialect)のドキュメントを参照してください。

#### エラー処理 {#error-handling}

- `on_bad_lines`：\{'error', 'warn', 'skip'\}。デフォルトは「error」。不正な行（フィールドが多すぎる行）に出会ったときに何をするかを指定します。使える値は次のとおりです。
  - 「error」：不正な行に出会うと、ParserErrorを送出します。
  - 「warn」：不正な行に出会うと、警告を表示して、その行を飛ばします。
  - 「skip」：不正な行に出会っても、エラーも警告も出さずに飛ばします。

### 列のデータ型の指定 {#specifying-column-data-types}

`DataFrame`全体、または個々の列のデータ型を指定できます。

@@3@@

幸い、pandasには、列の`dtype`が1つだけになるようにする方法がいくつかあります。これらの概念に慣れていない場合は、dtypeについては[こちら](doc:user_guide/basics.html#basics-dtypes)を、pandasの`object`の変換については[こちら](doc:user_guide/basics.html#basics-object-conversion)を参照してください。

たとえば、[[read_csv()]]の`converters`引数を使えます。

@@4@@

または、データを読み込んだ後に、[[to_numeric()]]関数を使ってdtypeを変換できます。

@@5@@

これは、解析できたものをすべて浮動小数点数に変換し、解析できなかったものを`NaN`にします。

最終的に、dtypeが混ざった列をどのように読み込むかは、個々の必要によって決まります。上の場合、データの異常を`NaN`にしたいなら、おそらく[[to_numeric()]]が最善の方法です。しかし、型に関係なくすべてのデータを変換したいなら、[[read_csv()]]の`converters`引数を試す価値があります。

:::note

場合によっては、dtypeが混ざった列を含む異常なデータを読み込むと、一貫しないデータセットになります。列のdtypeの推測をpandasに任せると、解析エンジンは、データセット全体を一度に見るのではなく、データのチャンクごとにdtypeを推測します。その結果、dtypeが混ざった列ができることがあります。たとえば、

@@6@@

この結果、読み込んだデータのdtypeが混ざっていたため、`mixed_df`では、列の特定のチャンクは`int` dtypeに、ほかは`str`になります。列全体は、dtypeが混ざった列に使われる`object`の`dtype`になることに注意してください。

:::

`dtype_backend="numpy_nullable"`を設定すると、すべての列がNULL許容のdtypeになります。

@@7@@

### カテゴリカルのdtypeの指定 {#specifying-categorical-dtype}

`dtype='category'`か`dtype=CategoricalDtype(categories, ordered)`を指定すると、`Categorical`の列を直接解析できます。

@@8@@

辞書で指定すると、個々の列を`Categorical`として解析できます。

@@9@@

`dtype='category'`を指定すると、順序なしの`Categorical`になります。その`categories`は、下で説明する数値とブール値の推測を行った後の、データにある重複しない値です。カテゴリと順序をもっと制御するには、あらかじめ[[CategoricalDtype]]を作り、その列の`dtype`に渡します。

@@10@@

`dtype=CategoricalDtype`を使う場合、`dtype.categories`にない「予期しない」値は、欠損値として扱われます。

@@11@@

これは、[[Categorical.set_categories()]]の動作と一致します。この動作は非推奨です。将来のバージョンでは、指定したカテゴリにない、NAでない値があると、エラーが送出されるようになります。

:::note

`dtype="category"`を指定すると、数値とブール値のカテゴリが推測されます。

@@12@@

値のすべてを数値またはブール値として解析できるわけではない列は、文字列のカテゴリのままになります。これは、[[to_datetime()]]のような明示的な変換関数で変換できます。

デフォルトでない`thousands`や`decimal`のオプションを指定して読み込んだ列も、文字列のカテゴリのままになります。推測の処理が、これらのオプションを認識しないためです。変換する前に、区切り文字を取り除いてください。`thousands="."`の場合、[[to_numeric()]]は`"1.000"`を`1000`ではなく`1.0`と読み取ります。

`dtype`が同じ種類の`categories`（すべて数値、すべて日時など）を持つ`CategoricalDtype`の場合、変換は自動的に行われます。

以前は、カテゴリは常に文字列として解析されていました。バージョン3.1.0で変更されました。

:::

### 列の名前付けと使用 {#naming-and-using-columns}

#### 列名の扱い {#handling-column-names}

ファイルには、ヘッダー行があることも、ないこともあります。pandasは、最初の行を列名として使うものとみなします。

@@13@@

`names`引数を`header`とともに指定すると、使う別の名前と、（あれば）ヘッダー行を捨てるかどうかを指定できます。

@@14@@

ヘッダーが最初の行以外にある場合は、`header`に行番号を渡します。それより前の行は飛ばされます。

@@15@@

:::note

デフォルトの動作では、列名を推測します。名前を渡さない場合、動作は`header=0`と同じで、列名はファイルの最初の空でない行から推測されます。列名を明示的に渡した場合、動作は`header=None`と同じです。

:::

### 重複する名前の解析 {#duplicate-names-parsing}

ファイルやヘッダーに重複する名前がある場合、pandasは、データが上書きされないように、デフォルトでそれらを区別します。

@@16@@

重複する列「X」、…、「X」は「X」、「X.1」、…、「X.N」になるので、重複するデータはなくなります。

#### 列の絞り込み（`usecols`） {#filtering-columns-usecols}

`usecols`引数を使うと、列名、位置の番号、または呼び出し可能オブジェクトを使って、ファイルの列の任意の一部を選択できます。

@@17@@

`usecols`引数を使って、最終的な結果で使わない列を指定することもできます。

@@18@@

この場合、呼び出し可能オブジェクトは、「a」列と「c」列を出力から除くことを指定しています。

### コメントと空行 {#comments-and-empty-lines}

#### 行コメントと空行の無視 {#ignoring-line-comments-and-empty-lines}

`comment`引数を指定すると、行全体がコメントの行は無視されます。デフォルトでは、完全な空行も無視されます。

@@19@@

`skip_blank_lines=False`の場合、`read_csv`は空行を無視しません。

@@20@@

:::warning

無視される行があると、行番号について曖昧さが生じることがあります。`header`引数は行番号（コメント行と空行を無視する）を使い、`skiprows`はファイルの行番号（コメント行と空行を含む）を使います。

@@21@@

`header`と`skiprows`の両方を指定した場合、`header`は`skiprows`の終わりを基準とします。例を示します。

@@22@@

:::

#### コメント {#comments}

ファイルにコメントやメタデータが含まれていることがあります。

@@23@@

デフォルトでは、解析器はコメントを出力に含めます。

@@24@@

`comment`キーワードを使うと、コメントを取り除けます。

@@25@@

### Unicodeデータの扱い {#dealing-with-unicode-data}

エンコードされたUnicodeデータでは、`encoding`引数を使ってください。バイト文字列が、結果ではUnicodeにデコードされます。

@@26@@

UTF-16のように、すべての文字を複数のバイトでエンコードする形式は、エンコーディングを指定しないと、まったく正しく解析できません。[Pythonの標準エンコーディングの完全な一覧](https://docs.python.org/ja/3/library/codecs.html#standard-encodings)。

### インデックスの列と末尾の区切り文字 {#index-columns-and-trailing-delimiters}

ファイルのデータの列が列名の数より1つ多い場合、最初の列が`DataFrame`の行の名前として使われます。

@@27@@

@@28@@

通常は、`index_col`オプションを使ってこの動作にできます。

例外として、各データ行の終わりに区切り文字があるようにファイルが作られていて、解析器が混乱する場合があります。インデックスの列の推測を明示的に無効にし、最後の列を捨てるには、`index_col=False`を渡します。

@@29@@

`usecols`オプションを使ってデータの一部を解析する場合、`index_col`の指定は、元のデータではなく、その一部に基づきます。

@@30@@

### 日付の扱い {#date-handling}

#### 日付の列の指定 {#specifying-date-columns}

日時のデータを扱いやすくするために、[[read_csv()]]では、キーワード引数`parse_dates`と`date_format`を使って、入力のテキストデータを`datetime`オブジェクトに変換するためのさまざまな列と日時の書式を指定できます。

最も単純なのは、`parse_dates=True`を渡すだけの場合です。

@@31@@

`parse_dates`キーワードを使って、日付として解析する列を指定できます。

:::note

列やインデックスに解析できない日付が含まれている場合、列やインデックス全体が、変更されずにobjectのデータ型として返ります。標準的でない日時の解析には、`pd.read_csv`の後に[[to_datetime()]]を使ってください。

:::

:::note

read_csvには、「2000-01-01T00:01:02+00:00」やそれに似た、iso8601形式の日時の文字列を解析するための高速な処理の経路があります。日時をこの形式で保存するようにデータを用意できれば、読み込みの時間がかなり短くなります。約20倍の高速化が観測されています。

:::

#### 日付の解析の関数 {#date-parsing-functions}

最後に、解析器では独自の`date_format`を指定できます。性能の面では、次の順に日付の解析の方法を試してください。

1. 書式がわかっている場合は、`date_format`を使います。例：`date_format="%d/%m/%Y"`や`date_format={column_name: "%d/%m/%Y"}`。
2. 元のCSVで列ごとに書式が異なる場合や、（`utc`などの）追加のオプションを`to_datetime`に渡したい場合は、データを`object` dtypeとして読み込んでから、`to_datetime`を使います。

#### タイムゾーンが混ざったCSVの解析 {#parsing-a-csv-with-mixed-timezones}

pandasは、タイムゾーンが混ざった列やインデックスをそのまま表すことができません。CSVファイルに、タイムゾーンが混ざった列がある場合、`parse_dates`を指定しても、デフォルトの結果は文字列を持つobject dtypeの列になります。タイムゾーンが混ざった値を日時の列として解析するには、`object` dtypeとして読み込んでから、`utc=True`を指定して[[to_datetime()]]を呼び出します。

@@32@@

#### 日時の書式の推測 {#inferring-datetime-format}

推測できる日時の文字列の例を示します（すべて2011年12月30日の00:00:00を表します）。

- 「20111230」
- 「2011/12/30」
- 「20111230 00:00:00」
- 「12/30/2011 00:00:00」
- 「30/Dec/2011 00:00:00」
- 「30/December/2011 00:00:00」

書式の推測は`dayfirst`の影響を受けることに注意してください。`dayfirst=True`の場合、「01/12/2011」は12月1日と推測されます。`dayfirst=False`（デフォルト）の場合、「01/12/2011」は1月12日と推測されます。

日付の文字列の列を解析しようとすると、pandasは、最初のNaNでない要素から書式を推測し、列の残りをその書式で解析します。書式の推測に失敗した場合（たとえば、最初の文字列が`'01 December US/Pacific 2000'`の場合）は、警告が出て、各行が`dateutil.parser.parse`で個別に解析されます。日付を解析する最も安全な方法は、`format=`を明示的に設定することです。

@@33@@

同じ列に異なる日時の書式が混ざっている場合は、`format='mixed'`を渡せます。

@@34@@

日時の書式がすべてISO8601の場合（まったく同じ書式でなくてもかまいません）は、次のようにします。

@@35@@

#### 国際的な日付の形式 {#international-date-formats}

米国の日付の形式はMM/DD/YYYYになることが多いのに対して、国際的な形式の多くはDD/MM/YYYYを使います。便利なように、`dayfirst`キーワードがあります。

@@36@@

#### バイナリのファイルオブジェクトへのCSVの書き込み {#writing-csvs-to-binary-file-objects}

`df.to_csv(..., mode="wb")`を使うと、バイナリモードで開いたファイルオブジェクトにCSVを書き込めます。ほとんどの場合、`mode`を指定する必要はありません。pandasは、ファイルオブジェクトがテキストモードとバイナリモードのどちらで開かれているかを自動的に検出するからです。

@@37@@

### 浮動小数点数の変換方法の指定 {#specifying-method-for-floating-point-conversion}

:::warning[バージョン3.1.0で非推奨]

`float_precision`引数は非推奨です。浮動小数点数の精度のモードは、すべて同じ変換器を使うようになりました。

:::

`float_precision`引数を指定すると、Cエンジンで解析するときに、特定の浮動小数点数の変換器を使えます。選択肢は、通常の変換器、高精度の変換器、往復できる変換器（ファイルに書き込んだ後に値が元に戻ることが保証されます）です。例を示します。

@@38@@

### 桁区切り {#thousand-separators}

桁区切りの文字を使って書かれた大きな数では、`thousands`キーワードを長さ1の文字列に設定すると、整数が正しく解析されます。

デフォルトでは、桁区切りのある数は文字列として解析されます。

@@39@@

`thousands`キーワードを使うと、整数を正しく解析できます。

@@40@@

### NAの値 {#na-values}

どの値を欠損値（`NaN`で表されます）として解析するかを制御するには、`na_values`に文字列を指定します。文字列のリストを指定すると、その中のすべての値が欠損値とみなされます。数値（`5.0`のような`float`や、`5`のような`integer`）を指定すると、対応する等価な値も欠損値とみなされます（この場合は、実質的に`[5.0, 5]`が`NaN`と認識されます）。

欠損と認識されるデフォルトの値を完全に置き換えるには、`keep_default_na=False`を指定します。

デフォルトで`NaN`と認識される値は、`['-1.#IND', '1.#QNAN', '1.#IND', '-1.#QNAN', '#N/A N/A', '#N/A', 'N/A', 'n/a', 'NA', '<NA>', '#NA', 'NULL', 'null', 'NaN', '-NaN', 'nan', '-nan', 'None', '']`です。

いくつかの例を考えてみましょう。

@@41@@

上の例では、デフォルトに加えて、`5`と`5.0`が`NaN`と認識されます。文字列は、まず数値の`5`と解釈され、次に`NaN`と解釈されます。

@@42@@

上の例では、空のフィールドだけが`NaN`と認識されます。

@@43@@

上の例では、文字列の`NA`と`0`の両方が`NaN`になります。

@@44@@

デフォルトの値に加えて、文字列`"Nope"`が`NaN`と認識されます。

### 無限大 {#infinity}

`inf`のような値は`np.inf`（正の無限大）として、`-inf`は`-np.inf`（負の無限大）として解析されます。値の大文字と小文字は区別されません。つまり、`Inf`も`np.inf`として解析されます。

### ブール値 {#boolean-values}

よく使われる値の`True`、`False`、`TRUE`、`FALSE`は、すべてブール値と認識されます。ほかの値をブール値と認識させたいこともあるでしょう。それには、次のように`true_values`オプションと`false_values`オプションを使います。

@@45@@

### 「不正な」行の扱い {#handling-bad-lines}

ファイルによっては、フィールドが少なすぎたり多すぎたりする、形式の崩れた行があります。フィールドが少なすぎる行では、末尾のフィールドがNAの値で埋められます。フィールドが多すぎる行は、デフォルトでエラーになります。

@@46@@

不正な行を飛ばすようにもできます。

@@47@@

または、`engine="python"`の場合は、不正な行を処理する呼び出し可能な関数を渡せます。不正な行は、`sep`で分割された文字列のリストになります。

@@48@@

:::note

呼び出し可能な関数が処理するのは、フィールドが多すぎる行だけです。ほかのエラーによる不正な行は、何も知らされずに飛ばされます。

@@49@@

ここでの「不正な行」はエスケープ文字によるものなので、この場合、行は処理されませんでした。

:::

`usecols`引数を使って、一部の行だけに現れる余分な列のデータを取り除くこともできます。

@@50@@

フィールドが多すぎる行も含めて、すべてのデータを残したい場合は、十分な数の`names`を指定します。これにより、フィールドが足りない行は`NaN`で埋められます。

@@51@@

### 方言（dialect） {#dialect}

`dialect`キーワードを使うと、ファイル形式をより柔軟に指定できます。デフォルトではExcelの方言を使いますが、方言の名前か、[`csv.Dialect`](https://docs.python.org/ja/3/library/csv.html#csv.Dialect)のインスタンスを指定できます。

閉じていない引用符のあるデータがあるとします。

@@52@@

デフォルトでは、`read_csv`はExcelの方言を使い、二重引用符を引用符の文字として扱います。そのため、閉じる二重引用符を見つける前に改行を見つけると、失敗します。

これは、`dialect`を使って回避できます。

@@53@@

方言のオプションは、すべてキーワード引数で別々に指定できます。

@@54@@

よく使われる方言のオプションには、区切り文字の後の空白を飛ばす`skipinitialspace`もあります。

@@55@@

解析器は、「正しいことをする」よう、また簡単に失敗しないように、あらゆる努力をします。型の推測はとても重要です。内容を変えずに列を整数のdtypeに変換できる場合、解析器はそうします。数値でない列は、pandasのほかのオブジェクトと同じように、object dtypeになります。

### 引用符とエスケープ文字 {#quoting-and-escape-characters}

埋め込まれたフィールドの引用符（とほかのエスケープ文字）は、さまざまな方法で扱えます。1つの方法は、バックスラッシュを使うことです。このデータを正しく解析するには、`escapechar`オプションを渡します。

@@56@@

### 固定幅の列を持つファイル {#files-with-fixed-width-columns}

[[read_csv()]]が区切り文字で区切られたデータを読み込むのに対して、[[read_fwf()]]関数は、列の幅がわかっていて固定されているデータファイルを扱います。`read_fwf`の引数は、`read_csv`とほぼ同じですが、追加の引数が2つあり、`delimiter`引数の使い方が異なります。

- `colspecs`：各行の固定幅のフィールドの範囲を、半開区間（つまり\[from, to\[）で表す組（タプル）のリスト。文字列の値「infer」を使うと、解析器は、データの最初の100行から列の指定を検出しようとします。指定しない場合のデフォルトの動作は、推測です。
- `widths`：フィールドの幅のリスト。区間が連続している場合に、「colspecs」の代わりに使えます。
- `delimiter`：固定幅のファイルで、埋め草とみなす文字。フィールドの埋め草の文字が空白でない場合（例：「~」）に、その文字を指定するために使えます。

典型的な固定幅のデータファイルを考えてみましょう。

@@57@@

このファイルを`DataFrame`に解析するには、`read_fwf`関数に、ファイル名とともに列の指定を渡すだけです。

@@58@@

`header=None`引数を指定すると、解析器が自動的に列名`X.<列番号>`を選ぶことに注目してください。または、連続する列では、列の幅だけを指定できます。

@@59@@

解析器は列の周りの余分な空白を処理するので、ファイルの列の間に余分な間隔があっても問題ありません。

デフォルトでは、`read_fwf`は、ファイルの最初の100行を使って、ファイルの`colspecs`を推測しようとします。これができるのは、列がそろっていて、指定した`delimiter`（デフォルトの区切り文字は空白）で正しく区切られている場合だけです。

@@60@@

推測に使う行の数は、`infer_nrows`引数で制御します。列に、最初の`infer_nrows`行に現れるものより幅の広い値が含まれている場合、その値は途中で切られることがあります。ファイル全体から列の指定を推測するには、`infer_nrows=np.inf`を渡します。

@@61@@

`read_fwf`は、解析する列の型を推測された型とは異なるものに指定するための`dtype`引数に対応しています。

@@62@@

### インデックス {#indexes}

#### 「暗黙の」インデックスの列を持つファイル {#files-with-an-implicit-index-column}

ヘッダーの要素の数が、データの列の数より1つ少ないファイルを考えてみましょう。

@@63@@

この特別な場合、`read_csv`は、最初の列を`DataFrame`のインデックスとして使うものとみなします。

@@64@@

日付は自動的に解析されなかったことに注意してください。その場合は、前と同じようにする必要があります。

@@65@@

#### `MultiIndex`を持つインデックスの読み込み {#reading-an-index-with-a-multiindex}

2つの列をインデックスとするデータがあるとします。

@@66@@

`read_csv`の`index_col`引数には、列番号のリストを渡せます。複数の列が、返されるオブジェクトのインデックスの`MultiIndex`になります。

@@67@@

#### `MultiIndex`を持つ列の読み込み {#reading-columns-with-a-multiindex}

`header`引数に行の位置のリストを指定すると、列の`MultiIndex`を読み込めます。連続しない行を指定すると、間の行は飛ばされます。

@@68@@

`read_csv`は、複数の列のインデックスの、もっと一般的な形式も解釈できます。

@@69@@

:::note

`index_col`を指定しない場合（たとえば、インデックスがない場合や、`df.to_csv(..., index=False)`で書き込んだ場合）、列のインデックスの`names`はすべて*失われます*。

:::

### 区切り文字の自動検出 {#automatically-sniffing-the-delimiter}

pandasはcsvモジュールの[`csv.Sniffer`](https://docs.python.org/ja/3/library/csv.html#csv.Sniffer)クラスを使うので、`read_csv`は、（コンマとは限らない）区切り文字で区切られたファイルを推測できます。そのためには、`sep=None`を指定しなければなりません。`engine='python'`も渡すと、代替のエンジンに切り替わるときに出る`ParserWarning`を避けられます。

@@70@@

### 複数のファイルを読み込んで1つのDataFrameを作る {#reading-multiple-files-to-create-a-single-dataframe}

複数のファイルをまとめるには、[[concat()]]を使うのが最善です。例は[クックブック](doc:user_guide/cookbook.html#cookbook-csv-multiple-files)を参照してください。

### ファイルをチャンクごとに反復する {#iterating-through-files-chunk-by-chunk}

次のように、（非常に大きいかもしれない）ファイル全体をメモリに読み込むのではなく、少しずつ反復したいとします。

@@71@@

[[read_csv()]]をコンテキストマネージャーとして使い、`chunksize`を指定すると、戻り値は`TextFileReader`型の反復可能オブジェクトになります。

@@72@@

`iterator=True`を指定しても、`TextFileReader`オブジェクトが返ります。

@@73@@

### 解析エンジンの指定 {#specifying-the-parser-engine}

pandasには3つの解析エンジンがあり、`engine`キーワードで選択します。Cエンジン（`engine='c'`、デフォルト）、pythonエンジン（`engine='python'`）、pyarrowエンジン（`engine='pyarrow'`。`pyarrow`パッケージが必要）です。一般に、pyarrowエンジンは、大きな処理では最も高速で、ほかのほとんどの処理ではCエンジンと同程度の速度です。pythonエンジンは最も低速ですが、正規表現の区切り文字と`skipfooter`に対応する唯一のエンジンです。次の表で、3つのエンジンを比較します。

|  | `'c'` | `'python'` | `'pyarrow'` |
| --- | --- | --- | --- |
| デフォルトのエンジン | はい |  |  |
| 相対的な速度 | 高速 | 最も低速 | 大きな処理で最も高速 |
| マルチスレッド | [大きなファイルの場合](#reading-large-files-in-parallel) | いいえ | はい |
| 正規表現または複数文字の`sep` | いいえ | はい | いいえ |
| `sep=None`（区切り文字の自動検出） | いいえ | はい | いいえ |
| `skipfooter` | いいえ | はい | いいえ |
| `low_memory` | はい | いいえ | いいえ |
| `lineterminator` | はい | いいえ | いいえ |
| `memory_map` | はい | はい | いいえ |
| `iterator` / `chunksize` / `nrows` | はい | はい | いいえ |
| `comment`、`thousands`、`skipinitialspace` | はい | はい | いいえ |
| `dayfirst` | はい | はい | いいえ |
| `converters` | はい | はい | いいえ |
| `quoting`、`dialect` | はい | はい | いいえ |
| `na_filter` | はい | はい | いいえ |

pandasは、可能ならCの解析器（`engine='c'`と指定）を使いますが、Cが対応していないオプションを指定すると、Pythonに切り替わることがあります。pythonエンジンだけが対応するオプションを渡すと、`engine='python'`でpythonエンジンを明示的に選択しない限り、`ParserWarning`が出ます。Cエンジンを明示的に選択した場合は、代わりに`ValueError`が送出されます。pyarrowエンジンが対応していないオプションを`engine='pyarrow'`とともに渡した場合も同じです。

### 大きなファイルの並列での読み込み {#reading-large-files-in-parallel}

:::note[バージョン3.1.0で追加]

この機能は、バージョン3.1.0で追加されました。

:::

Cエンジンで大きなファイルを読み込むとき、[[read_csv()]]はファイルをチャンクに分割し、複数のスレッドで解析します。これにより、読み込みがかなり速くなることがあります。これは、次のすべてが成り立つときに自動的に行われます。

- `filepath_or_buffer`が、ローカルの、圧縮されていないファイルのパスである
- Cエンジンを使う（デフォルト）
- ファイルのデータ行が、ヘッダーの前置きを除いて、合計5 MB以上ある
- 2つ以上のスレッドを使う（下の`mode.max_threads`を参照。プロセスが1つのCPUに制限されている場合のデフォルトは`1`）
- `iterator`、`chunksize`、`nrows`、`usecols`、`index_col`、`parse_dates`、リストまたは呼び出し可能オブジェクトの`skiprows`、複数行のヘッダー、UTF-8以外のエンコーディングのように、ファイル全体を解析する必要のあるオプションを渡していない

条件を満たさない呼び出しは、逐次の処理に切り替わります。結果は、常に逐次の読み込みと同じです。

スレッドの数は、`mode.max_threads`オプションで制御します。デフォルトはCPUのコア数ですが、上限は`6`で、プロセスが使えるCPUに制限されます。この制限には、CPUアフィニティと、DockerやKubernetesの下のように、プロセスが独自のcgroup名前空間で動作する場合のcgroupのCPU割り当てが使われます。たとえば、すでに処理を並列化しているアプリケーションの中でpandasを実行する場合などに、並列の読み込みを無効にするには、オプションを`1`に設定します。

@@74@@

### リモートファイルの読み書き {#reading-writing-remote-files}

pandasの多くのIO関数では、URLを渡して、リモートファイルを読み書きできます。次の例は、CSVファイルの読み込みです。

@@75@@

次のように、ヘッダーのキーと値の対応の辞書をキーワード引数`storage_options`に渡すと、HTTP(s)のリクエストとともに独自のヘッダーを送れます。

@@76@@

ローカルファイルでもHTTP(s)でもないURLは、[fsspec](https://filesystem-spec.readthedocs.io/en/latest/)がインストールされていれば、fsspecとそのさまざまなファイルシステムの実装（Amazon S3、Google Cloud、SSH、FTP、webHDFSなど）が処理します。これらの実装の中には、追加のパッケージのインストールが必要なものもあります。たとえば、S3のURLには[s3fs](https://pypi.org/project/s3fs/)ライブラリが必要です。

@@77@@

リモートのストレージシステムを扱う場合は、環境変数や特別な場所の設定ファイルによる、追加の設定が必要なことがあります。たとえば、S3バケットのデータにアクセスするには、[S3Fsのドキュメント](https://s3fs.readthedocs.io/en/latest/#credentials)に載っているいくつかの方法のどれかで、認証情報を定義する必要があります。ほかのいくつかのストレージバックエンドでも同じです。`fsspec`に組み込まれた実装については[こちらのリンク](https://filesystem-spec.readthedocs.io/en/latest/api.html#built-in-implementations)を、`fsspec`の主要な配布物に含まれない実装については[こちらのリンク](https://filesystem-spec.readthedocs.io/en/latest/api.html#other-known-implementations)を参照してください。

バックエンドのドライバーに直接引数を渡すこともできます。`fsspec`は環境変数`AWS_S3_HOST`を利用しないので、endpoint_urlを含む辞書を直接定義し、そのオブジェクトをストレージのオプションの引数に渡せます。

@@78@@

ほかの設定の例とドキュメントは、[S3Fsのドキュメント](https://s3fs.readthedocs.io/en/latest/index.html?highlight=host#s3-compatible-storage)にあります。

S3の認証情報が*ない*場合でも、次のように匿名の接続を指定すれば、公開データにアクセスできます。

@@79@@

`fsspec`では、圧縮アーカイブの中のデータへのアクセスや、ファイルのローカルキャッシュなどのための、複雑なURLも使えます。上の例をローカルにキャッシュするには、呼び出しを次のように変えます。

@@80@@

ここでは、「anon」引数がキャッシュの実装ではなく、「s3」の部分の実装に対するものであることを指定しています。これはセッションの間だけ一時ディレクトリにキャッシュしますが、永続的な保存先も指定できることに注意してください。

### データの書き出し {#writing-out-data}

#### CSV形式への書き込み {#writing-to-csv-format}

`Series`と`DataFrame`オブジェクトには、オブジェクトの内容をコンマ区切りのファイルとして保存する、`to_csv`インスタンスメソッドがあります。この関数は多くの引数を取ります。必須なのは最初の引数だけです。

- `path_or_buf`：書き込むファイルの文字列のパス、またはファイルオブジェクト。ファイルオブジェクトの場合は、`newline=''`を指定して開かなければなりません
- `sep`：出力ファイルのフィールドの区切り文字（デフォルトは「,」）
- `na_rep`：欠損値の文字列表現（デフォルトは''）
- `float_format`：浮動小数点数の書式文字列
- `columns`：書き込む列（デフォルトはNone）
- `header`：列名を書き出すかどうか（デフォルトはTrue）
- `index`：行（インデックス）の名前を書き込むかどうか（デフォルトはTrue）
- `index_label`：必要なら、インデックスの列のラベル。None（デフォルト）で、`header`と`index`がTrueの場合は、インデックスの名前が使われます。（`DataFrame`がMultiIndexを使う場合は、シーケンスを指定してください）
- `mode`：Pythonの書き込みモード。デフォルトは「w」
- `encoding`：Python 3より前のバージョンで、内容がASCIIでない場合に使うエンコーディングを表す文字列
- `lineterminator`：行の終わりを表す文字の並び（デフォルトは`os.linesep`）
- `quoting`：csvモジュールと同じように、引用符の規則を設定する（デフォルトはcsv.QUOTE_MINIMAL）。`float_format`を設定した場合、浮動小数点数は文字列に変換され、csv.QUOTE_NONNUMERICでは数値でないものとして扱われることに注意してください
- `quotechar`：フィールドを囲むために使う引用符の文字（デフォルトは「"」）
- `doublequote`：フィールドの中の`quotechar`の引用の方法を制御する（デフォルトはTrue）
- `escapechar`：必要なときに`sep`と`quotechar`をエスケープするために使う文字（デフォルトはNone）
- `chunksize`：一度に書き込む行の数
- `date_format`：日時オブジェクトの書式文字列

#### 書式付きの文字列の書き込み {#writing-a-formatted-string}

`DataFrame`オブジェクトには、オブジェクトの文字列表現を制御できる、`to_string`インスタンスメソッドがあります。すべての引数は省略可能です。

- `buf`：デフォルトはNone。たとえばStringIOオブジェクト
- `columns`：デフォルトはNone。書き込む列
- `col_space`：デフォルトはNone。各列の最小の幅
- `na_rep`：デフォルトは`NaN`。NAの値の表現
- `formatters`：デフォルトはNone。（列ごとの）関数の辞書。各関数は1つの引数を取り、書式付きの文字列を返す
- `float_format`：デフォルトはNone。1つの（浮動小数点数の）引数を取り、書式付きの文字列を返す関数。`DataFrame`の浮動小数点数に適用される
- `sparsify`：デフォルトはTrue。階層的インデックスを持つ`DataFrame`でFalseに設定すると、各行にMultiIndexのすべてのキーを表示する
- `index_names`：デフォルトはTrue。インデックスの名前を表示する
- `index`：デフォルトはTrue。インデックス（つまり行のラベル）を表示する
- `header`：デフォルトはTrue。列のラベルを表示する
- `justify`：デフォルトは`left`。列のヘッダーを左揃えまたは右揃えで表示する

`Series`オブジェクトにも`to_string`メソッドがありますが、引数は`buf`、`na_rep`、`float_format`だけです。`length`引数もあり、`True`に設定すると、Seriesの長さも出力されます。

## JSON {#json}

`JSON`形式のファイルと文字列を読み書きします。

### JSONの書き込み {#writing-json}

`Series`や`DataFrame`は、有効なJSON文字列に変換できます。`to_json`を、省略可能な次の引数とともに使います。

- `path_or_buf`：出力を書き込むパス名またはバッファー。`None`の場合は、JSON文字列が返ります。
- `orient`：
  - `Series`：デフォルトは`index`。使える値は\{`split`, `records`, `index`\}
  - `DataFrame`：デフォルトは`columns`。使える値は\{`split`, `records`, `index`, `columns`, `values`, `table`\}

  JSON文字列の形式は次のとおりです。

  | 値 | 形式 |
  | --- | --- |
  | `split` | `{index -> [index]; columns -> [columns]; data -> [values]}`のような辞書 |
  | `records` | `[{column -> value}; ... ]`のようなリスト |
  | `index` | `{index -> {column -> value}}`のような辞書 |
  | `columns` | `{column -> {index -> value}}`のような辞書 |
  | `values` | 値の配列だけ |
  | `table` | JSONの[Table Schema](https://specs.frictionlessdata.io/table-schema/)に従う |
- `date_format`：文字列。日付の変換の種類。タイムスタンプは「epoch」、ISO8601は「iso」。
- `double_precision`：浮動小数点数の値をエンコードするときに使う小数点以下の桁数。デフォルトは10。
- `force_ascii`：エンコードした文字列を必ずASCIIにする。デフォルトはTrue。
- `date_unit`：エンコードする時間の単位。タイムスタンプとISO8601の精度を決めます。「s」、「ms」、「us」、「ns」のどれかで、それぞれ秒、ミリ秒、マイクロ秒、ナノ秒を表します。デフォルトは「ms」。
- `default_handler`：オブジェクトをJSONに適した形式に変換できない場合に呼び出すハンドラー。変換するオブジェクトを1つの引数として取り、シリアル化できるオブジェクトを返します。
- `lines`：`records`のorientの場合、1行に1つのレコードをjsonとして書き込みます。
- `mode`：文字列。パスに書き込むときのモード。「w」は書き込み、「a」は追記。デフォルトは「w」。

`NaN`、`NaT`、`None`は`null`に変換され、`datetime`オブジェクトは`date_format`引数と`date_unit`引数に基づいて変換されることに注意してください。

@@81@@

#### orientのオプション {#orient-options}

結果のJSONファイルや文字列の形式には、いくつかのオプションがあります。次の`DataFrame`と`Series`を考えてみましょう。

@@82@@

**列方向**（`DataFrame`のデフォルト）は、列のラベルを第1のインデックスとする、入れ子のJSONオブジェクトとしてデータをシリアル化します。

@@83@@

**インデックス方向**（`Series`のデフォルト）は列方向に似ていますが、インデックスのラベルが第1になります。

@@84@@

**レコード方向**は、データを「列 → 値」のレコードのJSON配列にシリアル化します。インデックスのラベルは含まれません。これは、JavaScriptのライブラリ`d3.js`のような描画ライブラリに`DataFrame`のデータを渡すのに便利です。

@@85@@

**値方向**は最小限のオプションで、値だけの入れ子のJSON配列にシリアル化します。列とインデックスのラベルは含まれません。

@@86@@

**分割方向**は、値、インデックス、列を別々の要素として含むJSONオブジェクトにシリアル化します。`Series`では名前も含まれます。

@@87@@

**テーブル方向**は、JSONの[Table Schema](https://specs.frictionlessdata.io/table-schema/)にシリアル化します。dtypeやインデックスの名前などのメタデータを保てます。

:::note

JSONオブジェクトにエンコードするorientのオプションでは、シリアル化して元に戻すと、インデックスと列のラベルの順序が保たれません。ラベルの順序を保ちたい場合は、順序付きの入れ物を使う`split`オプションを使ってください。

:::

#### 日付の扱い {#date-handling-1}

ISOの日付形式での書き込み：

@@88@@

マイクロ秒を含む、ISOの日付形式での書き込み：

@@89@@

日付のインデックスと日付の列を持つデータの、ファイルへの書き込み：

@@90@@

#### 代替の動作 {#fallback-behavior}

JSONのシリアライザーが入れ物の内容を直接処理できない場合は、次のように代替の動作をします。

- dtypeに対応していない場合（例：`np.complex_`）は、`default_handler`が指定されていれば各値に対して呼び出し、指定されていなければ例外を送出します。
- オブジェクトに対応していない場合は、次を試みます。
  - オブジェクトに`toDict`メソッドが定義されているかどうかを調べ、呼び出します。`toDict`メソッドは`dict`を返す必要があり、それがJSONにシリアル化されます。
  - `default_handler`が指定されていれば、それを呼び出します。
  - 内容をたどって、オブジェクトを`dict`に変換します。ただし、これは多くの場合、`OverflowError`で失敗するか、予期しない結果になります。

一般に、対応していないオブジェクトやdtypeに対する最善の方法は、`default_handler`を指定することです。たとえば、

@@91@@

これは、簡単な`default_handler`を指定すると対処できます。

@@92@@

### JSONの読み込み {#reading-json}

JSON文字列をpandasのオブジェクトに読み込むときは、多くの引数を取れます。`typ`を指定しないか`None`の場合、解析器は`DataFrame`として解析しようとします。`Series`としての解析を明示的に強制するには、`typ=series`を渡します。

- `filepath_or_buffer`：**有効な**JSON文字列、またはファイルハンドル/StringIO。文字列はURLでもかまいません。有効なURLスキームには、http、ftp、S3、fileがあります。fileのURLでは、ホストが必要です。たとえば、ローカルファイルは`file://localhost/path/to/table.json`のようになります。
- `typ`：復元するオブジェクトの型（seriesまたはframe）。デフォルトは「frame」。
- `orient`：
  - Series：デフォルトは`index`。使える値は\{`split`, `records`, `index`\}
  - DataFrame：デフォルトは`columns`。使える値は\{`split`, `records`, `index`, `columns`, `values`, `table`\}

  JSON文字列の形式は次のとおりです。

  | 値 | 形式 |
  | --- | --- |
  | `split` | `{index -> [index]; columns -> [columns]; data -> [values]}`のような辞書 |
  | `records` | `[{column -> value} ...]`のようなリスト |
  | `index` | `{index -> {column -> value}}`のような辞書 |
  | `columns` | `{column -> {index -> value}}`のような辞書 |
  | `values` | 値の配列だけ |
  | `table` | JSONの[Table Schema](https://specs.frictionlessdata.io/table-schema/)に従う |
- `dtype`：Trueの場合はdtypeを推測し、列からdtypeへの辞書の場合はそれを使い、`False`の場合はdtypeをまったく推測しません。デフォルトはTrue。データだけに適用されます。
- `convert_axes`：ブール値。軸を適切なdtypeに変換しようとします。デフォルトは`True`。
- `convert_dates`：日付として解析する列のリスト。`True`の場合、日付のような列を解析しようとします。デフォルトは`True`。バージョン3.1.0で非推奨になりました。型の変換を無効にするには`dtype=False`を渡すか、読み込んだ後に[[to_datetime()]]で日付の列を解析してください。
- `keep_default_dates`：ブール値。デフォルトは`True`。日付を解析する場合、デフォルトの日付のような列を解析します。バージョン3.1.0で非推奨になりました。型の変換を無効にするには`dtype=False`を渡すか、読み込んだ後に[[to_datetime()]]で日付の列を解析してください。
- `precise_float`：ブール値。デフォルトは`False`。設定すると、文字列をdoubleの値にデコードするときに、より精度の高い関数（strtod）を使います。デフォルト（`False`）では、高速ですが精度の低い組み込みの機能を使います。
- `date_unit`：文字列。日付を変換する場合に検出するタイムスタンプの単位。デフォルトはNone。デフォルトではタイムスタンプの精度が検出されます。これが望ましくない場合は、「s」、「ms」、「us」、「ns」のどれかを渡すと、タイムスタンプの精度をそれぞれ秒、ミリ秒、マイクロ秒、ナノ秒に固定できます。
- `lines`：1行に1つのjsonオブジェクトとしてファイルを読み込みます。
- `encoding`：py3のバイトをデコードするために使うエンコーディング。
- `chunksize`：`lines=True`と組み合わせて使うと、反復ごとに`chunksize`行を読み込む`pandas.api.typing.JsonReader`を返します。
- `engine`：組み込みのJSON解析器の`"ujson"`か、pyarrowの`pyarrow.json.read_json`に処理を任せる`"pyarrow"`。`"pyarrow"`は、`lines=True`の場合にだけ使えます。

JSONを解析できない場合、解析器は`ValueError/TypeError/AssertionError`のどれかを送出します。

JSONにエンコードするときにデフォルトでない`orient`を使った場合は、デコードで意味のある結果が得られるように、ここでも必ず同じオプションを渡してください。概要は[orientのオプション](#orient-options)を参照してください。

#### データの変換 {#data-conversion}

デフォルトの`convert_axes=True`、`dtype=True`、`convert_dates=True`では、軸とすべてのデータを、日付を含む適切な型に解析しようとします。特定のdtypeに変える必要がある場合は、`dtype`に辞書を渡します。`convert_axes`を`False`に設定するのは、軸にある文字列のような数（例：「1」、「2」）を保つ必要がある場合だけにしてください。

:::note

`convert_dates=True`で、データや列のラベルが「日付のよう」に見える場合、大きな整数の値が日付に変換されることがあります。正確なしきい値は、指定した`date_unit`によって決まります。「日付のよう」とは、列のラベルが次の条件のどれかを満たすことです。

- `'_at'`で終わる
- `'_time'`で終わる
- `'timestamp'`で始まる
- `'modified'`である
- `'date'`である

:::

:::warning

JSONデータを読み込むとき、dtypeへの自動変換には、いくつかの癖があります。

- インデックスは、シリアル化とは異なる順序で再構築されることがあります。つまり、返される順序がシリアル化の前と同じであることは保証されません
- `float`のデータだった列は、安全にできる場合、`integer`に変換されます。例：`1.`の列
- ブール値の列は、再構築のときに`integer`に変換されます

そのため、`dtype`キーワード引数で特定のdtypeを指定したほうがよいことがあります。

:::

JSON文字列からの読み込み：

@@93@@

ファイルからの読み込み：

@@94@@

データを変換しない（ただし、軸と日付は変換する）：

@@95@@

変換するdtypeの指定：

@@96@@

文字列のインデックスを保つ：

@@97@@

ナノ秒で書き込んだ日付は、ナノ秒で読み込む必要があります。

@@98@@

`dtype_backend`引数を設定すると、結果のDataFrameに使われるデフォルトのdtypeを制御できます。

@@99@@

### 正規化 {#normalization}

pandasには、辞書や辞書のリストを受け取り、この半構造化データを平らな表に*正規化*するユーティリティ関数があります。

@@100@@

@@101@@

max_level引数を使うと、どのレベルで正規化を終えるかをより細かく制御できます。max_level=1を指定した次のコードは、指定した辞書の1番目の入れ子のレベルまで正規化します。

@@102@@

### 行区切りのjson {#line-delimited-json}

pandasは、HadoopやSparkを使うデータ処理のパイプラインでよく使われる、行区切りのjsonファイルを読み書きできます。

行区切りのjsonファイルでは、一度に`chunksize`行を読み込むイテレーターも返せます。これは、大きなファイルや、ストリームからの読み込みに便利です。

@@103@@

`engine="pyarrow"`を指定すると、行区切りのjsonを、pyarrowの読み込み機能を使って読み込むこともできます。

@@104@@

これはバージョン2.0.0で追加されました。

### テーブルスキーマ {#table-schema}

[Table Schema](https://specs.frictionlessdata.io/table-schema/)は、表形式のデータセットをJSONオブジェクトとして記述するための仕様です。JSONには、フィールドの名前、型、そのほかの属性の情報が含まれます。orientに`table`を使うと、`schema`と`data`の2つのフィールドを持つJSON文字列を作れます。

@@105@@

`schema`フィールドには`fields`キーがあり、それ自体に、`Index`や`MultiIndex`を含む、列名と型の組のリストがあります（型の一覧は下を参照してください）。（Multi）Indexに重複がない場合、`schema`フィールドには`primaryKey`フィールドも含まれます。

2つ目のフィールド`data`には、`records`のorientでシリアル化したデータが含まれます。インデックスも含まれ、Table Schemaの仕様で求められるとおり、日時はすべてISO 8601形式になります。

対応する型の完全な一覧は、Table Schemaの仕様に記載されています。次の表は、pandasの型との対応を示します。

| pandasの型 | Table Schemaの型 |
| --- | --- |
| int64 | integer |
| float64 | number |
| bool | boolean |
| datetime64[ns] | datetime |
| timedelta64[ns] | duration |
| categorical | any |
| object | str |

生成されるテーブルスキーマについての注意点をいくつか挙げます。

- `schema`オブジェクトには`pandas_version`フィールドがあります。これは、pandasの方言のスキーマのバージョンで、改訂のたびに増えます。
- シリアル化するとき、すべての日付はUTCに変換されます。タイムゾーンなしの値も、オフセット0のUTCとして扱われます。

  @@106@@
- （シリアル化の前に）タイムゾーンのある日時には、タイムゾーンの名前（例：`'US/Central'`）を持つ、追加のフィールド`tz`が含まれます。

  @@107@@
- 期間は、シリアル化の前にタイムスタンプに変換されるので、同じようにUTCに変換されます。さらに、期間には、期間の頻度（例：`'A-DEC'`）を持つ追加のフィールド`freq`が含まれます。

  @@108@@
- カテゴリカルでは、`any`型と、ありうる値の集合を示す`enum`制約を使います。さらに、`ordered`フィールドが含まれます。

  @@109@@
- *インデックスに重複がない場合*、ラベルの配列を含む`primaryKey`フィールドが含まれます。

  @@110@@
- `primaryKey`の動作はMultiIndexでも同じですが、この場合、`primaryKey`は配列になります。

  @@111@@
- デフォルトの名前付けは、おおよそ次の規則に従います。
  - Seriesでは、`object.name`が使われます。それがNoneなら、名前は`values`になります
  - `DataFrame`では、列名を文字列にしたものが使われます
  - （`MultiIndex`でない）`Index`では、`index.name`が使われ、それがNoneなら`index`になります
  - `MultiIndex`では、`mi.names`が使われます。名前のないレベルがある場合は、`level_<i>`が使われます

`read_json`も、引数に`orient='table'`を受け付けます。これにより、dtypeやインデックスの名前などのメタデータを、往復できる形で保てます。

@@112@@

[[Index]]の名前としての文字列「index」と、[[MultiIndex]]の中の`'level_'`で始まる名前は、往復できないことに注意してください。これらは、[[DataFrame.to_json()]]が欠損値を示すためにデフォルトで使うもので、後で読み込むときに意図を区別できません。

@@113@@

利用者が定義した`ExtensionArray`とともに`orient='table'`を使うと、生成されるスキーマでは、それぞれの`fields`の要素に、追加の`extDtype`キーが含まれます。この追加のキーは標準のものではありませんが、拡張型でのJSONの往復（例：`read_json(df.to_json(orient="table"), orient="table")`）を可能にします。

`extDtype`キーは拡張の名前を保持します。`ExtensionDtype`を正しく登録していれば、pandasはその名前を使って登録内容を検索し、シリアル化されたデータを独自のdtypeに変換し直します。

## HTML {#html}

### HTMLの内容の読み込み {#reading-html-content}

:::warning

BeautifulSoup4/html5lib/lxmlの解析器に関する問題について、下の[HTMLの表の解析の落とし穴](#html-table-parsing-gotchas)を読むことを**強く勧めます**。

:::

トップレベルの[[read_html()]]関数は、HTMLの文字列/ファイル/URLを受け付け、HTMLの表を解析して、pandasの`DataFrame`のリストにします。いくつかの例を見てみましょう。

:::note

`read_html`は、HTMLの内容に含まれる表が1つだけでも、`DataFrame`オブジェクトの`list`を返します。

:::

オプションなしのURLの読み込み：

@@114@@

:::note

上のURLのデータは毎週月曜日に変わるので、上の結果のデータは少し異なることがあります。

:::

`read_html`を使った、ファイルからのHTMLの内容の読み込み：

@@115@@

必要なら、`StringIO`のインスタンスも渡せます。

@@116@@

:::note

次の例は、ネットワークにアクセスする関数が多いとドキュメントのビルドが遅くなるため、IPythonの評価器では実行していません。誤りや動作しない例を見つけたら、遠慮なく[pandasのGitHubのissuesページ](https://github.com/pandas-dev/pandas/issues)で報告してください。

:::

URLを読み込み、特定のテキストを含む表を探す：

@@117@@

ヘッダー行を指定する（デフォルトでは、`<thead>`の中にある`<th>`要素または`<td>`要素を使って列のインデックスを作ります。`<thead>`に複数の行が含まれる場合は、MultiIndexを作ります）。指定した場合、ヘッダー行は、解析したヘッダーの要素（`<th>`要素）を除いたデータから取られます。

@@118@@

インデックスの列を指定する：

@@119@@

飛ばす行の数を指定する：

@@120@@

リストを使って飛ばす行を指定する（`range`も使えます）：

@@121@@

HTMLの属性を指定する：

@@122@@

NaNに変換する値を指定する：

@@123@@

デフォルトのNaNの値の集合を使うかどうかを指定する：

@@124@@

列の変換器を指定する。これは、先頭にゼロのある数値のテキストデータに便利です。デフォルトでは、数値の列は数値型に変換され、先頭のゼロは失われます。これを避けるために、これらの列を文字列に変換できます。

@@125@@

上のいくつかを組み合わせて使う：

@@126@@

pandasの`to_html`の出力を読み込む（浮動小数点数の精度は一部失われます）：

@@127@@

指定した解析器が`lxml`だけの場合、解析に失敗すると、`lxml`バックエンドはエラーを送出します。解析器が1つだけなら、文字列だけを渡せますが、たとえば関数が文字列のシーケンスを想定している場合は、文字列を1つ含むリストを渡すのがよい習慣とされています。次のように使えます。

@@128@@

または、リストにせずに`flavor='lxml'`を渡せます。

@@129@@

ただし、bs4とhtml5libがインストールされていて、`None`か`['lxml', 'bs4']`を渡した場合、解析はほとんどの場合に成功します。*解析に成功するとすぐに関数が戻る*ことに注意してください。

@@130@@

`extract_links="all"`を使うと、セルからテキストとともにリンクを取り出せます。

@@131@@

### HTMLファイルへの書き込み {#writing-to-html-files}

`DataFrame`オブジェクトには、`DataFrame`の内容をHTMLの表として描画する、`to_html`インスタンスメソッドがあります。関数の引数は、上で説明した`to_string`メソッドと同じです。

:::note

簡潔にするため、`DataFrame.to_html`で使えるオプションのすべてを示しているわけではありません。オプションの全体は[[DataFrame.to_html()]]を参照してください。

:::

:::note

Jupyter NotebookのようなHTMLの描画に対応した環境では、`display(HTML(...))`が生のHTMLを環境に描画します。

:::

@@132@@

`columns`引数を使うと、表示する列を限定できます。

@@133@@

`float_format`は、浮動小数点数の値の精度を制御するためのPythonの呼び出し可能オブジェクトを取ります。

@@134@@

`bold_rows`は、デフォルトで行のラベルを太字にしますが、無効にできます。

@@135@@

`classes`引数を使うと、結果のHTMLの表にCSSのクラスを付けられます。これらのクラスは、既存の`'dataframe'`クラスに*追加*されることに注意してください。

@@136@@

`render_links`引数を使うと、URLを含むセルにハイパーリンクを付けられます。

@@137@@

最後に、`escape`引数を使うと、結果のHTMLで「\<」、「\>」、「&」の文字をエスケープするかどうかを制御できます（デフォルトは`True`）。エスケープした文字のないHTMLを得るには、`escape=False`を渡します。

@@138@@

エスケープあり：

@@139@@

エスケープなし：

@@140@@

:::note

ブラウザーによっては、上の2つのHTMLの表の描画に違いが見られないことがあります。

:::

### HTMLの表の解析の落とし穴 {#html-table-parsing-gotchas}

トップレベルのpandasのio関数`read_html`でHTMLの表を解析するために使うライブラリには、バージョンに関する問題がいくつかあります。

**[lxml](https://lxml.de)の問題**

- 利点
  - [lxml](https://lxml.de)は、とても高速です。
  - [lxml](https://lxml.de)を正しくインストールするには、Cythonが必要です。
- 欠点
  - [lxml](https://lxml.de)は、[厳密に有効なマークアップ](https://validator.w3.org/docs/help.html#validation_basics)を与え*ない限り*、解析の結果について何も保証し*ません*。
  - 上のことを踏まえて、利用者が[lxml](https://lxml.de)バックエンドを使えるようにしていますが、[lxml](https://lxml.de)が解析に失敗した場合、**このバックエンドは[html5lib](https://github.com/html5lib/html5lib-python)を使います**。
  - そのため、[lxml](https://lxml.de)が失敗しても（ほかのすべてが有効なら）有効な結果が得られるように、[BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup)と[html5lib](https://github.com/html5lib/html5lib-python)の両方をインストールすることを*強く勧めます*。

**[lxml](https://lxml.de)をバックエンドとして使う[BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup)の問題**

- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup)は、本質的に解析器のバックエンドのラッパーにすぎないので、上の問題はここにも当てはまります。

**[html5lib](https://github.com/html5lib/html5lib-python)をバックエンドとして使う[BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup)の問題**

- 利点
  - [html5lib](https://github.com/html5lib/html5lib-python)は、[lxml](https://lxml.de)よりずっと寛容です。そのため、*現実のマークアップ*を、たとえば知らせずに要素を取り除いたりするのではなく、ずっとまともな方法で扱います。
  - [html5lib](https://github.com/html5lib/html5lib-python)は、*無効なマークアップから有効なHTML5のマークアップを自動的に生成します*。有効な文書が保証されるので、これはHTMLの表を解析するうえで非常に重要です。しかし、マークアップを修正する処理には唯一の定義がないので、それが「正しい」という意味ではありません。
  - [html5lib](https://github.com/html5lib/html5lib-python)は純粋なPythonで書かれていて、それ自体のインストールのほかに、追加のビルドの手順は必要ありません。
- 欠点
  - [html5lib](https://github.com/html5lib/html5lib-python)を使う最大の欠点は、非常に遅いことです。しかし、ウェブ上の多くの表は、解析のアルゴリズムの実行時間が問題になるほど大きくありません。ボトルネックになる可能性が高いのは、ウェブ経由でURLから生のテキストを読み込む処理、つまりIO（入出力）のほうです。非常に大きな表では、そうとは限りません。

## LaTeX {#latex}

現在、LaTeXから読み込むメソッドはなく、出力のメソッドだけがあります。

### LaTeXファイルへの書き込み {#writing-to-latex-files}

:::note

DataFrame*と*Stylerの両方のオブジェクトに、現在`to_latex`メソッドがあります。[[DataFrame.to_latex()]]よりも[[io.formats.style.Styler.to_latex|Styler.to_latex()]]メソッドを使うことを勧めます。後者のほうが条件付きのスタイル設定の柔軟性が高く、前者は将来非推奨になる可能性があるためです。

:::

条件付きのスタイル設定の例と、キーワード引数の動作の説明については、[[io.formats.style.Styler.to_latex|Styler.to_latex]]のドキュメントを参照してください。

単純な用途では、次の書き方で十分です。

@@141@@

出力の前に値を書式設定するには、[[io.formats.style.Styler.format|Styler.format]]メソッドを連鎖させます。

@@142@@

## XML {#xml}

### XMLの読み込み {#reading-xml}

トップレベルの[[read_xml()]]関数は、XMLの文字列/ファイル/URLを受け付け、ノードと属性を解析して、pandasの`DataFrame`にします。

:::note

XMLには標準の構造がなく、設計の種類がさまざまに変わりうるので、`read_xml`は、平らで浅いものに最も適しています。XML文書が深く入れ子になっている場合は、`stylesheet`機能を使って、XMLをより平らなものに変換してください。

:::

いくつかの例を見てみましょう。

XML文字列の読み込み：

@@143@@

オプションなしのURLの読み込み：

@@144@@

「books.xml」ファイルの内容を読み込み、文字列として`read_xml`に渡す：

@@145@@

「books.xml」の内容を`StringIO`または`BytesIO`のインスタンスとして読み込み、`read_xml`に渡す：

@@146@@

@@147@@

生物医学と生命科学の学術誌を提供するNIH NCBI PMC Article Datasetsのような、AWS S3バケットからXMLを読み込むこともできます。

@@148@@

デフォルトの`parser`である[lxml](https://lxml.de)では、PythonのElementTree APIを拡張した、機能の豊富なXMLライブラリを利用できます。強力な道具の1つは、より表現力の高いXPathを使って、選択的に、または条件付きでノードを検索できることです。

@@149@@

要素だけ、または属性だけを解析するように指定する：

@@150@@

@@151@@

XML文書には、接頭辞のある名前空間と、接頭辞のないデフォルトの名前空間があり、どちらも特別な属性`xmlns`で表されます。名前空間の下でノードによって解析するには、`xpath`で接頭辞を参照しなければなりません。

たとえば、下のXMLには、接頭辞が`doc`で、URIが`https://example.com`の名前空間が含まれます。`doc:row`ノードを解析するには、`namespaces`を使わなければなりません。

@@152@@

同じように、XML文書には、接頭辞のないデフォルトの名前空間がある場合があります。一時的な接頭辞を割り当てないと、ノードが返らず、`ValueError`が送出されます。しかし、正しいURIに*任意の*一時的な名前を割り当てると、ノードによって解析できます。

@@153@@

ただし、デフォルトの`/*`のように、XPathがノードの名前を参照しない場合、`namespaces`は必要ありません。

:::note

`xpath`は解析する内容の親を特定するので、子ノードや現在の属性を含む、直接の子孫だけが解析されます。そのため、`read_xml`は、孫やそのほかの子孫のテキストを解析せず、どの子孫の属性も解析しません。より下のレベルの内容を取得するには、xpathをより下のレベルに調整してください。たとえば、

@@154@@

では、`shape`要素の`sides`属性が、期待どおりには解析されていません。この属性が、`row`要素自体ではなく、`row`要素の子にあるためです。言い換えると、`sides`属性は、`row`要素の孫のレベルの子孫です。一方、`xpath`は`row`要素を対象とし、その子と属性だけを扱います。

:::

解析器に[lxml](https://lxml.de)を使うと、入れ子のXML文書をXSLTスクリプトで平らにできます。このスクリプトも、文字列/ファイル/URLの型にできます。背景として、[XSLT](https://www.w3.org/TR/xslt/)は、特別なXMLファイルに書かれた専用の言語で、XSLTプロセッサーを使って、元のXML文書をほかのXML、HTML、さらにはテキスト（CSV、JSONなど）に変換できます。

たとえば、シカゴの「L」の乗客数の、少し入れ子になった次の構造を考えてみましょう。ここでは、stationとridesの要素が、それぞれのセクションにデータを収めています。下のXSLTを使うと、`lxml`は、元の入れ子の文書を（説明のために下に示すような）より平らな出力に変換でき、`DataFrame`に解析しやすくなります。

@@155@@

数百メガバイトから数ギガバイトに及ぶ非常に大きなXMLファイルに対して、[[read_xml()|pandas.read_xml()]]は、[lxmlのiterparse](https://lxml.de/3.2/parsing.html#iterparse-and-iterwalk)と[etreeのiterparse](https://docs.python.org/ja/3/library/xml.etree.elementtree.html#xml.etree.ElementTree.iterparse)を使った解析に対応しています。これらは、木全体をメモリに保持せずに、XMLの木を反復し、特定の要素と属性を取り出す、メモリ効率のよい方法です。

この機能を使うには、物理的なXMLファイルのパスを`read_xml`に渡し、`iterparse`引数を使わなければなりません。ファイルは、圧縮されていたり、オンラインの場所を指していたりしてはならず、ローカルディスクに保存されている必要があります。また、`iterparse`は辞書で、キーは文書の中で繰り返されるノード（これが行になります）、値は、繰り返されるノードの子孫（つまり、子や孫）である任意の要素または属性のリストです。この方法ではXPathを使わないので、子孫どうしが同じ関係である必要はありません。次は、Wikipediaの非常に大きな（12 GB以上）最新の記事データのダンプを読み込む例です。

@@156@@

:::note

`iterparse`は`stylesheet`と組み合わせられません。XSLTの変換には、メモリに木全体が必要ですが、それはまさに`iterparse`が避けるものです。そのため、`iterparse`とともに渡した`stylesheet`は、警告なしに無視されます。文書をXSLTで変換するには、代わりに`xpath`による解析を使ってください。

:::

### XMLの書き込み {#writing-xml}

`DataFrame`オブジェクトには、`DataFrame`の内容をXML文書として描画する、`to_xml`インスタンスメソッドがあります。

:::note

このメソッドは、DTD、CData、XSDスキーマ、処理命令、コメントなどの、XMLの特別な性質には対応していません。対応しているのは、ルートのレベルの名前空間だけです。ただし、`stylesheet`を使うと、最初の出力の後に設計を変えられます。

:::

いくつかの例を見てみましょう。

オプションなしのXMLの書き込み：

@@157@@

新しいルートと行の名前を指定したXMLの書き込み：

@@158@@

属性中心のXMLの書き込み：

@@159@@

要素と属性を混ぜた書き込み：

@@160@@

階層的な列を持つ`DataFrame`は、レベルをアンダースコアで区切った平らなXMLの要素名になります。

@@161@@

デフォルトの名前空間を指定したXMLの書き込み：

@@162@@

名前空間の接頭辞を指定したXMLの書き込み：

@@163@@

宣言や整形なしのXMLの書き込み：

@@164@@

XMLを書き込み、スタイルシートで変換する：

@@165@@

### XMLについての最後の注意 {#xml-final-notes}

- すべてのXML文書は、[W3Cの仕様](https://www.w3.org/TR/xml/)に従います。`etree`と`lxml`のどちらの解析器も、整形式でないマークアップ文書や、XMLの構文規則に従わないマークアップ文書の解析に失敗します。HTMLは、XHTMLの仕様に従わない限り、XML文書ではないことに注意してください。一方、KML、XAML、RSS、MusicML、MathMLなどのよく使われるほかのマークアップは、[XMLスキーマ](https://en.wikipedia.org/wiki/List_of_types_of_XML_schemas)に準拠しています。
- 上の理由から、アプリケーションがpandasの操作の前にXMLを組み立てる場合は、文字列の連結や正規表現による調整ではなく、`etree`や`lxml`のような適切なDOMライブラリを使って、必要な文書を組み立ててください。XMLは、マークアップの規則を持つ*特別な*テキストファイルであることを常に忘れないでください。
- 非常に大きなXMLファイル（数百MBから数GB）では、XPathとXSLTは、メモリを大量に使う操作になることがあります。大きなXMLファイルの読み書きに十分なRAM（おおよそテキストのサイズの5倍）を必ず用意してください。
- XSLTはプログラミング言語なので、注意して使ってください。このようなスクリプトは、環境のセキュリティのリスクになる可能性があり、大規模な再帰や無限の再帰の操作を実行することもあります。全体を実行する前に、必ず小さな断片でスクリプトをテストしてください。
- [etree](https://docs.python.org/ja/3/library/xml.etree.elementtree.html)解析器は、複雑なXPathとすべてのXSLTを除いて、`read_xml`と`to_xml`のすべての機能に対応しています。機能は限られていますが、`etree`は信頼できる有能な解析器であり、木の構築器です。大きなファイルでは性能が`lxml`にある程度劣ることがありますが、小から中規模のファイルでは、比較的気にならない程度です。

## Excelファイル {#excel-files}

[[read_excel()]]メソッドは、Pythonモジュールの`openpyxl`を使って、Excel 2007以降（`.xlsx`）のファイルを読み込めます。Excel 2003（`.xls`）とバイナリのExcel（`.xlsb`）のファイルは、[calamine](#calamine-excel-and-ods-files)エンジンを使って読み込めます。このエンジンは、ほかのすべてのExcelの形式にも対応しています。`DataFrame`をExcelに保存するには、[[DataFrame.to_excel()|to_excel()]]インスタンスメソッドを使います。一般に、動作は[csv](#csv-text-files)のデータを扱う場合と似ています。高度な使い方については、[クックブック](doc:user_guide/cookbook.html#cookbook-excel)を参照してください。

:::note

`engine=None`の場合、次の論理でエンジンが決まります。

- `path_or_buffer`がOpenDocument形式（.odf、.ods、.odt）の場合、[odf](https://pypi.org/project/odfpy/)が使われます。
- そうでなく、`path_or_buffer`がxls形式の場合、`xlrd`がインストールされていれば`xlrd`（非推奨）が、そうでなければ`calamine`が使われます。
- そうでなく、`path_or_buffer`がxlsb形式の場合、`pyxlsb`がインストールされていれば`pyxlsb`（非推奨）が、そうでなければ`calamine`が使われます。
- それ以外の場合、`openpyxl`が使われます（デフォルトとしては非推奨。下を参照）。

バージョン3.1.0で非推奨になりました。xlsx/xlsmファイルでは、将来のバージョンで、デフォルトのエンジンが`openpyxl`から`calamine`に変わります。現在の動作を保つには、`engine`を明示的に渡すか、`io.excel.xlsx.reader`オプションを設定してください（xlsmファイルの形式は、xlsxとして検出されます）。

`xlrd`エンジンと`pyxlsb`エンジンは、非推奨の警告を出し、将来のバージョンで削除されます。今すぐ代わりのエンジンを使うには、`engine="calamine"`を渡してください。

:::

### Excelファイルの読み込み {#reading-excel-files}

最も基本的な使い方では、`read_excel`は、Excelファイルのパスと、解析するシートを示す`sheet_name`を取ります。

`engine_kwargs`引数を使うと、pandasはこれらの引数をエンジンに渡します。そのためには、pandasが内部でどの関数を使っているかを知ることが重要です。

- openpyxlエンジンでは、pandasは`openpyxl.load_workbook()`を使って、`.xlsx`と`.xlsm`のファイルを読み込みます。
- xlrdエンジン（非推奨）では、pandasは`xlrd.open_workbook()`を使って、`.xls`のファイルを読み込みます。
- pyxlsbエンジン（非推奨）では、pandasは`pyxlsb.open_workbook()`を使って、`.xlsb`のファイルを読み込みます。
- odfエンジンでは、pandasは`odf.opendocument.load()`を使って、`.ods`のファイルを読み込みます。
- calamineエンジンでは、pandasは`python_calamine.load_workbook()`を使って、`.xlsx`、`.xlsm`、`.xls`、`.xlsb`、`.ods`のファイルを読み込みます。

@@166@@

#### `ExcelFile`クラス {#excelfile-class}

同じファイルの複数のシートを扱いやすくするために、`ExcelFile`クラスを使ってファイルを包み、それを`read_excel`に渡せます。ファイルがメモリに読み込まれるのは1回だけなので、複数のシートを読み込む性能が向上します。

@@167@@

`ExcelFile`クラスは、コンテキストマネージャーとしても使えます。

@@168@@

`sheet_names`プロパティは、ファイルにあるシートの名前のリストを作ります。

`ExcelFile`の主な用途は、異なる引数で複数のシートを解析することです。

@@169@@

すべてのシートに同じ解析の引数を使う場合は、性能を損なわずに、シート名のリストをそのまま`read_excel`に渡せることに注意してください。

@@170@@

#### シートの指定 {#specifying-sheets}

:::note

2番目の引数は`sheet_name`です。`ExcelFile.sheet_names`と混同しないでください。

:::

:::note

ExcelFileの`sheet_names`属性で、シートのリストを参照できます。

:::

- `sheet_name`引数では、読み込む1つまたは複数のシートを指定できます。
- `sheet_name`のデフォルト値は0で、最初のシートを読み込むことを示します。
- 文字列を渡すと、ブックの中の特定のシートの名前を指します。
- 整数を渡すと、シートの番号を指します。番号はPythonの慣習に従い、0から始まります。
- 文字列か整数のリストを渡すと、指定したシートの辞書を返します。
- `None`を渡すと、使えるすべてのシートの辞書を返します。

@@171@@

シートの番号を使う：

@@172@@

すべてデフォルト値を使う：

@@173@@

Noneを使ってすべてのシートを取得する：

@@174@@

リストを使って複数のシートを取得する：

@@175@@

`read_excel`は、`sheet_name`に、シート名のリスト、シートの位置のリスト、またはすべてのシートを読み込む`None`を設定すると、複数のシートを読み込めます。シートは、整数によるシートの番号か、文字列によるシート名で指定できます。

#### `MultiIndex`の読み込み {#reading-a-multiindex}

`read_excel`は、`index_col`に列のリストを渡すと`MultiIndex`のインデックスを、`header`に行のリストを渡すと`MultiIndex`の列を読み込めます。`index`か`columns`に、シリアル化されたレベルの名前がある場合は、レベルを構成する行/列を指定すると、それらも読み込まれます。

たとえば、名前のない`MultiIndex`のインデックスを読み込むには、次のようにします。

@@176@@

インデックスにレベルの名前がある場合は、同じ引数でそれらも解析されます。

@@177@@

元のファイルに`MultiIndex`のインデックスと列の両方がある場合は、それぞれを指定するリストを`index_col`と`header`に渡します。

@@178@@

:::note

`MultiIndex`の列を持つ`DataFrame`を[[DataFrame.to_excel()|to_excel()]]で書き込むと、ヘッダー行とデータの間に、インデックスの名前を含む行（インデックスに名前がない場合は空白）が必ず挿入されます。これにより形式が一意に決まります。`header`が2つ以上の行のリストで、`index_col`を指定した場合、`read_excel`はこの配置を前提とします。最後のヘッダー行の次の行で、`index_col`以外のセルがすべて空の場合、その行は、データではなくインデックスの名前と解釈されます。そのため、pandasが書き込んだものではなく、この区切りの行がないスプレッドシートでは、最初のデータ行の値がインデックスの列だけにあると、その行がインデックスの名前とみなされて失われます。解析器には、2つの配置を区別する方法がありません。ファイルに区切りの行がない場合は、`index_col`なしで読み込み、結果の列に対して[[DataFrame.set_index()|set_index()]]を呼び出してください。

:::

`index_col`で指定した列の欠損値は、`merged_cells=True`の`to_excel`と往復できるように、前方の値で埋められます。欠損値が前方の値で埋められないようにするには、`index_col`の代わりに、データを読み込んだ後に`set_index`を使ってください。

#### 特定の列の解析 {#parsing-specific-columns}

利用者がExcelで一時的な計算をするために列を挿入していて、それらの列を読み込みたくないことはよくあります。`read_excel`の`usecols`キーワードを使うと、解析する列の一部を指定できます。

Excelの列と範囲をコンマで区切った文字列で指定できます。

@@179@@

`usecols`が整数のリストの場合は、解析するファイルの列の番号とみなされます。

@@180@@

要素の順序は無視されるので、`usecols=[0, 1]`は`[1, 0]`と同じです。

`usecols`が文字列のリストの場合、それぞれの文字列は、利用者が`names`で指定した列名か、文書のヘッダー行から推測した列名に対応するとみなされます。これらの文字列が、どの列を解析するかを決めます。

@@181@@

要素の順序は無視されるので、`usecols=['baz', 'joe']`は`['joe', 'baz']`と同じです。

`usecols`が呼び出し可能オブジェクトの場合は、列名に対して関数が評価され、関数が`True`と評価された名前が返ります。

@@182@@

#### 日付の解析 {#parsing-dates}

日時のような値は、通常、excelファイルを読み込むときに、適切なdtypeに自動的に変換されます。しかし、日付のように*見える*文字列の列（ただし、excelでは実際には日付として書式設定されていない）がある場合は、`parse_dates`キーワードを使って、それらの文字列を日時に解析できます。

@@183@@

#### セルの変換器 {#cell-converters}

`converters`オプションを使うと、Excelのセルの内容を変換できます。たとえば、列をブール値に変換するには、次のようにします。

@@184@@

このオプションは欠損値を処理し、変換器の中の例外を欠損データとして扱います。変換は、列全体ではなくセルごとに適用されるので、配列のdtypeは保証されません。たとえば、NaNは厳密には浮動小数点数なので、欠損値を含む整数の列を、整数のdtypeの配列に変換することはできません。欠損データを手動でマスクすると、整数のdtypeに戻せます。

@@185@@

#### dtypeの指定 {#dtype-specifications}

変換器の代わりに、`dtype`キーワードを使って、列全体の型を指定できます。このキーワードは、列名から型への辞書を取ります。型の推測をせずにデータを解釈するには、`str`型か`object`型を使います。

@@186@@

### Excelファイルの書き込み {#writing-excel-files}

#### ディスクへのExcelファイルの書き込み {#writing-excel-files-to-disk}

`DataFrame`オブジェクトをExcelファイルのシートに書き込むには、`to_excel`インスタンスメソッドを使います。引数は、上で説明した`to_csv`とほぼ同じです。最初の引数はexcelファイルの名前で、省略可能な2番目の引数は`DataFrame`を書き込むシートの名前です。例を示します。

@@187@@

拡張子が`.xlsx`のファイルは、（使えるなら）`xlsxwriter`か、`openpyxl`を使って書き込まれます。

`DataFrame`は、REPLの出力をまねるように書き込まれます。`index_label`は、1行目ではなく2行目に置かれます。`to_excel()`の`merge_cells`オプションを`False`に設定すると、1行目に置けます。

@@188@@

1つのExcelファイルの別々のシートに、別々の`DataFrame`を書き込むには、[[ExcelWriter]]を渡せます。

@@189@@

`engine_kwargs`引数を使うと、pandasはこれらの引数をエンジンに渡します。そのためには、pandasが内部でどの関数を使っているかを知ることが重要です。

- openpyxlエンジンでは、pandasは、新しいシートを作るために`openpyxl.Workbook()`を、既存のシートにデータを追記するために`openpyxl.load_workbook()`を使います。openpyxlエンジンは、`.xlsx`と`.xlsm`のファイルに書き込みます。
- xlsxwriterエンジンでは、pandasは`xlsxwriter.Workbook()`を使って、`.xlsx`のファイルに書き込みます。
- odfエンジンでは、pandasは`odf.opendocument.OpenDocumentSpreadsheet()`を使って、`.ods`のファイルに書き込みます。

#### メモリへのExcelファイルの書き込み {#writing-excel-files-to-memory}

pandasでは、[[ExcelWriter]]を使って、`StringIO`や`BytesIO`のようなバッファーのようなオブジェクトにExcelファイルを書き込めます。

@@190@@

:::note

`engine`は省略可能ですが、指定することを勧めます。エンジンを設定すると、作られるブックのバージョンが決まります。`'openpyxl'`か`'xlsxwriter'`を使うと、Excel 2007形式のブック（xlsx）が作られます。省略した場合は、Excel 2007形式のブックが作られます。

:::

### Excelの書き込みエンジン {#excel-writer-engines}

pandasは、次の2つの方法でExcelの書き込みエンジンを選びます。

1. `engine`キーワード引数
2. ファイル名の拡張子（設定オプションで指定したデフォルトを使う）

デフォルトでは、pandasは、`.xlsx`には[XlsxWriter](https://xlsxwriter.readthedocs.io)、`.xlsm`には[openpyxl](https://openpyxl.readthedocs.io/)、`.ods`には[odfpy](https://pypi.org/project/odfpy/)を使います。複数のエンジンがインストールされている場合は、[設定オプション](doc:user_guide/options.html#options)の`io.excel.xlsx.writer`、`io.excel.xlsm.writer`、`io.excel.ods.writer`を設定して、デフォルトのエンジンを設定できます。[XlsxWriter](https://xlsxwriter.readthedocs.io)が使えない場合、pandasは`.xlsx`ファイルに[openpyxl](https://openpyxl.readthedocs.io/)を使います。

使う書き込みエンジンを指定するには、`to_excel`と`ExcelWriter`にengineキーワード引数を渡せます。組み込みのエンジンは次のとおりです。

- `openpyxl`
- `xlsxwriter`
- `odf`

@@191@@

### スタイルと書式設定 {#style-and-formatting}

pandasから作ったExcelのワークシートの見た目は、`DataFrame`の`to_excel`メソッドの次の引数を使って変更できます。

- `float_format`：浮動小数点数の書式文字列（デフォルトは`None`）。
- `freeze_panes`：固定する最も下の行と最も右の列を表す、2つの整数のタプル。どちらも1から始まるので、(1, 1)は最初の行と最初の列を固定します（デフォルトは`None`）。
- `autofilter`：すべての列に自動フィルターを追加するかどうかを示すブール値（デフォルトは`False`）。

:::note

pandas 3.0以降、`to_excel`メソッドで作ったスプレッドシートには、デフォルトでスタイルが含まれません。`to_excel`で出力するワークシートのテキストを太字にしたり、罫線のスタイルを追加したりしたい場合は、[[io.formats.style.Styler.to_excel|Styler.to_excel()]]を使って、スタイル付きのexcelファイルを作れます。スプレッドシートのスタイル設定のドキュメントは、[こちら](doc:user_guide/style.html#export-to-excel)を参照してください。

:::

@@192@@

[Xlsxwriter](https://xlsxwriter.readthedocs.io)エンジンを使うと、`to_excel`メソッドで作ったExcelのワークシートの書式を制御するための多くのオプションが使えます。優れた例が、[Xlsxwriter](https://xlsxwriter.readthedocs.io)のドキュメントの https://xlsxwriter.readthedocs.io/working_with_pandas.html にあります。

## OpenDocumentスプレッドシート {#opendocument-spreadsheets}

[Excelファイル](#excel-files)用のioメソッドは、[odfpy](https://pypi.org/project/odfpy/)モジュールを使った、OpenDocumentスプレッドシートの読み書きにも対応しています。OpenDocumentスプレッドシートの読み書きの動作と機能は、`engine='odf'`を使って[Excelファイル](#excel-files)に対してできることと同じです。省略可能な依存パッケージの「odfpy」をインストールする必要があります。

[[read_excel()]]メソッドは、OpenDocumentスプレッドシートを読み込めます。

@@193@@

同じように、[[DataFrame.to_excel()|to_excel()]]メソッドは、OpenDocumentスプレッドシートに書き込めます。

@@194@@

## バイナリのExcel（.xlsb）ファイル {#binary-excel-xlsb-files}

[[read_excel()]]メソッドは、[calamine](#calamine-excel-and-ods-files)エンジンを使って、バイナリのExcelファイルも読み込めます。バイナリのExcelファイルの読み込みの動作と機能は、[Excelファイル](#excel-files)に対してできることとほぼ同じです。

@@195@@

:::note

`pyxlsb`エンジンは、インストールされていれば、今も`.xlsb`ファイルにデフォルトで使われますが、非推奨です。このエンジンはファイルの日時の型を認識せず、代わりにExcelの生のシリアル値を返します。`engine="calamine"`を優先してください。

:::

:::note

現在、pandasはバイナリのExcelファイルの*読み込み*だけに対応しています。書き込みは実装されていません。

:::

## Calamine（ExcelファイルとODSファイル） {#calamine-excel-and-ods-files}

[[read_excel()]]メソッドは、`python-calamine`モジュールを使って、Excelファイル（`.xlsx`、`.xlsm`、`.xls`、`.xlsb`）とOpenDocumentスプレッドシート（`.ods`）を読み込めます。このモジュールは、Rustのライブラリ[calamine](https://crates.io/crates/calamine)のバインディングで、ほとんどの場合、ほかのエンジンより高速です。省略可能な依存パッケージの「python-calamine」をインストールする必要があります。

@@196@@

## クリップボード {#clipboard}

データを取り込む手軽な方法は、[[read_clipboard()]]メソッドを使うことです。このメソッドは、クリップボードのバッファーの内容を受け取り、`read_csv`メソッドに渡します。たとえば、次のテキストをクリップボードにコピーします（多くのオペレーティングシステムではCTRL-C）。

@@197@@

次に、以下を呼び出して、データを直接`DataFrame`に取り込みます。

@@198@@

`to_clipboard`メソッドを使うと、`DataFrame`の内容をクリップボードに書き込めます。その後、クリップボードの内容をほかのアプリケーションに貼り付けられます（多くのオペレーティングシステムではCTRL-V）。ここでは、`DataFrame`をクリップボードに書き込み、それを読み戻す例を示します。

@@199@@

先ほどクリップボードに書き込んだのと同じ内容が戻ってきたことがわかります。

:::note

Linuxでこれらのメソッドを使うには、xclipまたはxsel（PyQt5、PyQt4、またはqtpyとともに）をインストールする必要がある場合があります。

:::

## pickle化 {#pickling}

pandasのすべてのオブジェクトには、Pythonの`cPickle`モジュールを使ってデータ構造をpickle形式でディスクに保存する、`to_pickle`メソッドがあります。

@@200@@

`pandas`名前空間の`read_pickle`関数を使うと、pickle化したpandasのオブジェクト（またはpickle化したほかのオブジェクト）をファイルから読み込めます。

@@201@@

:::warning

信頼できない出所から受け取ったpickle化されたデータを読み込むのは、安全でない場合があります。

https://docs.python.org/ja/3/library/pickle.html を参照してください。

:::

:::warning

[[read_pickle()]]の後方互換性が保証されるのは、pandasの現在または1つ前のメジャーバージョンで作ったpickleだけです。たとえば、pandas 3.x.yでは、対応する最も古いpickleは2.0.0のものです。

:::

### 圧縮したpickleファイル {#compressed-pickle-files}

[[read_pickle()]]、[[DataFrame.to_pickle()]]、[[Series.to_pickle()]]は、圧縮したpickleファイルを読み書きできます。読み書きには、`gzip`、`bz2`、`xz`、`zstd`の圧縮の種類が使えます。`zip`ファイル形式は読み込みだけに対応していて、含まれる読み込み対象のデータファイルは1つだけでなければなりません。

圧縮の種類は、明示的な引数で指定することも、ファイルの拡張子から推測することもできます。「infer」の場合は、ファイル名が`'.gz'`、`'.bz2'`、`'.zip'`、`'.xz'`、`'.zst'`で終わるなら、それぞれ`gzip`、`bz2`、`zip`、`xz`、`zstd`を使います。

圧縮プロトコルにオプションを渡すために、compression引数を`dict`にすることもできます。この辞書には、圧縮プロトコルの名前を設定した`'method'`キーが必要で、値は\{`'zip'`, `'gzip'`, `'bz2'`, `'xz'`, `'zstd'`\}のどれかでなければなりません。そのほかのキーと値の組は、すべて内部で使う圧縮ライブラリに渡されます。

@@202@@

明示的な圧縮の種類を使う：

@@203@@

拡張子から圧縮の種類を推測する：

@@204@@

デフォルトは「infer」：

@@205@@

圧縮を速くするために、圧縮プロトコルにオプションを渡す：

@@206@@

## msgpack {#msgpack}

pandasの`msgpack`への対応は、バージョン1.0.0で削除されました。代わりに[pickle](#pickling)を使うことを勧めます。

または、pandasのオブジェクトをネットワークで送るために、Arrow IPCのシリアル化形式を使うこともできます。pyarrowのドキュメントは、[こちら](https://arrow.apache.org/docs/python/ipc.html)を参照してください。

## HDF5（PyTables） {#hdf5-pytables}

`HDFStore`は、優れた[PyTables](https://www.pytables.org/)ライブラリを使い、高性能なHDF5形式でpandasのデータを読み書きする、辞書のようなオブジェクトです。高度な使い方については、[クックブック](doc:user_guide/cookbook.html#cookbook-hdf)を参照してください。

:::note

pandasは、PyTablesの上に作られたpandas独自の配置を使って、HDF5ファイルを読み書きします。[[read_hdf()]]と`HDFStore`は、pandasのオブジェクトの往復を目的としたもので、`h5py`や通常のPyTablesで直接作られたもののような、**任意のHDF5ファイルは読み込みません**。一般のHDF5ファイルを扱うには、`h5py`か`PyTables`を直接使ってください。

:::

:::warning

pandasは、HDF5ファイルの読み書きにPyTablesを使います。PyTablesでは、object-dtypeのデータをpickleでシリアル化できます。信頼できない出所から受け取ったpickle化されたデータを読み込むのは、安全でない場合があります。

詳しくは https://docs.python.org/ja/3/library/pickle.html を参照してください。

:::

@@207@@

辞書にキーと値の組を追加するのと同じように、オブジェクトをファイルに書き込めます。

@@208@@

現在の、または後のPythonセッションで、保存したオブジェクトを取得できます。

@@209@@

キーで指定したオブジェクトの削除：

@@210@@

ストアを閉じる、またコンテキストマネージャーを使う：

@@211@@

### 読み書きのAPI {#read-write-api}

`HDFStore`は、`read_csv`と`to_csv`の動作と同じように、読み込みに`read_hdf`、書き込みに`to_hdf`を使うトップレベルのAPIに対応しています。

@@212@@

:::note

`append=True`は、[table形式](#table-format)でだけ使えます。デフォルトの形式は`fixed`で、より高速ですが、追記も検索もできません。既存の`fixed`形式のオブジェクトに対して`append=True`で`to_hdf`を呼び出すと、`ValueError`が送出されます。後で追記するつもりなら、`format="table"`を渡してください（または`pd.set_option("io.hdf.default_format", "table")`を設定してください）。追記するたびに、既存のテーブルとまったく同じ列を、同じ順序で使わなければなりません。

:::

HDFStoreは、デフォルトでは、すべてが欠損している行を取り除きません。すべてがNaNの行を書き込む前に取り除くには、[[DataFrame.to_hdf()|to_hdf()]]を呼び出す前に[[DataFrame.dropna()]]を使います。

:::warning[バージョン3.1.0で非推奨]

[[DataFrame.to_hdf()|to_hdf()]]、[[HDFStore.put()]]、[[HDFStore.append()]]、`HDFStore.append_to_multiple()`の`dropna`キーワードと、`io.hdf.dropna_table`オプションは非推奨です。代わりに、書き込む前に[[DataFrame.dropna()]]を使ってください。

:::

@@213@@

### fixed形式 {#fixed-format}

上の例は、`put`を使った保存を示しています。これは、`fixed`形式と呼ばれる固定の配列形式で、`PyTables`にHDF5を書き込みます。この種類のストアは、一度書き込むと追記**できません**（ただし、単に削除して書き直すことはできます）。**検索もできず**、全体を取得しなければなりません。列名に重複があるデータフレームにも対応していません。`fixed`形式のストアは、`table`のストアに比べて、書き込みが非常に高速で、読み込みがわずかに高速です。この形式は、`put`か`to_hdf`を使うとき、または`format='fixed'`か`format='f'`で、デフォルトで指定されます。

:::warning

`fixed`形式では、`where`を使って取得しようとすると、`TypeError`が送出されます。

@@214@@

:::

### table形式 {#table-format}

`HDFStore`は、ディスク上の`PyTables`の別の形式である`table`形式にも対応しています。概念的には、`table`は、行と列のある、DataFrameとよく似た形をしています。`table`には、同じセッションでも別のセッションでも追記できます。さらに、削除と検索の操作にも対応しています。この形式は、`append`、`put`、`to_hdf`に`format='table'`か`format='t'`を渡して指定します。

`pd.set_option('io.hdf.default_format','table')`のように、この形式をオプションとして設定することもできます。これにより、`put/append/to_hdf`は、デフォルトで`table`形式で保存するようになります。

@@215@@

:::note

`put`操作に`format='table'`か`format='t'`を渡しても、`table`を作れます。

:::

:::note

空の`DataFrame`や`Series`を、`format='table'`か`append`で書き込んでも、何も起こりません。ストアは変更されず、`UserWarning`が出ます。空のオブジェクトを保存するには、`format='fixed'`を使ってください。

:::

### 階層的なキー {#hierarchical-keys}

ストアのキーは文字列で指定できます。キーは、階層的なパス名のような形式（例：`foo/bar/bah`）にでき、その場合、サブストア（PyTablesの用語では`Groups`）の階層が作られます。キーは先頭の「/」なしで指定でき、**常に**絶対パスです（たとえば、「foo」は「/foo」を指します）。削除の操作は、サブストアの中と**その下**のすべてを削除することがあるので、*注意*してください。

@@216@@

`walk`メソッドを使うと、グループの階層をたどれます。このメソッドは、各グループのキーと、その内容の相対的なキーのタプルを生成します。

@@217@@

:::warning

階層的なキーは、上で説明したルートノードの下に保存した項目のような、ドット（属性）によるアクセスでは取得できません。

@@218@@

@@219@@

代わりに、明示的な文字列のキーを使ってください。

@@220@@

:::

### 型の保存 {#storing-types}

#### テーブルへの混合型の保存 {#storing-mixed-types-in-a-table}

dtypeの混ざったデータの保存に対応しています。文字列は、追記した列の最大のサイズを使って、固定幅で保存されます。その後で、より長い文字列を追記しようとすると、`ValueError`が送出されます。

appendに引数として``min_itemsize={`values`: size}``を渡すと、文字列の列の最小値をより大きく設定できます。現在、`浮動小数点数、文字列、整数、ブール値、datetime64`の保存に対応しています。文字列の列では、appendに`nan_rep`を渡すと、ディスク上で欠損値に使う表現（`np.nan`と相互に変換されます）を変えられます。下の[nan_rep](#nan-rep)を参照してください。

@@221@@

#### MultiIndexのDataFrameの保存 {#storing-multiindex-dataframes}

MultiIndexの`DataFrame`をテーブルとして保存するのは、同種のインデックスの`DataFrame`の保存/選択とよく似ています。

@@222@@

:::note

`index`キーワードは予約されていて、レベルの名前には使えません。

:::

### 検索 {#querying}

#### テーブルの検索 {#querying-a-table}

`select`と`delete`の操作には、省略可能な条件があり、データの一部だけを選択/削除するように指定できます。これにより、ディスク上に非常に大きなテーブルを置き、データの一部だけを取得できます。

検索は、内部で`Term`クラスを使って、ブール式として指定します。

- `index`と`columns`は、`DataFrame`で使えるインデクサーです。
- `data_columns`を指定した場合は、それらを追加のインデクサーとして使えます。
- MultiIndexのレベルの名前。指定しない場合のデフォルトの名前は`level_0`、`level_1`、…です。

有効な比較演算子は次のとおりです。

`=, ==, !=, >, >=, <, <=`

有効なブール式は、次のもので組み合わせます。

- `|`：または
- `&`：かつ
- `(`と`)`：グループ化

これらの規則は、pandasのインデックス参照でのブール式の使い方と似ています。

:::note

- `=`は、自動的に比較演算子の`==`に展開されます
- `~`は否定の演算子ですが、非常に限られた状況でだけ使えます
- 式のリスト/タプルを渡すと、`&`で組み合わされます

:::

次は有効な式です。

- `'index >= date'`
- `"columns = ['A', 'D']"`
- `"columns in ['A', 'D']"`
- `'columns = A'`
- `'columns == A'`
- `"~(columns = ['A', 'B'])"`
- `'index > df.index[3] & string = "bar"'`
- `'(index > df.index[3] & index <= df.index[6]) | string = "bar"'`
- `"ts >= Timestamp('2012-02-01')"`
- `"major_axis>=20130101"`

`indexers`は、部分式の左辺に置きます。

`columns`、`major_axis`、`ts`

（比較演算子の後の）部分式の右辺には、次のものを置けます。

- 評価される関数。例：`Timestamp('2012-02-01')`
- 文字列。例：`"bar"`
- 日付のようなもの。例：`20130101`、`"20130101"`
- リスト。例：`"['A', 'B']"`
- ローカルの名前空間で定義した変数。例：`date`

:::note

検索式に文字列を埋め込んで渡すことは勧めません。目的の文字列を変数に代入し、その変数を式で使ってください。たとえば、次のようにします。

@@223@@

次のようにはしないでください。

@@224@@

後者は動作**せず**、`SyntaxError`が送出されます。変数`string`には、単一引用符の後に二重引用符があることに注意してください。

*どうしても*埋め込む必要がある場合は、`'%r'`書式指定子を使ってください。

@@225@@

これにより、`string`が引用符で囲まれます。

:::

いくつかの例を示します。

@@226@@

インラインの関数の評価を含むブール式を使う：

@@227@@

インラインの列の参照を使う：

@@228@@

`columns`キーワードを指定すると、返す列のリストを選択できます。これは、`'columns=list_of_columns_to_filter'`を渡すのと同じです。

@@229@@

:::note

`PyTables`の`table`ストアは行指向なので、`columns`を渡しても、ディスクから行の幅全体を読み込むことは避けられず、返されるオブジェクトが絞り込まれるだけです。幅の広いテーブルから選択するときに最大のメモリ使用量を抑えるには、`chunksize`を渡し、チャンクを連結します。

@@230@@

:::

`start`引数と`stop`引数を指定すると、全体の検索範囲を制限できます。これらは、テーブルの総行数に対する位置です。

:::note

`start`と`stop`は、`where`による絞り込みの後ではなく**前**に、テーブルに適用されます。`select(..., where="A > 0", stop=1)`は、テーブルの最初の行だけを読み込み、*それから*その行に`where`を適用します。そのため、最初の行が条件に合わなければ、空の結果を返します。これは、SQLの慣用的な書き方の`SELECT * FROM df WHERE A > 0 LIMIT 1`とは異なります。

:::

:::note

検索式に未知の変数の参照がある場合、`select`は`ValueError`を送出します。通常、これはdata_columnで**ない**列で選択しようとしていることを意味します。

検索式が有効でない場合、`select`は`SyntaxError`を送出します。

:::

#### timedelta64[ns]の検索 {#query-timedelta64-ns}

`timedelta64[ns]`型を使って、保存と検索ができます。条件は`<float>(<unit>)`の形式で指定できます。ここで、floatは符号付き（また小数）でもよく、unitには、timedeltaの`D,s,ms,us,ns`を使えます。例を示します。

@@231@@

#### MultiIndexの検索 {#query-multiindex}

レベルの名前を使って、`MultiIndex`から選択できます。

@@232@@

`MultiIndex`のレベルの名前が`None`の場合、レベルは、`level_n`キーワードを通じて自動的に使えるようになります。`n`は、選択に使う`MultiIndex`のレベルです。

@@233@@

#### インデックスの作成 {#indexing}

テーブルにデータを入れた後（`append/put`操作の後）に、`create_table_index`を使って、テーブルのインデックスを作成/変更できます。テーブルのインデックスを作ることを**強く**勧めます。インデックスを付けた次元を`where`として`select`を使うと、検索が大幅に速くなります。

:::note

インデックスは、indexablesと、指定したデータ列に自動的に作られます。この動作は、`append`に`index=False`を渡すと無効にできます。

:::

@@234@@

大量のデータをストアに追記するときは、追記ごとのインデックスの作成を無効にし、最後に作り直すと便利なことがよくあります。

@@235@@

そして、追記が終わったら、インデックスを作ります。

@@236@@

既存のストアに、完全にソートされたインデックス（CSI）を作る方法は、[こちら](https://stackoverflow.com/questions/17893370/ptrepack-sortby-needs-full-index)を参照してください。

#### データ列による検索 {#query-via-data-columns}

（常に検索できる`indexable`の列のほかに）検索できるようにしたい特定の列を指定（してインデックスを作成）できます。たとえば、よく行う次の操作をディスク上で実行し、この検索に合うフレームだけを返したいとします。`data_columns = True`を指定すると、すべての列を`data_columns`にできます。

@@237@@

多くの列を`データ列`にすると性能がいくらか低下するので、どの列を指定するかは利用者が決めます。また、最初の追記/保存の操作の後は、データ列（とindexables）を変更できません（もちろん、データを読み込んで新しいテーブルを作ることはできます！）。

#### イテレーター {#iterator}

`select`と`select_as_multiple`に`iterator=True`か`chunksize=number_in_a_chunk`を渡すと、結果のイテレーターを返せます。デフォルトでは、1つのチャンクで50,000行が返ります。

@@238@@

:::note

`read_hdf`でもイテレーターを使えます。この場合、ストアが開かれ、反復が終わると自動的に閉じられます。

@@239@@

:::

chunksizeキーワードは、**元の**行に適用されることに注意してください。そのため、検索をする場合、chunksizeはテーブルの全体の行を分割してから検索を適用し、大きさが異なる可能性のあるチャンクのイテレーターを返します。

次は、検索を作り、それを使って同じ大きさのチャンクを返す方法です。

@@240@@

#### 高度な検索 {#advanced-queries}

##### 1つの列の選択 {#select-a-single-column}

1つのindexableまたはデータ列を取得するには、`select_column`メソッドを使います。これにより、たとえばインデックスを非常に高速に取得できます。結果は、行番号をインデックスとする`Series`で返ります。現在、`where`による選択は受け付けません。

@@241@@

##### 座標の選択 {#selecting-coordinates}

検索の座標（つまり、インデックスの位置）を取得したいことがあります。次のメソッドは、結果の位置の`Index`を返します。これらの座標は、その後の`where`の操作にも渡せます。

@@242@@

##### whereのマスクを使った選択 {#selecting-using-a-where-mask}

検索で、選択する行のリストを作ることがあります。通常、この`mask`は、インデックス参照の操作の結果の`index`です。次の例は、DatetimeIndexのうち5月のものを選択します。

@@243@@

##### Storerオブジェクト {#storer-object}

保存したオブジェクトを調べたい場合は、`get_storer`で取得します。たとえば、プログラムでオブジェクトの行数を取得するために使えます。

@@244@@

#### 複数のテーブルの検索 {#multiple-table-queries}

`append_to_multiple`メソッドと`select_as_multiple`メソッドは、複数のテーブルへの追記/選択を一度に実行できます。考え方は、列のほとんど/すべてにインデックスを付けた1つのテーブル（選択用テーブルと呼びます）を用意し、それに対して検索をするというものです。ほかのテーブルは、選択用テーブルのインデックスに一致するインデックスを持つ、データ用のテーブルです。これにより、選択用テーブルに対して非常に高速な検索をしながら、大量のデータを取得できます。この方法は、非常に幅の広いテーブルを持つのと似ていますが、より効率的な検索ができます。

`append_to_multiple`メソッドは、`d`に従って、与えられた1つのDataFrameを複数のテーブルに分割します。`d`は、テーブルの名前を、そのテーブルに入れる「列」のリストに対応させる辞書です。リストの代わりに`None`を使うと、そのテーブルには、与えられたDataFrameの、指定されていない残りの列が入ります。`selector`引数は、どのテーブルが（検索をする）選択用テーブルかを定義します。`dropna`引数は、テーブルどうしを確実に同期させるために、入力の`DataFrame`から行を取り除きます。つまり、書き込むテーブルのどれかで、ある行がすべて`np.nan`の場合、その行はすべてのテーブルから取り除かれます。

`dropna`がFalseの場合、**テーブルを同期させる責任は利用者にあります**。すべてが`np.Nan`の行はHDFStoreに書き込まれないことを忘れないでください。そのため、`dropna=False`を指定すると、一部のテーブルの行がほかより多くなることがあり、`select_as_multiple`が動作しなかったり、予期しない結果を返したりする可能性があります。

@@245@@

### テーブルからの削除 {#delete-from-a-table}

`where`を指定すると、テーブルから選択的に削除できます。行を削除するときは、`PyTables`が行を消去し、それから後に続くデータを**移動**することで行を削除する、と理解しておくことが重要です。そのため、データの向きによっては、削除は非常に負荷の高い操作になる可能性があります。最適な性能を得るには、削除する次元を`indexables`の最初にするとよいでしょう。

データは、（ディスク上で）`indexables`の順に並びます。簡単な使用例を示します。`major_axis`に日付、`minor_axis`にIDを持つ、パネル型のデータを保存するとします。データは、次のように交互に並びます。

- date_1
  - id_1
  - id_2
  - .
  - id_n
- date_2
  - id_1
  - .
  - id_n

`major_axis`に対する削除の操作は、1つのチャンクが削除され、後に続くデータが移動されるだけなので、かなり高速であることがわかるでしょう。一方、`minor_axis`に対する削除の操作は、非常に負荷が高くなります。この場合、削除するデータ以外のすべてを選択する`where`を使って、テーブルを書き直すほうが、ほぼ確実に高速です。

:::warning

HDF5は、h5ファイルの**領域を自動的には再利用しない**ことに注意してください。そのため、削除（またはノードの削除）と再度の追加を繰り返すと、**ファイルサイズが大きくなる傾向があります**。

ファイルを*再パックして整理*するには、[ptrepack](#ptrepack)を使ってください。

:::

### 注意点 {#notes-caveats}

#### 圧縮 {#compression}

`PyTables`では、保存するデータを圧縮できます。これは、テーブルだけでなく、すべての種類のストアに当てはまります。圧縮の制御には、`complevel`と`complib`の2つの引数を使います。

- `complevel`は、データを圧縮するかどうかと、どの程度強く圧縮するかを指定します。`complevel=0`と`complevel=None`は圧縮を無効にし、`0<complevel<10`は圧縮を有効にします。
- `complib`は、使う圧縮ライブラリを指定します。何も指定しない場合は、デフォルトのライブラリ`zlib`が使われます。`complib`が効果を持つのは、`complevel`に`0`より大きい値を設定した場合だけであることに注意してください。`complib`だけを渡すと、データは圧縮されずに書き込まれ、`UserWarning`が出ます。圧縮ライブラリは、通常、よい圧縮率か速度のどちらかに最適化されていて、結果はデータの種類によって決まります。どの種類の圧縮を選ぶかは、具体的な必要とデータによります。使える圧縮ライブラリの一覧を示します。

  - [zlib](https://zlib.net/)：デフォルトの圧縮ライブラリ。圧縮の古典で、よい圧縮率が得られますが、やや低速です。
  - [lzo](https://www.oberhumer.com/opensource/lzo/)：高速な圧縮と展開。
  - [bzip2](https://sourceware.org/bzip2/)：よい圧縮率。
  - [blosc](https://www.blosc.org/)：高速な圧縮と展開。

    bloscの別の圧縮器への対応：

    - [blosc:blosclz](https://www.blosc.org/)：`blosc`のデフォルトの圧縮器です。
    - [blosc:lz4](https://fastcompression.blogspot.com/p/lz4.html)：小型で、非常によく使われる高速な圧縮器。
    - [blosc:lz4hc](https://fastcompression.blogspot.com/p/lz4.html)：LZ4を調整したもので、速度と引き換えに、よりよい圧縮率が得られます。
    - [blosc:snappy](https://google.github.io/snappy/)：多くの場所で使われている、よく知られた圧縮器。
    - [blosc:zlib](https://zlib.net/)：古典。上のものよりやや低速ですが、よりよい圧縮率が得られます。
    - [blosc:zstd](https://facebook.github.io/zstd/)：非常によくバランスの取れたコーデック。上のものの中で最もよい圧縮率が、それなりに高速に得られます。

  `complib`に、挙げたライブラリ以外のものを指定すると、`ValueError`例外が送出されます。

:::note

`complib`オプションで指定したライブラリがプラットフォームにない場合、特に知らせることなく、圧縮には`zlib`が使われます。

:::

ファイルの中のすべてのオブジェクトの圧縮を有効にする：

@@246@@

または、圧縮が有効でないストアで、その場で圧縮する（これはテーブルにだけ適用されます）：

@@247@@

#### ptrepack {#ptrepack}

`PyTables`では、最初から圧縮を有効にするよりも、書き込んだ後にテーブルを圧縮するほうが、書き込みの性能がよくなります。`PyTables`に付属するユーティリティの`ptrepack`を使えます。さらに、`ptrepack`は、後から圧縮レベルを変更できます。

@@248@@

また、`ptrepack in.h5 out.h5`は、ファイルを*再パック*し、以前に削除した領域を再利用できるようにします。または、単にファイルを削除して書き直すか、`copy`メソッドを使うこともできます。

#### 注意事項 {#caveats}

:::warning

`HDFStore`は、**書き込みについてスレッドセーフではありません**。内部で使う`PyTables`は、（スレッドまたはプロセスによる）並行の読み込みだけに対応しています。読み込みと書き込みを*同時に*する必要がある場合は、これらの操作を、1つのプロセスの1つのスレッドで直列化する必要があります。そうしないと、データが破損します。詳しくは[#2397](https://github.com/pandas-dev/pandas/issues/2397)を参照してください。

:::

- 複数のプロセスの間の書き込みアクセスをロックで管理する場合は、書き込みロックを解放する前に[`fsync()`](https://docs.python.org/ja/3/library/os.html#os.fsync)を使うとよいでしょう。便利なように、`store.flush(fsync=True)`でこれを実行できます。
- 一度`table`を作ると、列（DataFrame）は固定されます。追記できるのは、まったく同じ列だけです。
- タイムゾーン（例：`zoneinfo.ZoneInfo('US/Eastern')`）は、タイムゾーンのバージョンが異なると、等しいとは限らないことに注意してください。そのため、あるバージョンのタイムゾーンライブラリを使ってHDFStoreの中で特定のタイムゾーンに設定したデータを、別のバージョンで更新すると、これらのタイムゾーンは等しいとみなされないので、データはUTCに変換されます。同じバージョンのタイムゾーンライブラリを使うか、更新されたタイムゾーンの定義で`tz_convert`を使ってください。

:::warning

列名を属性の選択に使えない場合、`PyTables`は`NaturalNameWarning`を表示します。*自然な*識別子は、文字、数字、アンダースコアだけを含み、数字で始まりません。そのほかの識別子は`where`句で使えず、一般に使わないほうがよいものです。

:::

### データ型 {#datatypes}

`HDFStore`は、object dtypeを、内部で使う`PyTables`のdtypeに対応させます。つまり、次の型は動作することがわかっています。

| 型 | 欠損値の表現 |
| --- | --- |
| 浮動小数点数：`float64, float32, float16` | `np.nan` |
| 整数：`int64, int32, int8, uint64,uint32, uint8` |  |
| ブール値 |  |
| `datetime64[ns]` | `NaT` |
| `timedelta64[ns]` | `NaT` |
| カテゴリカル：下の節を参照 |  |
| object：`strings` | `np.nan` |

`unicode`の列には対応しておらず、**失敗します**。

いくつかの拡張dtypeは、DataFrameの列やSeriesの値として対応しておらず、書き込みのときに[`NotImplementedError`](https://docs.python.org/ja/3/library/exceptions.html#NotImplementedError)が送出されます。特に、[[IntervalDtype]]、[[SparseDtype]]、NULL許容の整数/浮動小数点数/ブール値のdtype（`Int8`、`Float64`、`boolean`など）は保存できません。書き込む前に、このような列をNumPyのdtypeに変換してください（例：`df["col"] = df["col"].astype("float64")`）。これらのdtypeを行の[[Index]]として使う場合にも、同じ制限が当てはまります。インデックスがこれらのdtypeのどれかである[[Series]]や[[DataFrame]]も、同じように書き込めません。

#### カテゴリカルデータ {#categorical-data}

`category` dtypeを含むデータを`HDFStore`に書き込めます。検索は、object配列の場合と同じように動作します。ただし、順序の比較の`<`、`<=`、`>`、`>=`では、列が`ordered=True`で書き込まれている必要があり、値ではなくカテゴリの順序で比較されます。なお、`category` dtypeのデータは、より効率的な方法で保存されます。

@@249@@

#### 文字列の列 {#string-columns}

**min_itemsize**

`HDFStore`の内部の実装では、文字列の列に固定の列幅（itemsize）を使います。文字列の列のitemsizeは、**最初の追記**で`HDFStore`に渡された（その列の）データの長さの最大値として計算されます。その後の追記で、列に収まる長さ**より長い**文字列が現れると、例外が送出されます（そうしないと、これらの列が知らせなしに切り詰められ、情報が失われる可能性があります）。将来は、これを緩めて、利用者が指定した切り詰めができるようにするかもしれません。

最初にテーブルを作るときに`min_itemsize`を渡すと、特定の文字列の列の最小の長さを事前に指定できます。`min_itemsize`には、整数か、列名を整数に対応させる辞書を使えます。キーとして`values`を渡すと、すべての*indexables*または*data_columns*にこのmin_itemsizeを設定できます。

`min_itemsize`の辞書を渡すと、渡したすべての列が自動的に*data_columns*として作られます。

:::note

`data_columns`を何も渡していない場合、`min_itemsize`は、渡された文字列の長さの最大値になります。

:::

@@250@@

<Anchor id="nan-rep" />

**nan_rep**

文字列の列では、欠損値を番兵の文字列としてシリアル化します。デフォルトでは、この番兵は、列のどの値とも衝突しないように選ばれるので、文字どおりの`"nan"`と実際の欠損値の両方が往復できます。

@@251@@

代わりに`nan_rep`を渡すと、ディスク上の表現を固定できます。たとえば、ファイルを読み込むほかのプログラムがそれを認識できるようにする場合です。その場合、渡した`nan_rep`と等しい値は欠損値として読み戻されるので、データに含まれることのない値を選んでください。

@@252@@

### 性能 {#performance}

- `tables`形式は、`fixed`のストアに比べて、書き込みの性能が低下します。利点は、追記/削除と、（場合によっては非常に大量のデータの）検索ができることです。書き込みの時間は、通常のストアに比べて一般に長くなります。検索の時間は、特にインデックスを付けた軸では、かなり短くなることがあります。
- `append`に`chunksize=<int>`を渡すと、書き込みのチャンクサイズを指定できます（デフォルトは50000）。これにより、書き込みのときのメモリの使用量が大幅に減ります。
- 最初の`append`に`expectedrows=<int>`を渡すと、`PyTables`が想定する行の総数を設定できます。これにより、読み書きの性能が最適化されます。
- 重複する行をテーブルに書き込めますが、選択のときに取り除かれます（最後の項目が選択されるので、テーブルはmajorとminorの組について重複がありません）。
- （固有の型として保存されるのではなく）PyTablesがpickle化する型を保存しようとすると、`PerformanceWarning`が出ます。詳しい情報といくつかの解決方法は、[こちら](https://stackoverflow.com/questions/14355151/how-to-make-pandas-hdfstore-put-operation-faster/14370190#14370190)を参照してください。

## Feather {#feather}

Featherは、データフレームのための、バイナリの列指向のシリアル化を提供します。データフレームの読み書きを効率的にし、データ分析言語の間でデータを簡単に共有できるように設計されています。

Featherは、DataFrameを忠実にシリアル化および逆シリアル化するように設計されていて、カテゴリカルやタイムゾーン付きの日時などの拡張dtypeを含む、pandasのすべてのdtypeに対応しています。

いくつかの注意点があります。

- この形式は、`DataFrame`の`Index`や`MultiIndex`を書き込みません。デフォルトでないものを指定すると、エラーが送出されます。インデックスを保存するには`.reset_index()`を、無視するには`.reset_index(drop=True)`を使えます。
- 重複する列名と、文字列でない列名には対応していません。
- object dtypeの列の、実際のPythonオブジェクトには対応していません。シリアル化しようとすると、わかりやすいエラーメッセージが出ます。

[完全なドキュメント](https://github.com/wesm/feather)を参照してください。

@@253@@

featherファイルに書き込む。

@@254@@

featherファイルから読み込む。

@@255@@

## Parquet {#parquet}

[Apache Parquet](https://parquet.apache.org/)は、データフレームのための、分割されたバイナリの列指向のシリアル化を提供します。データフレームの読み書きを効率的にし、データ分析言語の間でデータを簡単に共有できるように設計されています。Parquetは、よい読み込みの性能を保ちながら、ファイルサイズをできるだけ小さくするために、さまざまな圧縮の手法を使えます。

Parquetは、`DataFrame`を忠実にシリアル化および逆シリアル化するように設計されていて、タイムゾーン付きの日時などの拡張dtypeを含む、pandasのすべてのdtypeに対応しています。

いくつかの注意点があります。

- 重複する列名と、文字列でない列名には対応していません。
- DataFrameのインデックスは、デフォルトでない範囲のインデックスの場合、別の列として書き込まれます。この追加の列は、それを想定していないpandas以外の利用側で問題になることがあります。`index`引数を使うと、インデックスを含めるか省くかを強制できます。
- インデックスのレベルの名前を指定する場合は、文字列でなければなりません。
- `pyarrow`エンジンでは、文字列でない型のカテゴリカルdtypeをparquetにシリアル化できますが、逆シリアル化すると、その基本のdtypeになります。
- `pyarrow`エンジンは、`Period` dtypeと`Interval` dtypeに対応しています。`fastparquet`は、これらに対応していません。
- 対応していない型には、実際のPythonオブジェクトの型があります。シリアル化しようとすると、わかりやすいエラーメッセージが出ます。
- `pyarrow`エンジンは、NULL許容の整数や文字列のデータ型などの拡張データ型を保ちます（これは外部の拡張型でも動作しますが、拡張型が必要なプロトコルを実装している必要があります。[拡張型のドキュメント](doc:development/extending.html#extending-extension-arrow)を参照してください）。
- `pyarrow`エンジンでは、parquet形式の`version="1.0"`で書き込んだ`uint32`のデータは`int64`として保存されるので、往復すると元に戻りません。デフォルトの形式のバージョン（`"2.4"`以上）では、`uint32`が保たれます（[#37327](https://github.com/pandas-dev/pandas/issues/37327)）。

シリアル化に使う`engine`を指定できます。`pyarrow`、`fastparquet`、`auto`のどれかです。エンジンを指定しない場合は、`pd.options.io.parquet.engine`オプションが調べられます。これも`auto`の場合は、`pyarrow`がインストールされていればそれが使われ、なければ`fastparquet`が使われます。

[pyarrow](https://arrow.apache.org/docs/python/)と[fastparquet](https://fastparquet.readthedocs.io/en/latest/)のドキュメントを参照してください。

:::note

これらのエンジンはとてもよく似ていて、ほとんどの場合、ほぼ同じparquet形式のファイルを読み書きするはずです。これらのライブラリは、内部の依存関係が異なります（`fastparquet`は`numba`を使い、`pyarrow`はcのライブラリを使います）。

:::

@@256@@

parquetファイルに書き込む。

@@257@@

parquetファイルから読み込む。

@@258@@

`dtype_backend`引数を設定すると、結果のDataFrameに使われるデフォルトのdtypeを制御できます。

@@259@@

:::note

これは、`fastparquet`では対応していないことに注意してください。

:::

parquetファイルの特定の列だけを読み込む。

@@260@@

### インデックスの扱い {#handling-indexes}

`DataFrame`をparquetにシリアル化すると、出力ファイルに、暗黙のインデックスが1つ以上の列として含まれることがあります。たとえば、次のコードを考えます。

@@261@@

このコードは、*3つ*の列を持つparquetファイルを作ります（`pyarrow`エンジンでは`a`、`b`、`__index_level_0__`、`fastparquet`エンジンでは`index`、`a`、`b`）。この場合のインデックスが、デフォルトの範囲のインデックスではないためです。一般に、インデックスはファイルに書き込まれる*ことも、書き込まれないこともあります*（デフォルトの動作は、[pyarrowのpreserve_indexキーワード](https://arrow.apache.org/docs/python/pandas.html#handling-pandas-indexes)か、[fastparquetのwrite_indexキーワード](https://fastparquet.readthedocs.io/en/latest/api.html#fastparquet.write)で確認してください）。

この予期しない追加の列のため、Amazon Redshiftのような一部のデータベースは、その列が対象のテーブルにないという理由で、ファイルを拒否します。

書き込むときにデータフレームのインデックスを省きたい場合は、[[DataFrame.to_parquet()|to_parquet()]]に`index=False`を渡します。

@@262@@

これにより、期待どおりの2つの列`a`と`b`だけを持つparquetファイルが作られます。`DataFrame`に独自のインデックスがある場合、このファイルを`DataFrame`に読み込んでも、インデックスは戻りません。

`index=True`を渡すと、内部のエンジンのデフォルトの動作がそうでない場合でも、*必ず*インデックスが書き込まれます。

### Parquetファイルの分割 {#partitioning-parquet-files}

Parquetは、1つ以上の列の値に基づくデータの分割に対応しています。

@@263@@

`path`は、データを保存する親ディレクトリを指定します。`partition_cols`は、データセットを分割する列の名前です。列は、指定した順に分割に使われます。分割は、分割の列の重複しない値によって決まります。上の例では、次のような、分割されたデータセットが作られます。

@@264@@

## Iceberg {#iceberg}

:::note[バージョン3.0.0で追加]

この機能は、バージョン3.0.0で追加されました。

:::

Apache Icebergは、大規模な分析用のテーブルのための、高性能なオープンソースの形式です。Icebergを使うと、ビッグデータにSQLのテーブルを使えるとともに、異なるエンジンが同じテーブルを同時に安全に扱えます。

Icebergは、述語のプッシュダウンと列の絞り込みに対応しています。pandasの利用者は、[[read_iceberg()]]関数の`row_filter`引数と`selected_fields`引数を通じて、これらを使えます。これは、大きなテーブルから、メモリに収まる一部をpandasの`DataFrame`として取り出すのに便利です。

内部では、pandasは[PyIceberg](https://py.iceberg.apache.org/)を使ってIcebergを検索します。

`my_catalog`カタログで定義したIcebergのテーブル`my_table`から、すべてのデータを読み込む簡単な例を示します。

@@265@@

カタログは、通常はホームディレクトリにある`.pyiceberg.yaml`ファイルで定義しなければなりません。`catalog_properties`引数を使うと、カタログの定義のプロパティを変えられます。

@@266@@

`catalog_name`を指定せずに、`catalog_properties`でカタログを完全に指定することもできます。

@@267@@

列の一部だけを持つ`DataFrame`を作るには、次のようにします。

@@268@@

ほかの列は読み込まれないので、関数の実行が速くなります。また、ほかの列のデータは`DataFrame`の内部のメモリに読み込まれないので、メモリも節約できます。

行の一部だけを取得するには、`limit`引数を使います。

@@269@@

これは、テーブルに少なくともこの数の行があるとすると、100行の`DataFrame`を作ります。

条件に基づいて行の一部を取得するには、`row_filter`引数を使います。

@@270@@

スナップショットIDを`snapshot_id`引数に指定すると、特定のスナップショットを読み込むこともできます。

`DataFrame`をIcebergに保存するには、[[DataFrame.to_iceberg()]]メソッドを使います。

@@271@@

カタログの指定は、[[read_iceberg()]]と同じように、`catalog_name`引数と`catalog_properties`引数でできます。

テーブルの場所は、`location`引数で指定できます。

@@272@@

`snapshot_properties`引数に辞書を渡すと、テーブルのスナップショットにプロパティを追加できます。

Icebergの形式について詳しくは、[Apache Icebergの公式ページ](https://iceberg.apache.org/)を参照してください。

## ORC {#orc}

[parquet](#parquet)形式と同じように、[ORC形式](https://orc.apache.org/)は、データフレームのための、バイナリの列指向のシリアル化です。データフレームの読み込みを効率的にするように設計されています。pandasには、ORC形式の読み込みと書き込みの両方の関数、[[read_orc()]]と[[DataFrame.to_orc()]]があります。これには[pyarrow](https://arrow.apache.org/docs/python/)ライブラリが必要です。

:::warning

- pyarrowで起こるいくつかの問題のため、condaを使ってpyarrowをインストールすることを*強く勧めます*。
- [[read_orc()]]と[[DataFrame.to_orc()]]は、まだWindowsに対応していません。有効な環境は、[省略可能な依存パッケージのインストール](doc:getting_started/install.html#install-warn-orc)を参照してください。
- 対応するdtypeについては、[Arrowが対応するORCの機能](https://arrow.apache.org/docs/cpp/orc.html#data-types)を参照してください。
- 現在、データフレームをORCファイルに変換すると、日時の列のタイムゾーンは保たれません。

:::

@@273@@

orcファイルに書き込む。

@@274@@

orcファイルから読み込む。

@@275@@

orcファイルの特定の列だけを読み込む。

@@276@@

## SQLの検索 {#sql-queries}

`pandas.io.sql`モジュールは、データの取得を簡単にし、DB固有のAPIへの依存を減らすための、検索のラッパーを集めたものです。

利用できる場合は、まず[Apache Arrow ADBC](https://arrow.apache.org/adbc/current/index.html)のドライバーを選ぶとよいでしょう。これらのドライバーは、性能、NULLの扱い、型の検出の点で最もよいはずです。

:::note[バージョン2.2.0で追加]

ADBCドライバーへのネイティブな対応が追加されました。

:::

ADBCドライバーの完全な一覧と開発の状況は、[ADBC Driver Implementation Status](https://arrow.apache.org/adbc/current/driver/status.html)のドキュメントを参照してください。

ADBCドライバーが使えない場合や、機能が足りない場合は、データベースのドライバーのライブラリとともに、SQLAlchemyをインストールしてください。このようなドライバーの例には、PostgreSQL用の[psycopg2](https://www.psycopg.org/)や、MySQL用の[pymysql](https://github.com/PyMySQL/PyMySQL)があります。[SQLite](https://docs.python.org/ja/3/library/sqlite3.html)用のものは、デフォルトでPythonの標準ライブラリに含まれています。各SQLの方言が対応するドライバーの概要は、[SQLAlchemyのドキュメント](https://docs.sqlalchemy.org/en/latest/dialects/index.html)にあります。

SQLAlchemyがインストールされていない場合は、SQLAlchemyのエンジン、接続、URI文字列の代わりに、[`sqlite3.Connection`](https://docs.python.org/ja/3/library/sqlite3.html#sqlite3.Connection)を使えます。

高度な使い方については、[クックブックの例](doc:user_guide/cookbook.html#cookbook-sql)も参照してください。

主な関数は次のとおりです。

| 関数 | 説明 |
| --- | --- |
| [[read_sql_table()]] | SQLデータベースのテーブルをDataFrameに読み込む |
| [[read_sql_query()]] | SQLの検索をDataFrameに読み込む |
| [[read_sql()]] | SQLの検索またはデータベースのテーブルをDataFrameに読み込む |
| [[DataFrame.to_sql()]] | DataFrameに保存されたレコードをSQLデータベースに書き込む |

:::note

[[read_sql()]]関数は、[[read_sql_table()]]と[[read_sql_query()]]の便利なラッパーで（後方互換性のためでもあります）、与えられた入力（データベースのテーブル名またはsqlの検索）に応じて、特定の関数に処理を任せます。テーブル名に特殊文字が含まれていても、引用符で囲む必要はありません。

:::

次の例では、[SQlite](https://www.sqlite.org/index.html)のSQLデータベースエンジンを使います。データが「メモリ」に保存される、一時的なSQLiteデータベースを使えます。

ADBCドライバーを使って接続するには、パッケージマネージャーを使って`adbc_driver_sqlite`をインストールします。インストールすると、ADBCドライバーが提供するDBAPIのインターフェースを使って、データベースに接続できます。

@@277@@

SQLAlchemyで接続するには、`create_engine()`関数を使って、データベースのURIからエンジンオブジェクトを作ります。エンジンは、接続するデータベースごとに1回だけ作れば十分です。`create_engine()`とURIの書式について詳しくは、下の例とSQLAlchemyの[ドキュメント](https://docs.sqlalchemy.org/en/latest/core/engines.html)を参照してください。

@@278@@

自分で接続を管理したい場合は、代わりに接続を渡せます。下の例では、Pythonのコンテキストマネージャーを使ってデータベースへの接続を開きます。ブロックが完了すると、接続は自動的に閉じられます。データベースの接続がどのように扱われるかの説明は、[SQLAlchemyのドキュメント](https://docs.sqlalchemy.org/en/latest/core/connections.html#basic-usage)を参照してください。

@@279@@

:::warning

データベースへの接続を開いた場合は、それを閉じる責任もあります。接続を開いたままにすると、データベースがロックされたり、ほかの不具合が起こったりする副作用の可能性があります。

:::

### DataFrameの書き込み {#writing-dataframes}

次のデータが`DataFrame`の`data`にあるとすると、[[DataFrame.to_sql()|to_sql()]]を使ってデータベースに挿入できます。

| id | Date | Col_1 | Col_2 | Col_3 |
| --- | --- | --- | --- | --- |
| 26 | 2012-10-18 | X | 25.7 | True |
| 42 | 2012-10-19 | Y | -12.4 | False |
| 63 | 2012-10-20 | Z | 5.73 | True |

@@280@@

データベースによっては、大きなDataFrameを書き込むと、パケットサイズの制限を超えてエラーになることがあります。これは、`to_sql`を呼び出すときに`chunksize`引数を設定すると避けられます。たとえば、次のコードは、`data`を一度に1000行ずつデータベースに書き込みます。

@@281@@

#### SQLのデータ型 {#sql-data-types}

SQLデータベースの間で、一貫したデータ型の管理を保証するのは困難です。すべてのSQLデータベースが同じ型を備えているわけではなく、備えている場合でも、ある型の実装が、型の保存のされ方に微妙な影響を与える形で異なることがあります。

データベースの型を保つ可能性を最も高くするには、使える場合はADBCドライバーを使うことを勧めます。Arrowの型システムには、これまでのpandas/NumPyの型システムよりもデータベースの型に近い、幅広い型があります。例として、さまざまなデータベースとpandasのバックエンドで使える型の（すべてではない）一覧を示します。

| numpy/pandas | arrow | postgres | sqlite |
| --- | --- | --- | --- |
| int16/Int16 | int16 | SMALLINT | INTEGER |
| int32/Int32 | int32 | INTEGER | INTEGER |
| int64/Int64 | int64 | BIGINT | INTEGER |
| float32 | float32 | REAL | REAL |
| float64 | float64 | DOUBLE PRECISION | REAL |
| object | string | TEXT | TEXT |
| bool | `bool_` | BOOLEAN |  |
| datetime64[ns] | timestamp(us) | TIMESTAMP |  |
| datetime64[ns,tz] | timestamp(us,tz) | TIMESTAMPTZ |  |
|  | date32 | DATE |  |
|  | month_day_nano_interval | INTERVAL |  |
|  | binary | BINARY | BLOB |
|  | decimal128 | DECIMAL（注1） |  |
|  | list | ARRAY（注1） |  |
|  | struct | COMPOSITE TYPE（注1） |  |

注1：執筆の時点では実装されていませんが、理論的には可能です。

DataFrameのライフサイクルを通じて、データベースの型をできるだけ保ちたい場合は、[[read_sql()]]の`dtype_backend="pyarrow"`引数を活用することを勧めます。

@@282@@

これにより、データが従来のpandas/NumPyの型システムに変換されるのを防げます。この型システムでは、SQLの型が往復できない形に変換されることがよくあります。

ADBCドライバーが使えない場合、[[DataFrame.to_sql()|to_sql()]]は、データのdtypeに基づいて、データを適切なSQLのデータ型に対応させようとします。`object` dtypeの列がある場合、pandasはデータ型を推測しようとします。

`dtype`引数を使って任意の列のSQLの型を指定すると、いつでもデフォルトの型を上書きできます。この引数には、列名をSQLAlchemyの型（sqlite3の代替モードでは文字列）に対応させる辞書を指定します。たとえば、文字列の列に、デフォルトの`Text`型の代わりに、sqlalchemyの`String`型を使うように指定します。

@@283@@

:::note

データベースの種類によってtimedeltaへの対応が限られているため、`timedelta64`型の列は、ナノ秒の整数値としてデータベースに書き込まれ、警告が出ます。唯一の例外は、ADBCのPostgreSQLドライバーを使う場合で、この場合、timedeltaは`INTERVAL`としてデータベースに書き込まれます。

:::

:::note

`category` dtypeの列は、`np.asarray(categorical)`で得られるような密な表現に変換されます（たとえば、文字列のカテゴリでは文字列の配列になります）。そのため、データベースのテーブルを読み戻しても、カテゴリカルには**なりません**。

:::

### 日時のデータ型 {#datetime-data-types}

ADBCまたはSQLAlchemyを使うと、[[DataFrame.to_sql()|to_sql()]]は、タイムゾーンなしの日時のデータも、タイムゾーン付きの日時のデータも書き込めます。ただし、データベースに保存される結果のデータは、最終的には、使うデータベースシステムが日時のデータに対応するデータ型によって決まります。

次の表は、一般的ないくつかのデータベースが日時のデータに対応するデータ型を示します。ほかのデータベースの方言では、日時のデータのデータ型が異なることがあります。

| データベース | SQLの日時の型 | タイムゾーンへの対応 |
| --- | --- | --- |
| SQLite | `TEXT` | なし |
| MySQL | `TIMESTAMP`または`DATETIME` | なし |
| PostgreSQL | `TIMESTAMP`または`TIMESTAMP WITH TIME ZONE` | あり |

タイムゾーンに対応していないデータベースにタイムゾーン付きのデータを書き込むと、データは、そのタイムゾーンの現地時刻の、タイムゾーンなしのタイムスタンプとして書き込まれます。

[[read_sql_table()]]も、タイムゾーン付きまたはタイムゾーンなしの日時のデータを読み込めます。`TIMESTAMP WITH TIME ZONE`型を読み込むとき、pandasはデータをUTCに変換します。

:::note

Microsoft SQL Serverとpyodbcで、`fast_executemany=True`を指定して[[DataFrame.to_sql()|to_sql()]]を使う場合、ローカル一時テーブル（名前が`#`で始まるテーブル）に書き込むと、日時の精度が失われることがあります。このコードの経路では、引数を配列としてバインドし、一時テーブルの列の型の推測をODBCドライバーに頼っていますが、一時テーブルではそれができないためです。デフォルトの（行ごとの）挿入の経路には影響しません。

SQL Serverの一時テーブルで日時の精度を保つには、接続文字列に`UseFMTONLY=Yes`を追加してください。

@@284@@

または、ローカル一時テーブル（`#table_name`）の代わりに、グローバル一時テーブル（`##table_name`）を使ってください。詳しくは、[pyodbcのドキュメント](https://github.com/mkleehammer/pyodbc/wiki/Tips-and-Tricks-by-Database-Platform#using-fast_executemany-with-a-temporary-table)を参照してください。

:::

#### 挿入の方法 {#insertion-method}

`method`引数は、使うSQLの挿入の句を制御します。使える値は次のとおりです。

- `None`：標準のSQLの`INSERT`句を使います（1行に1つ）。
- `'multi'`：1つの`INSERT`句で複数の値を渡します。これは、すべてのバックエンドが対応しているわけではない、*特別な*SQL構文を使います。通常、*Presto*や*Redshift*のような分析用のデータベースでは性能がよくなりますが、従来のSQLのバックエンドでは、テーブルに多くの列が含まれる場合に性能が悪くなります。詳しくは、SQLAlchemyの[ドキュメント](https://docs.sqlalchemy.org/en/latest/core/dml.html#sqlalchemy.sql.expression.Insert.values.params.*args)を参照してください。
- `(pd_table, conn, keys, data_iter)`というシグネチャの呼び出し可能オブジェクト：特定のバックエンドの方言の機能に基づいて、より性能のよい挿入の方法を実装するために使えます。

PostgreSQLの[COPY句](https://www.postgresql.org/docs/current/sql-copy.html)を使った呼び出し可能オブジェクトの例：

@@285@@

### テーブルの読み込み {#reading-tables}

[[read_sql_table()]]は、テーブル名と、必要に応じて読み込む列の一部を指定すると、データベースのテーブルを読み込みます。

:::note

[[read_sql_table()]]を使うには、省略可能な依存パッケージのADBCドライバーかSQLAlchemyが**必ず**インストールされていなければなりません。

:::

@@286@@

:::note

ADBCドライバーは、データベースの型を直接arrowの型に対応させます。ほかのドライバーでは、pandasは、物理的なデータベースのスキーマでデータ型を調べるのではなく、検索の出力から列のdtypeを推測することに注意してください。たとえば、`userid`がテーブルの整数の列だとします。直感的には、`select userid ...`は整数値のseriesを返し、`select cast(userid as text) ...`はobject値（str）のseriesを返します。したがって、検索の出力が空の場合、結果のすべての列は（最も一般的なので）object値として返ります。検索が空の結果を生成することがあると予想される場合は、dtypeの整合性を保証するために、後で明示的に型を変換するとよいでしょう。

:::

列の名前を`DataFrame`のインデックスとして指定することも、読み込む列の一部を指定することもできます。

@@287@@

列を日付として解析するように明示的に強制することもできます。

@@288@@

必要なら、書式文字列か、[[to_datetime()|pandas.to_datetime()]]に渡す引数の辞書を明示的に指定できます。

@@289@@

`pandas.io.sql.has_table()`を使うと、テーブルがあるかどうかを調べられます。

### スキーマへの対応 {#schema-support}

[[read_sql_table()]]関数と[[DataFrame.to_sql()|to_sql()]]関数の`schema`キーワードを使うと、異なるスキーマの読み書きができます。ただし、これはデータベースの種類によることに注意してください（sqliteにはスキーマがありません）。例を示します。

@@290@@

### SQLによる検索 {#querying-1}

[[read_sql_query()]]関数では、生のSQLを使って検索できます。この場合、データベースに合ったSQLの種類を使わなければなりません。SQLAlchemyを使う場合は、データベースに依存しない、SQLAlchemyの式言語の構成要素も渡せます。

@@291@@

もちろん、もっと「複雑な」検索も指定できます。

@@292@@

[[read_sql_query()]]関数は、`chunksize`引数に対応しています。これを指定すると、検索の結果のチャンクのイテレーターが返ります。

@@293@@

@@294@@

:::note

`chunksize`が制御するのは、pandasが一度に`DataFrame`に変換する行の数だけです。それだけでは、通常、最大のメモリ使用量は減りません。ほとんどのデータベースドライバーは、最初のチャンクを作る前に、結果の全体をクライアントのメモリに取得します。実際に結果をストリーミングするには、サーバー側のカーソルが必要です。SQLAlchemyでは、`stream_results`実行オプションで要求します（psycopg2やpymysqlなどのドライバーが対応しています。サーバー側のカーソルに対応していないドライバーは、これを無視します）。

@@295@@

:::

### エンジンの接続の例 {#engine-connection-examples}

SQLAlchemyで接続するには、`create_engine()`関数を使って、データベースのURIからエンジンオブジェクトを作ります。エンジンは、接続するデータベースごとに1回だけ作れば十分です。

@@296@@

詳しくは、SQLAlchemyの[ドキュメント](https://docs.sqlalchemy.org/en/latest/core/engines.html)の例を参照してください。

### 高度なSQLAlchemyの検索 {#advanced-sqlalchemy-queries}

SQLAlchemyの構成要素を使って、検索を記述できます。

`sqlalchemy.text()`を使うと、バックエンドに依存しない方法で、検索の引数を指定できます。

@@297@@

データベースのSQLAlchemyの記述がある場合は、SQLAlchemyの式を使って、whereの条件を表せます。

@@298@@

`sqlalchemy.bindparam()`を使うと、SQLAlchemyの式を、[[read_sql()]]に渡した引数と組み合わせられます。

@@299@@

### sqliteによる代替 {#sqlite-fallback}

SQLAlchemyを使わずに、sqliteを使うこともできます。このモードでは、[Python DB-API](https://www.python.org/dev/peps/pep-0249/)に従うPythonのデータベースアダプターが必要です。

次のように接続を作れます。

@@300@@

それから、次の検索を実行します。

@@301@@

## Google BigQuery {#google-bigquery}

`pandas-gbq`パッケージは、Google BigQueryを読み書きする機能を提供します。

完全なドキュメントは、[こちら](https://pandas-gbq.readthedocs.io/en/latest/)にあります。

## STATA形式 {#stata-format}

### stata形式への書き込み {#writing-to-stata-format}

[[DataFrame.to_stata()]]メソッドは、DataFrameを.dtaファイルに書き込みます。このファイルの形式のバージョンは、常に115（Stata 12）です。

@@302@@

*Stata*のデータファイルは、対応するデータ型が限られています。`.dta`ファイルに保存できるのは、244文字以下の文字列、`int8`、`int16`、`int32`、`float32`、`float64`だけです。さらに、*Stata*は、特定の値を欠損データを表すために予約しています。特定のデータ型についてStataで許される範囲の外にある、欠損でない値を書き出すと、変数の型は1つ大きいサイズに変わります。たとえば、Stataでは`int8`の値は-127から100の間に制限されているので、100より大きい値を持つ変数は`int16`に変換されます。浮動小数点数のデータ型の`nan`の値は、基本の欠損データ型（*Stata*の`.`）として保存されます。

:::note

整数のデータ型では、欠損データの値を書き出せません。

:::

*Stata*の書き込み機能は、`int64`、`bool`、`uint8`、`uint16`、`uint32`などのほかのデータ型を、データを表せる最も小さい対応する型に変換して、適切に処理します。たとえば、`uint8`型のデータは、すべての値が100（*Stata*での欠損でない`int8`のデータの上限）より小さければ`int8`に変換され、値がこの範囲の外にあれば、変数は`int16`に変換されます。

:::warning

`int64`の値が2\*\*53より大きい場合、`int64`から`float64`への変換で精度が失われることがあります。

:::

:::warning

`StataWriter`と[[DataFrame.to_stata()]]は、最大244文字の固定幅の文字列だけに対応しています。これは、バージョン115のdtaファイル形式による制限です。244文字より長い文字列を含む*Stata*のdtaファイルを書き込もうとすると、`ValueError`が送出されます。

:::

### Stata形式からの読み込み {#reading-from-stata-format}

トップレベルの関数`read_stata`は、dtaファイルを読み込み、`DataFrame`か、ファイルを少しずつ読み込むために使える`pandas.api.typing.StataReader`を返します。

@@303@@

`chunksize`を指定すると、一度に`chunksize`行をファイルから読み込むために使える`pandas.api.typing.StataReader`のインスタンスが得られます。`StataReader`オブジェクトは、イテレーターとして使えます。

@@304@@

もっと細かく制御するには、`iterator=True`を使い、`read()`を呼び出すたびに`chunksize`を指定します。

@@305@@

現在、`index`は列として取得されます。

`convert_categoricals`引数は、値ラベルを読み込み、それを使って`Categorical`変数を作るかどうかを示します。値ラベルは、`value_labels`関数でも取得できます。この関数を使うには、先に`read()`を呼び出す必要があります。

`convert_missing`引数は、Stataの欠損値の表現を保つかどうかを示します。`False`（デフォルト）の場合、欠損値は`np.nan`で表されます。`True`の場合、欠損値は`StataMissingValue`オブジェクトで表され、欠損値を含む列は`object`データ型になります。

:::note

[[read_stata()]]と`StataReader`は、.dta形式の113-115（Stata 10-12）、117（Stata 13）、118（Stata 14）に対応しています。

:::

:::note

`preserve_dtypes=False`を設定すると、pandasの標準のデータ型に変換されます。すべての整数型は`int64`に、浮動小数点数のデータは`float64`になります。デフォルトでは、読み込むときにStataのデータ型が保たれます。

:::

:::note

（`iterator=True`か`chunksize`を使うときに）[[read_stata()]]が作ったものでも、手動でインスタンス化したものでも、すべての`StataReader`オブジェクトは、コンテキストマネージャーとして（たとえば`with`文で）使わなければなりません。`close()`メソッドはありますが、その使用には対応していません。これは公開APIの一部ではなく、将来、警告なしに削除されます。

:::

#### カテゴリカルデータ {#categorical-data-1}

`Categorical`のデータは、値ラベル付きのデータとして*Stata*のデータファイルに書き出せます。書き出されるデータは、内部のカテゴリのコードを整数のデータ値とし、カテゴリを値ラベルとしたものです。*Stata*には、`Categorical`に明示的に相当するものがなく、変数に順序があるか*どうか*の情報は、書き出すときに失われます。

:::warning

*Stata*は文字列の値ラベルだけに対応しているので、データを書き出すときに、カテゴリに対して`str`が呼び出されます。文字列でないカテゴリを持つ`Categorical`変数を書き出すと警告が出ます。また、カテゴリの`str`表現に重複があると、情報が失われる可能性があります。

:::

同じように、キーワード引数`convert_categoricals`（デフォルトは`True`）を使うと、ラベル付きのデータを*Stata*のデータファイルから`Categorical`変数として読み込めます。キーワード引数`order_categoricals`（デフォルトは`True`）は、読み込んだ`Categorical`変数を順序ありにするかどうかを決めます。

:::note

カテゴリカルデータを読み込むとき、*Stata*のデータファイルの変数の値は保たれません。`Categorical`変数は、常に`-1`から`n-1`（`n`はカテゴリの数）の間の整数のデータ型を使うためです。*Stata*のデータファイルの元の値が必要な場合は、`convert_categoricals=False`を設定すると読み込めます。この場合、元のデータが読み込まれます（変数のラベルは読み込まれません）。*Stata*の元のデータ値と、読み込んだカテゴリカル変数のカテゴリのコードの間には簡単な対応があるので、元の値を読み込んだカテゴリカルデータと対応させられます。欠損値にはコード`-1`が割り当てられ、元の値の最も小さいものには`0`、2番目に小さいものには`1`、というように続き、最も大きいものにはコード`n-1`が割り当てられます。

:::

:::note

*Stata*は、部分的にラベルの付いたseriesに対応しています。これらのseriesでは、データ値のすべてではなく、一部に値ラベルが付いています。部分的にラベルの付いたseriesを読み込むと、ラベルのある値には文字列のカテゴリ、ラベルのない値には数値のカテゴリを持つ`Categorical`になります。

:::

## SAS形式 {#sas-formats}

トップレベルの関数[[read_sas()]]は、SAS XPORT（.xpt）とSAS7BDAT（.sas7bdat）形式のファイルを読み込めます（書き込みはできません）。

SASファイルに含まれる値の型は、ASCIIテキストと浮動小数点数の値（通常は8バイトですが、切り詰められることもあります）の2つだけです。xportファイルでは、整数、日付、カテゴリカルへの自動の型変換はありません。SAS7BDATファイルでは、書式のコードによって、日付の変数を自動的に日付に変換できることがあります。デフォルトでは、ファイル全体が読み込まれ、`DataFrame`として返ります。

ファイルを少しずつ読み込むためのreaderオブジェクト（`XportReader`または`SAS7BDATReader`）を得るには、`chunksize`を指定するか、`iterator=True`を使います。readerオブジェクトには、ファイルとその変数についての追加の情報を含む属性もあります。

`encoding`を指定しない限り、テキストは生のバイトとして返ります。`encoding="infer"`を渡すと、ファイルのヘッダーに記録されたエンコーディングを使ってデコードします。将来のバージョンでは、これがデフォルトになります。

SAS7BDATファイルを読み込む：

@@306@@

イテレーターを取得し、XPORTファイルを一度に100,000行ずつ読み込む：

@@307@@

xportファイル形式の[仕様](https://support.sas.com/content/dam/SAS/support/en/technical-papers/record-layout-of-a-sas-version-5-or-6-data-set-in-sas-transport-xport-format.pdf)は、SASのウェブサイトで入手できます。

SAS7BDAT形式の公式のドキュメントはありません。

## SPSS形式 {#spss-formats}

トップレベルの関数[[read_spss()]]は、SPSSのSAV（.sav）とZSAV（.zsav）形式のファイルを読み込めます（書き込みはできません）。

SPSSファイルには列名が含まれています。デフォルトでは、ファイル全体が読み込まれ、カテゴリカルの列は`pd.Categorical`に変換され、すべての列を持つ`DataFrame`が返ります。

列の一部を取得するには、`usecols`引数を指定します。カテゴリカルの列を`pd.Categorical`に変換しないようにするには、`convert_categoricals=False`を指定します。

SPSSファイルを読み込む：

@@308@@

SPSSファイルから`usecols`に含まれる列の一部を取り出し、カテゴリカルの列を`pd.Categorical`に変換しないようにする：

@@309@@

SAVとZSAVのファイル形式について詳しくは、[こちら](https://www.ibm.com/docs/en/spss-statistics/22.0.0)を参照してください。

## そのほかのファイル形式 {#other-file-formats}

pandas自体が対応しているのは、表形式のデータモデルにきれいに対応する、限られたファイル形式の入出力だけです。ほかのファイル形式をpandasとの間で読み書きするには、より広いコミュニティによる次のパッケージを勧めます。

### netCDF {#netcdf}

[xarray](https://xarray.pydata.org/en/stable/)は、多次元のデータセットを扱うための、pandasの`DataFrame`に着想を得たデータ構造を提供します。netCDFファイル形式と、pandasとの間の簡単な変換に重点を置いています。

## 性能についての考慮事項 {#performance-considerations}

これは、pandas 0.24.2を使った、さまざまなIOメソッドの非公式な比較です。時間は機械によって異なり、小さな差は無視してください。

@@310@@

下では、次のテスト関数を使って、いくつかのIOメソッドの性能を比較します。

@@311@@

書き込みでは、速度の上位3つの関数は、`test_feather_write`、`test_hdf_fixed_write`、`test_hdf_fixed_write_compress`です。

@@312@@

読み込みでは、速度の上位3つの関数は、`test_feather_read`、`test_pickle_read`、`test_hdf_fixed_read`です。

@@313@@

`test.pkl.compress`、`test.parquet`、`test.feather`のファイルは、ディスク上の使用量（バイト）が最も少なくなりました。

@@314@@
