# 文字列とバイト列の配列の操作

NumPyは主に数値計算のライブラリですが、文字列やバイト列のNumPy配列を扱えると便利なこともよくあります。最も一般的な用途は次の2つです。

- データファイルから読み込んだ、またはメモリマップしたデータを扱う。データの1つ以上のフィールドが文字列またはバイト文字列で、フィールドの最大長が前もって分かっている場合。名前やラベルのフィールドによく使われる。
- 長さが分からないPythonの文字列の配列に、NumPyのインデックス指定とブロードキャストを使う。すべての値にデータが定義されているとは限らない場合もある。

1つ目の用途のために、NumPyには固定幅のデータ型[numpy.void](doc:reference/arrays.scalars.html#numpy.void)、[numpy.str_](doc:reference/arrays.scalars.html#numpy.str_)、[numpy.bytes_](doc:reference/arrays.scalars.html#numpy.bytes_)があります。2つ目の用途のために、numpyには[numpy.dtypes.StringDType](doc:reference/routines.dtypes.html#numpy.dtypes.StringDType)があります。次に、固定幅と可変幅の文字列の配列を扱う方法と、2つの表現を互いに変換する方法を説明し、NumPyで文字列データを最も効率的に扱うための助言をします。

## 固定幅のデータ型 {#fixed-width-data-types}

NumPy 2.0より前は、NumPyで文字列とバイト文字列を扱うために使える型は、固定幅のデータ型[numpy.str_](doc:reference/arrays.scalars.html#numpy.str_)、[numpy.bytes_](doc:reference/arrays.scalars.html#numpy.bytes_)、[numpy.void](doc:reference/arrays.scalars.html#numpy.void)だけでした。そのため、これらは、それぞれ文字列とバイト文字列のデフォルトのdtypeとして使われます。

@@1@@

ここで検出されたデータ型は`'<U5'`、つまり最大長が5 Unicodeコードポイントの、リトルエンディアンのUnicode文字列データです。

バイト文字列でも同様です。

@@2@@

これは1バイトのエンコーディングなので、バイト順は`'|'`（該当なし）で、検出されたデータ型は最大5文字のバイト文字列です。

[numpy.void](doc:reference/arrays.scalars.html#numpy.void)を使ってバイト文字列を表すこともできます。

@@3@@

これは、バイト文字列ではうまく表せず、8ビット整数の集まりと考えたほうがよいバイトストリームを扱う場合に、最も役立ちます。

## 可変幅の文字列 {#variable-width-strings}

:::note[バージョン2.0で追加]

この機能はバージョン2.0で追加されました。

:::

:::note

[numpy.dtypes.StringDType](doc:reference/routines.dtypes.html#numpy.dtypes.StringDType)は、NumPyに新しく追加されたものです。柔軟なユーザー定義データ型に対するNumPyの新しいサポートを使って実装されており、本番のワークフローでは、古くからあるNumPyのデータ型ほど広くテストされていません。

:::

現実の文字列データの長さは、予測できないことがよくあります。このような場合に固定幅の文字列を使うのは不便です。すべてのデータを切り詰めずに格納するには、配列を作る前に、配列に格納したい最も長い文字列の長さを知っておく必要があるからです。

このような状況をサポートするために、NumPyには[numpy.dtypes.StringDType](doc:reference/routines.dtypes.html#numpy.dtypes.StringDType)があります。これは、可変幅の文字列データを、UTF-8エンコーディングでNumPy配列に格納します。

@@4@@

固定幅の文字列とは異なり、`StringDType`は、配列の要素の最大長をパラメータとしないことに注意してください。どんなに長い文字列や短い文字列でも、短い文字列を埋めるためのバイトを確保することなく、同じ配列に入れられます。

また、固定幅の文字列やNumPyのほかのほとんどのデータ型とは異なり、`StringDType`は、文字列データを`ndarray`の「メイン」のデータバッファには格納しないことにも注意してください。代わりに、配列のバッファは、文字列データがメモリのどこに格納されているかについてのメタデータを格納するために使われます。この違いのため、配列のバッファに文字列データが入っていると想定しているコードは正しく動作せず、`StringDType`をサポートするように更新する必要があります。

### 欠損データのサポート {#missing-data-support}

文字列のデータセットは完全ではないことが多く、値が欠損していることを示す特別なラベルが必要です。空の配列を埋めるために空の文字列が使われることを除けば、デフォルトの`StringDType`には、欠損値に対する特別なサポートはありません。

@@5@@

必要に応じて、初期化子のキーワード引数に`na_object`を渡すと、欠損値をサポートする`StringDType`のインスタンスを作れます。

@@6@@

`na_object`には、任意のPythonオブジェクトを使えます。よく使われるのは、[numpy.nan](doc:reference/constants.html#numpy.nan)、`float('nan')`、`None`、欠損データを表すために特に用意された`pandas.NA`のようなオブジェクト、`"__placeholder__"`のような（うまくいけば）ほかと重ならない文字列です。

NumPyは、NaNのような番兵と文字列の番兵を特別に扱います。

#### NaNのような欠損データの番兵 {#nan-like-missing-data-sentinels}

NaNのような番兵は、算術演算の結果として自分自身を返します。これには、Pythonの浮動小数点数の`nan`と、pandasの欠損データの番兵`pd.NA`が含まれます。NaNのような番兵は、文字列の演算でもこの動作を引き継ぎます。つまり、たとえば、ほかの文字列との足し算の結果は番兵になります。

@@7@@

浮動小数点数の配列の`nan`の動作にならって、NaNのような番兵は、ソートすると配列の末尾に置かれます。

@@8@@

#### 文字列の欠損データの番兵 {#string-missing-data-sentinels}

文字列の欠損データの値は、`str`または`str`のサブタイプのインスタンスです。このような配列を文字列の演算やキャストに渡すと、「欠損」した項目は、文字列の番兵が示す値を持つかのように扱われます。比較演算でも同様に、欠損した項目には番兵の値がそのまま使われます。

#### ほかの番兵 {#other-sentinels}

`None`などのほかのオブジェクトも、欠損データの番兵としてサポートされています。このような番兵を使う配列に欠損データがあると、文字列の演算はエラーを送出します。

@@9@@

### 文字列でないものの変換 {#coercing-non-strings}

デフォルトでは、文字列でないデータは文字列に変換されます。

@@10@@

この動作が望ましくない場合は、初期化子で`coerce=False`に設定すると、文字列への変換を無効にしたDTypeのインスタンスを作れます。

@@11@@

これにより、NumPyが配列を作るためにデータを処理するときに、同時に厳密なデータの検証も行えます。`coerce=True`に設定すると、文字列への変換を許すデフォルトの動作に戻ります。

### 固定幅の文字列との相互のキャスト {#casting-to-and-from-fixed-width-strings}

`StringDType`は、[numpy.str_](doc:reference/arrays.scalars.html#numpy.str_)、[numpy.bytes_](doc:reference/arrays.scalars.html#numpy.bytes_)、[numpy.void](doc:reference/arrays.scalars.html#numpy.void)との往復のキャストをサポートしています。固定幅の文字列へのキャストは、文字列をndarrayにメモリマップする必要がある場合や、文字列の最大長が分かっている列指向のデータ形式の読み書きに固定幅の文字列が必要な場合に、最も役立ちます。

どの場合でも、固定幅の文字列にキャストするには、許容する文字列の最大長を指定する必要があります。

@@12@@

[numpy.bytes_](doc:reference/arrays.scalars.html#numpy.bytes_)へのキャストは、ASCII文字だけからなることが分かっている文字列データで最も役立ちます。この範囲外の文字は、UTF-8エンコーディングでは1バイトで表せず、拒否されるためです。

有効なUnicode文字列はどれも[numpy.str_](doc:reference/arrays.scalars.html#numpy.str_)にキャストできます。ただし、[numpy.str_](doc:reference/arrays.scalars.html#numpy.str_)はすべての文字に32ビットのUCS4エンコーディングを使うため、よりメモリ効率の良いエンコーディングでうまく表せる現実のテキストデータでは、メモリを無駄にすることがよくあります。

さらに、有効なUnicode文字列はどれも[numpy.void](doc:reference/arrays.scalars.html#numpy.void)にキャストでき、UTF-8のバイト列を出力の配列に直接格納できます。

@@13@@

UTF-8のバイトストリームのバイト単位の大きさは、文字列の文字数と同じとは限りません。そのため、文字列のUTF-8のバイト列に十分な領域が出力の配列にあるよう、注意しなければなりません。
