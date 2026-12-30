# 構造化配列

## はじめに {#introduction}

構造化配列は、より単純なデータ型を名前付きの[フィールド](doc:glossary.html#term-field)の並びとして組み合わせたデータ型を持つndarrayです。次に例を示します。

@@1@@

ここで`x`は長さ2の1次元配列で、そのデータ型は3つのフィールドを持つ構造体です。フィールドは、1. 長さ10以下の文字列'name'、2. 32ビット整数'age'、3. 32ビット浮動小数点数'weight'です。

`x`の位置1をインデックスで指定すると、構造体が得られます。

@@2@@

フィールド名をインデックスに使うと、構造化配列の個々のフィールドを参照したり変更したりできます。

@@3@@

構造化データ型は、C言語の「構造体」をまねられるように設計されていて、似たメモリレイアウトを持ちます。Cのコードとのやり取りや、バイナリの塊の解釈のような、構造化されたバッファの低レベルの操作を目的としています。そのために、サブ配列、入れ子のデータ型、共用体のような専用の機能を備え、構造体のメモリレイアウトを制御できます。

csvファイルに保存されているような表形式のデータを操作したい場合は、xarray、pandas、DataArrayなど、ほかのpydataプロジェクトのほうが適していることがあります。これらは表形式データの分析のための高レベルのインターフェイスを提供し、その用途によりよく最適化されています。例えば、numpyの構造化配列が持つCの構造体のようなメモリレイアウトは、これらに比べてキャッシュの効率が悪くなることがあります。

## 構造化データ型 {#structured-datatypes}

構造化データ型は、ある長さ（構造体の[itemsize](doc:glossary.html#term-itemsize)）のバイトの並びを、フィールドの集まりとして解釈したものと考えられます。各フィールドは、名前、データ型、構造体の中でのバイトオフセットを持ちます。フィールドのデータ型には、ほかの構造化データ型を含むnumpyの任意のデータ型を使えます。また、指定した形状のndarrayのように振る舞う[サブ配列データ型](doc:glossary.html#term-subarray-data-type)も使えます。フィールドのオフセットは任意で、フィールドが重なっていても構いません。これらのオフセットは通常numpyが自動的に決めますが、指定することもできます。

### 構造化データ型の作成 {#structured-datatype-creation}

構造化データ型は、関数[[dtype|numpy.dtype]]で作成できます。指定の形式は4種類あり、柔軟さと簡潔さが異なります。詳細はリファレンスの[データ型オブジェクト](doc:reference/arrays.dtypes.html#arrays-dtypes-constructing)のページにあり、要約すると次のとおりです。

1. タプルのリスト（フィールドごとに1つのタプル）

   各タプルは`(fieldname, datatype, shape)`の形で、shapeは省略できます。`fieldname`は文字列です（タイトルを使う場合はタプルです。後述の[フィールドのタイトル](#field-titles)を参照）。`datatype`はデータ型に変換できる任意のオブジェクト、`shape`はサブ配列の形状を指定する整数のタプルです。

   @@4@@

   `fieldname`が空文字列`''`の場合、そのフィールドには`f#`の形のデフォルトの名前が付きます。`#`は、左から0始まりで数えたフィールドの整数インデックスです。

   @@5@@

   構造体の中でのフィールドのバイトオフセットと、構造体全体のitemsizeは自動的に決まります。

2. カンマ区切りのdtype指定の文字列

   この短縮記法では、任意の[dtype指定の文字列](doc:reference/arrays.dtypes.html#arrays-dtypes-constructing)を、カンマで区切って1つの文字列に並べられます。itemsizeとフィールドのバイトオフセットは自動的に決まり、フィールド名には`f0`、`f1`などのデフォルトの名前が付きます。

   @@6@@

3. フィールドのパラメーターの配列を持つ辞書

   フィールドのバイトオフセットと構造体のitemsizeを制御できるため、最も柔軟な指定の形式です。

   この辞書には、必須のキー'names'と'formats'の2つと、省略できるキー'offsets'、'itemsize'、'aligned'、'titles'の4つがあります。'names'と'formats'の値は、それぞれフィールド名のリストとdtype指定のリストで、同じ長さにします。省略できる'offsets'の値は、整数のバイトオフセットのリストで、構造体の中の各フィールドに1つずつ指定します。'offsets'を指定しなければ、オフセットは自動的に決まります。省略できる'itemsize'の値は、dtypeの合計サイズをバイト単位で表す整数で、すべてのフィールドが収まる大きさでなければなりません。

   @@7@@

   フィールドが重なるようにオフセットを選ぶこともできますが、その場合、あるフィールドに代入すると、重なっているフィールドのデータを上書きすることがあります。例外として、[numpy.object_](doc:reference/arrays.scalars.html#numpy.object_)型のフィールドは、ほかのフィールドと重ねられません。内部のオブジェクトポインターを上書きし、その後で参照外しをしてしまう恐れがあるためです。

   省略できる'aligned'の値を`True`にすると、[[dtype|numpy.dtype]]のキーワード引数'align'をTrueにしたときと同じように、オフセットの自動計算で整列したオフセットを使います（[バイトオフセットの自動決定とアライメント](#automatic-byte-offsets-and-alignment)を参照）。

   省略できる'titles'の値は、'names'と同じ長さのタイトルのリストにします。後述の[フィールドのタイトル](#field-titles)を参照してください。

4. フィールド名の辞書

   辞書のキーはフィールド名、値は型とオフセットを指定するタプルです。

   @@8@@

   Python 3.6より前のバージョンのPythonでは、辞書が順序を保たなかったため、この形式は推奨されていませんでした。3要素のタプルを使うと、[フィールドのタイトル](#field-titles)を指定できます。後述します。

### 構造化データ型の操作と表示 {#manipulating-and-displaying-structured-datatypes}

構造化データ型のフィールド名のリストは、dtypeオブジェクトの`names`属性で得られます。

@@9@@

個々のフィールドのdtypeは、名前で調べられます。

@@10@@

同じ長さの文字列のシーケンスを`names`属性に代入すると、フィールド名を変更できます。

dtypeオブジェクトには、辞書に似た属性`fields`もあります。キーはフィールド名（と、後述の[フィールドのタイトル](#field-titles)）で、値は各フィールドのdtypeとバイトオフセットを含むタプルです。

@@11@@

構造化されていない配列では、`names`属性も`fields`属性も`None`になります。dtypeが構造化されているかどうかを調べるには、フィールドが0個のdtypeも考慮して、`if dt.names`ではなく`if dt.names is not None`を使うことを推奨します。

構造化データ型の文字列表現は、可能であれば「タプルのリスト」の形式で表示されます。そうでなければ、numpyはより一般的な辞書の形式を使います。

### バイトオフセットの自動決定とアライメント {#automatic-byte-offsets-and-alignment}

numpyは、構造化データ型のフィールドのバイトオフセットと全体のitemsizeを、2つの方法のどちらかで自動的に決めます。どちらを使うかは、[[dtype|numpy.dtype]]のキーワード引数に`align=True`を指定したかどうかで決まります。

デフォルト（`align=False`）では、numpyはフィールドを詰めて配置します。各フィールドは直前のフィールドが終わったバイトオフセットから始まり、フィールドはメモリ上で連続します。

@@12@@

`align=True`を指定すると、numpyは、多くのCコンパイラーがCの構造体にパディングを入れるのと同じ方法でパディングを入れます。整列した構造体は、データ型のサイズが大きくなる代わりに、性能が向上する場合があります。各フィールドのバイトオフセットがそのフィールドのアライメントの倍数になるように、フィールドの間にパディングバイトが挿入されます。単純なデータ型のアライメントは、通常はフィールドのバイト単位のサイズと等しくなります（[[c:PyArray_Descr.alignment]]を参照）。さらに、itemsizeが最大のフィールドのアライメントの倍数になるように、構造体の末尾にもパディングが追加されます。

@@13@@

現代のCコンパイラーのほぼすべてがデフォルトでこの方法のパディングを行いますが、Cの構造体のパディングはCの実装に依存します。そのため、このメモリレイアウトが、Cプログラムの対応する構造体のものと正確に一致することは保証されません。正確に対応させるには、numpy側かC側のどちらかで作業が必要になることがあります。

辞書によるdtype指定で、省略できる`offsets`キーを使ってオフセットを指定した場合、`align=True`を設定すると、各フィールドのオフセットがそのサイズの倍数であることと、itemsizeが最大のフィールドのサイズの倍数であることを検査し、そうでなければ例外を発生させます。

構造化配列のフィールドのオフセットとitemsizeがアライメントの条件を満たしていれば、その配列には`ALIGNED`[[ndarray.flags|フラグ]]が設定されます。

便利な関数[numpy.lib.recfunctions.repack_fields](#recarray-helper-functions)は、整列したdtypeや配列を詰めたものに変換し、その逆の変換もします。引数としてdtypeか構造化ndarrayを取り、パディングバイトを入れるか入れないかを選んでフィールドを詰め直したコピーを返します。

### フィールドのタイトル {#field-titles}

フィールドには、フィールド名に加えて[タイトル](doc:glossary.html#term-title)も付けられます。これは別名で、フィールドの追加の説明やエイリアスとして使われることがあります。タイトルも、フィールド名と同じように配列のインデックスに使えます。

タプルのリストの形式でdtypeを指定するときにタイトルを付けるには、フィールド名を1つの文字列ではなく、2つの文字列のタプルで指定します。それぞれ、フィールドのタイトルとフィールド名になります。次に例を示します。

@@14@@

1つ目の辞書の形式では、前述のように、追加の`'titles'`キーでタイトルを指定できます。2つ目の（推奨されない）辞書の形式では、通常の2要素のタプルの代わりに3要素のタプル`(datatype, offset, title)`を渡すと、タイトルを指定できます。

@@15@@

タイトルを使っている場合、`dtype.fields`の辞書にはタイトルもキーとして含まれます。つまり、タイトルのあるフィールドは、fieldsの辞書に2回現れます。これらのフィールドのタプルの値には、3つ目の要素としてフィールドのタイトルも含まれます。このことと、`names`属性はフィールドの順序を保ちますが`fields`属性は保たないことがあるという理由から、dtypeのフィールドを順に処理するときは、タイトルが含まれないdtypeの`names`属性を使うことを推奨します。次に例を示します。

@@16@@

### 共用体型 {#union-types}

numpyの構造化データ型は、デフォルトでは基底の型が[numpy.void](doc:reference/arrays.scalars.html#numpy.void)になるように実装されています。しかし、[データ型オブジェクト](doc:reference/arrays.dtypes.html#arrays-dtypes-constructing)で説明している`(base_dtype, dtype)`の形のdtype指定を使うと、ほかのnumpyの型を構造化された型として解釈できます。ここで`base_dtype`は使いたい基底のdtypeで、フィールドとフラグは`dtype`からコピーされます。このdtypeは、Cの「共用体」に似ています。

## 構造化配列のインデックス指定と代入 {#indexing-and-assignment-to-structured-arrays}

### 構造化配列へのデータの代入 {#assigning-data-to-a-structured-array}

構造化配列に値を代入するには、Pythonのタプルを使う方法、スカラー値を使う方法、ほかの構造化配列を使う方法があります。

#### Pythonのネイティブの型（タプル）からの代入 {#assignment-from-python-native-types-tuples}

構造化配列に値を代入する最も簡単な方法は、Pythonのタプルを使うことです。代入する各値は、配列のフィールド数と等しい長さのタプルにします。リストや配列にすると、numpyのブロードキャスト規則が適用されるため、使えません。タプルの要素は、配列のフィールドに左から右へ順番に代入されます。

@@17@@

#### スカラーからの代入 {#assignment-from-scalars}

構造化された要素にスカラーを代入すると、すべてのフィールドに代入されます。これは、構造化配列にスカラーを代入したときや、構造化されていない配列を構造化配列に代入したときに起こります。

@@18@@

構造化配列を構造化されていない配列に代入することもできますが、構造化データ型のフィールドが1つだけの場合に限ります。

@@19@@

#### ほかの構造化配列からの代入 {#assignment-from-other-structured-arrays}

2つの構造化配列の間の代入は、代入元の要素をタプルに変換してから代入先の要素に代入したかのように行われます。つまり、フィールド名に関係なく、代入元の配列の1つ目のフィールドが代入先の配列の1つ目のフィールドに、2つ目のフィールドが2つ目のフィールドに、というように代入されます。フィールドの数が異なる構造化配列は、互いに代入できません。代入先の構造体のバイトのうち、どのフィールドにも含まれないものは影響を受けません。

@@20@@

#### サブ配列を含む代入 {#assignment-involving-subarrays}

サブ配列であるフィールドに代入すると、代入する値は、まずサブ配列の形状にブロードキャストされます。

### 構造化配列のインデックス指定 {#indexing-structured-arrays}

#### 個々のフィールドへのアクセス {#accessing-individual-fields}

フィールド名で配列をインデックス指定すると、構造化配列の個々のフィールドを参照したり変更したりできます。

@@21@@

得られる配列は、元の配列へのビューです。同じメモリを共有していて、ビューに書き込むと元の配列が変更されます。

@@22@@

このビューは、インデックス指定したフィールドと同じdtypeとitemsizeを持つため、入れ子の構造体の場合を除き、通常は構造化されていない配列になります。

@@23@@

アクセスしたフィールドがサブ配列の場合、サブ配列の次元が結果の形状の後ろに付け加えられます。

@@24@@

#### 複数のフィールドへのアクセス {#accessing-multiple-fields}

複数フィールドのインデックスを使って、構造化配列のインデックス指定や代入ができます。このインデックスは、フィールド名のリストです。

:::warning[警告]
複数フィールドのインデックスの動作は、NumPy 1.15からNumPy 1.16で変わりました。
:::

複数フィールドのインデックスを指定した結果は、次のように元の配列へのビューになります。

@@25@@

ビューに代入すると、元の配列が変更されます。ビューのフィールドは、インデックスで指定した順に並びます。単一フィールドのインデックス指定とは異なり、ビューのdtypeのitemsizeは元の配列と同じで、フィールドのオフセットも元の配列と同じです。インデックスで指定しなかったフィールドは、単に欠けているだけです。

:::warning[警告]
NumPy 1.15では、複数フィールドのインデックスで配列をインデックス指定すると、上の結果のコピーが返されていました。ただし、フィールドは、[numpy.lib.recfunctions.repack_fields](#recarray-helper-functions)に渡したかのように、メモリ上で詰めて配置されていました。

NumPy 1.16以降の新しい動作では、1.15と比べて、インデックスで指定しなかったフィールドの位置に余分な「パディング」のバイトが入ります。データが「詰められた」レイアウトであることに依存しているコードは、更新が必要です。例えば、次のようなコードは変更が必要です。

@@26@@

このコードはNumPy 1.12から`FutureWarning`を出しており、似たコードは1.7から`FutureWarning`を出しています。

1.16では、この変更に対応しやすくするために、[numpy.lib.recfunctions](#recarray-helper-functions)モジュールに多くの関数が導入されました。それらは、[numpy.lib.recfunctions.repack_fields](#recarray-helper-functions)、[numpy.lib.recfunctions.structured_to_unstructured](#recarray-helper-functions)、[numpy.lib.recfunctions.unstructured_to_structured](#recarray-helper-functions)、[numpy.lib.recfunctions.apply_along_fields](#recarray-helper-functions)、[numpy.lib.recfunctions.assign_fields_by_name](#recarray-helper-functions)、[numpy.lib.recfunctions.require_fields](#recarray-helper-functions)です。

関数[numpy.lib.recfunctions.repack_fields](#recarray-helper-functions)は、構造化配列を詰めたコピーを返すため、以前の動作を再現するためにいつでも使えます。例えば、上のコードは次のように置き換えられます。

@@27@@

さらに、numpyは新しい関数[numpy.lib.recfunctions.structured_to_unstructured](#recarray-helper-functions)も提供しています。これは、上のビューの目的であることが多い、構造化配列から構造化されていない配列への変換を行いたい場合に、より安全で効率的な方法です。ビューとは異なり、パディングを考慮して構造化されていない型に安全に変換でき、多くの場合コピーを避け、必要に応じてデータ型のキャストも行います。次のようなコードは、

@@28@@

次のように置き換えると、より安全になります。

@@29@@
:::

複数フィールドのインデックスで配列に代入すると、元の配列が変更されます。

@@30@@

これは、前述の構造化配列の代入の規則に従います。例えば、適切な複数フィールドのインデックスを使うと、2つのフィールドの値を入れ替えられます。

@@31@@

#### 整数によるインデックス指定で構造化スカラーを得る {#indexing-with-an-integer-to-get-a-structured-scalar}

構造化配列の単一の要素を（整数インデックスで）インデックス指定すると、構造化スカラーが返されます。

@@32@@

ほかのnumpyのスカラーとは異なり、構造化スカラーはミュータブルで、元の配列へのビューのように振る舞います。そのため、スカラーを変更すると元の配列が変更されます。構造化スカラーは、フィールド名による参照と代入にも対応しています。

@@33@@

タプルと同じように、構造化スカラーも整数でインデックス指定できます。

@@34@@

したがって、Pythonのネイティブの整数がnumpyの整数型に相当するのと同じように、タプルは、numpyの構造化された型に相当するPythonのネイティブの型と考えられます。[[ndarray.item|numpy.ndarray.item]]を呼び出すと、構造化スカラーをタプルに変換できます。

@@35@@

### オブジェクトを含む構造化配列のビュー {#viewing-structured-arrays-containing-objects}

[object](https://docs.python.org/ja/3/library/functions.html#object)型のフィールドのオブジェクトポインターが上書きされるのを防ぐため、numpyは現在、オブジェクトを含む構造化配列のビューを許可していません。

### 構造体の比較と昇格 {#structure-comparison-and-promotion}

2つのvoidの構造化配列のdtypeが等しい場合、配列の等価性を調べると、元の配列と同じ次元のブール配列が得られます。対応する構造体のすべてのフィールドが等しい要素は`True`になります。

@@36@@

NumPyは、比較のために個々のフィールドのデータ型を昇格させます。そのため、次の比較も有効です（`'a'`フィールドのdtypeが`'f4'`であることに注意してください）。

@@37@@

2つの構造化配列を比較するには、[[result_type|numpy.result_type]]と[[promote_types|numpy.promote_types]]が返すような共通のdtypeに昇格できなければなりません。そのためには、フィールドの数、フィールド名、フィールドのタイトルが正確に一致している必要があります。フィールド名が一致しないなどの理由で昇格できない場合、NumPyはエラーを発生させます。2つの構造化dtypeの間の昇格は、すべてのフィールドがネイティブのバイト順になる正準的なdtypeを返します。

@@38@@

昇格の結果のdtypeは、詰められていることも保証されます。つまり、すべてのフィールドが連続して並び、不要なパディングは取り除かれます。

@@39@@

結果の表示に`offsets`や`itemsize`がないのは、余分なパディングがないことを示しています。構造化dtypeを`align=True`で作成し、`dtype.isalignedstruct`がtrueになるようにした場合、この性質は保たれます。

@@40@@

複数のdtypeを昇格させる場合、入力のどれかが整列していれば、結果も整列します。

@@41@@

`<`演算子と`>`演算子は、voidの構造化配列を比較すると常に`False`を返します。算術演算とビット演算はサポートしていません。

:::note[バージョン1.23で変更]
NumPy 1.23より前は、共通のdtypeへの昇格に失敗すると、警告が出て`False`が返されていました。また、昇格の制限もはるかに厳しく、上の浮動小数点数と整数が混ざった比較の例は拒否されていました。
:::

## レコード配列 {#record-arrays}

numpyは、省略可能な便利な機能として、ndarrayのサブクラス[[recarray|numpy.recarray]]を提供しています。これを使うと、構造化配列のフィールドに、インデックスだけでなく属性でもアクセスできます。レコード配列は、特別なデータ型[[record|numpy.record]]を使います。このデータ型により、配列から得られる構造化スカラーのフィールドに属性でアクセスできます。`numpy.rec`モジュールは、さまざまなオブジェクトからrecarrayを作成する関数を提供します。構造化配列を作成、操作するためのその他の補助関数は、[numpy.lib.recfunctions](#recarray-helper-functions)にあります。

レコード配列を作成する最も簡単な方法は、[[rec.array|numpy.rec.array]]を使うことです。

@@42@@

[[rec.array|numpy.rec.array]]は、構造化配列を含むさまざまな引数をレコード配列に変換できます。

@@43@@

`numpy.rec`モジュールは、レコード配列を作成するためのその他の便利な関数も数多く提供しています。[レコード配列の作成ルーチン](doc:reference/routines.array-creation.html#routines-array-creation-rec)を参照してください。

適切な[[ndarray.view|view]]を使うと、構造化配列のレコード配列としての表現を得られます。

@@44@@

便利なように、ndarrayを[[recarray|numpy.recarray]]型としてビューにすると、データ型は自動的に[[record|numpy.record]]に変換されます。そのため、ビューのdtypeは省略できます。

@@45@@

通常のndarrayに戻すには、dtypeと型の両方を元に戻す必要があります。次のビューは、recordarrが構造化された型ではなかったという珍しい場合も考慮して、これを行います。

@@46@@

インデックスか属性でアクセスしたレコード配列のフィールドは、そのフィールドが構造化された型であればレコード配列として、そうでなければ通常のndarrayとして返されます。

@@47@@

フィールドがndarrayの属性と同じ名前の場合、ndarrayの属性が優先されます。そのようなフィールドには属性でアクセスできませんが、インデックスでは引き続きアクセスできます。

### recarrayの補助関数 {#recarray-helper-functions}

`numpy.lib.recfunctions`は、構造化配列を作成、操作するためのユーティリティを集めたモジュールです。関数は次のとおりです。

| 関数 | 説明 |
| --- | --- |
| [`append_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.append_fields) | 既存の配列に新しいフィールドを追加します。 |
| [`apply_along_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.apply_along_fields) | 構造化配列のフィールドにわたるリダクションとして、関数`func`を適用します。 |
| [`assign_fields_by_name`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.assign_fields_by_name) | ある構造化配列の値を、フィールド名を使って別の構造化配列に代入します。 |
| [`drop_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.drop_fields) | `drop_names`のフィールドを取り除いた新しい配列を返します。 |
| [`find_duplicates`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.find_duplicates) | 指定したキーに沿って、構造化配列の重複を見つけます。 |
| [`flatten_descr`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.flatten_descr) | 構造化データ型の記述を平坦化します。 |
| [`get_fieldstructure`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.get_fieldstructure) | 各フィールドに、その親フィールドのリストを対応させた辞書を返します。 |
| [`get_names`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.get_names) | 入力のデータ型のフィールド名をタプルで返します。入力のデータ型にフィールドがなければエラーになります。 |
| [`get_names_flat`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.get_names_flat) | 入力のデータ型のフィールド名をタプルで返します。入力のデータ型にフィールドがなければエラーになります。入れ子の構造は、あらかじめ平坦化されます。 |
| [`join_by`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.join_by) | 配列`r1`と`r2`をキー`key`で結合します。 |
| [`merge_arrays`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.merge_arrays) | 配列をフィールドごとにマージします。 |
| [`rec_append_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.rec_append_fields) | 既存の配列に新しいフィールドを追加します。 |
| [`rec_drop_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.rec_drop_fields) | `drop_names`のフィールドを取り除いた新しいnumpy.recarrayを返します。 |
| [`rec_join`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.rec_join) | 配列`r1`と`r2`をキーで結合します。join_byの代わりになる関数で、常にnp.recarrayを返します。 |
| [`recursive_fill_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.recursive_fill_fields) | 入力のフィールドで出力のフィールドを埋めます。入れ子の構造にも対応しています。 |
| [`rename_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.rename_fields) | 柔軟なデータ型のndarrayやrecarrayのフィールド名を変更します。 |
| [`repack_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.repack_fields) | 構造化配列やdtypeのフィールドを、メモリ上で詰め直します。 |
| [`require_fields`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.require_fields) | フィールド名による代入を使って、構造化配列を新しいdtypeにキャストします。 |
| [`stack_arrays`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.stack_arrays) | 配列をフィールドごとに積み重ねます。 |
| [`structured_to_unstructured`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.structured_to_unstructured) | N次元の構造化配列を、(N+1)次元の構造化されていない配列に変換します。 |
| [`unstructured_to_structured`](https://numpy.org/doc/stable/user/basics.rec.html#numpy.lib.recfunctions.unstructured_to_structured) | N次元の構造化されていない配列を、(N-1)次元の構造化配列に変換します。 |

:::note[訳注]
原文のこの節には、各関数の引数と使用例を含むリファレンスが載っています。この訳では関数の一覧だけを示し、詳細は関数名のリンク先（英語）に譲ります。
:::
