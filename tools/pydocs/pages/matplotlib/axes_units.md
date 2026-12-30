# 日付と文字列の描画

Matplotlibの描画メソッドの最も基本的な使い方は、座標を数値のNumPy配列として渡すことです。たとえば、`plot(x, y)`は、`x`と`y`が浮動小数点数（または整数）のNumPy配列であれば動作します。[numpy.asarray](https://numpy.org/doc/stable/reference/generated/numpy.asarray.html)が`x`と`y`を浮動小数点数の配列に変換できる場合も、描画メソッドは動作します。たとえば、`x`はPythonのリストでもかまいません。

Matplotlibは、データ型に対応する「単位コンバーター」があれば、ほかのデータ型も変換できます。Matplotlibには、日付用と文字列のリスト用の2つのコンバーターが組み込まれています。ほかの下流のライブラリには、それぞれのデータ型を扱うための独自のコンバーターがあります。

Matplotlibにコンバーターを追加する方法は、[[matplotlib.units]]で説明しています。ここでは、組み込みの日付と文字列のコンバーターを簡単に紹介します。

## 日付の変換 {#date-conversion}

`x`や`y`が[datetime](https://docs.python.org/ja/3/library/datetime.html)のリストか[numpy.datetime64](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.datetime64)の配列の場合、Matplotlibの組み込みのコンバーターがdatetimeを浮動小数点数に変換し、日付に適した目盛りロケーターとフォーマッターを軸に追加します。[[matplotlib.dates]]を参照してください。

次の例では、x軸に、[numpy.datetime64](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.datetime64)を浮動小数点数に変換するコンバーター、月の初めに目盛りを置くロケーター、目盛りに適切なラベルを付けるフォーマッターが設定されます。

@@1@@

x軸に浮動小数点数をプロットしようとすると、コンバーターの「エポック」からの日数の単位でプロットされることに注意してください。この場合のエポックは1970-01-01です（[Matplotlibの日付の形式](ref:date-format)を参照）。そのため、値0をプロットすると、目盛りは1970-01-01から始まります。（ロケーターも、1か月ごとではなく2年ごとの目盛りを選ぶようになります。）

@@2@@

ロケーターとフォーマッターはカスタマイズできます。全一覧は[日付のロケーター](ref:date-locators)と[日付のフォーマッター](ref:date-formatters)を、使用例は[日付の目盛りのロケーターとフォーマッター](ref:date_formatters_locators)を参照してください。ここでは、2か月ごとに目盛りを置き、`"%b"`を使って月の3文字の名前だけを表示します（書式コードについては[strftime](https://docs.python.org/ja/3/library/datetime.html#datetime.datetime.strftime)を参照）。

@@3@@

デフォルトのロケーターは[[~dates.AutoDateLocator]]、デフォルトのフォーマッターは[[~dates.AutoDateFormatter]]です。もっとコンパクトなラベルを付ける「concise」（簡潔な）フォーマッターとロケーターもあり、rcParamsで設定できます。年の初めに、冗長な「Jan」のラベルの代わりに「1980」が使われていることに注目してください。ほかの例は[ConciseDateFormatterによる日付の目盛りの書式化](ref:date_concise_formatter)を参照してください。

@@4@@

軸の範囲は、適切な日付を範囲として渡すか、エポックからの日数という正しい単位で浮動小数点数の値を渡して設定できます。必要なら、この値は[[~dates.date2num]]で取得できます。

@@5@@

## 文字列の変換：カテゴリーのプロット {#string-conversion-categorical-plots}

軸に、数値ではなくカテゴリーのラベルを付けたいことがあります。Matplotlibでは、「カテゴリー」コンバーターを使ってこれを行えます（[[~matplotlib.category]]を参照）。

@@6@@

「カテゴリー」は最初に指定された順序でプロットされ、そのあとに別の順序でプロットしても、元の順序には影響しないことに注意してください。また、新しく加えたものは末尾に追加されます（下の「pear」を参照）。

@@7@@

上のように`plot`を使う場合、プロットの順序はデータの元の順序に対応付けられるので、新しい線は指定した順序で進むことに注意してください。

カテゴリーのコンバーターは、カテゴリーを、ゼロから始まる整数に対応付けます。そのため、浮動小数点数を使って、軸に手動でデータを追加することもできます。対応する「カテゴリー」のない浮動小数点数を渡した場合も、データの点はプロットできますが、目盛りは作られません。次の例では、4.0と2.5の位置にデータをプロットしていますが、これらはカテゴリーではないので、そこに目盛りは追加されません。

@@8@@

カテゴリーの軸の範囲は、カテゴリーを指定するか、浮動小数点数を指定して設定できます。

@@9@@

カテゴリーの軸は、ある種のプロットには便利ですが、本来は浮動小数点数や日付のリストであるデータが文字列のリストとして読み込まれた場合には、混乱のもとになることがあります。これは、カンマ区切り（CSV）ファイルを読み込むときに起こることがあります。カテゴリーのロケーターとフォーマッターは、すべての文字列の値に目盛りを置き、それぞれにラベルを付けます。

@@10@@

これが望ましくない場合は、プロットする前にデータを浮動小数点数に変換してください。

@@11@@

## 軸のコンバーター、フォーマッター、ロケーターを調べる {#determine-converter-formatter-and-locator-on-an-axis}

Matplotlibが入力データの変換に何を使っているかを調べられると、便利なことがあります。軸の`converter`プロパティを問い合わせれば分かります。フォーマッターとロケーターも、[[~axis.Axis.get_major_locator]]と[[~axis.Axis.get_major_formatter]]を使って問い合わせられます。

デフォルトでは、コンバーターは*None*であることに注意してください。

@@12@@

## 「単位」のサポートの詳細 {#more-about-unit-support}

日付とカテゴリーのサポートは、Matplotlibに組み込まれた「単位」のサポートの一部です。これについては、[[matplotlib.units]]と[単位の基本](ref:basic_units)の例で説明しています。

単位のサポートは、描画関数に渡されたデータの型を調べ、リストの中でその型のデータを受け付ける最初のコンバーターに処理を渡すことで動作します。したがって、下の例では、`x`に`datetime`オブジェクトが入っている場合、コンバーターは`_SwitchableDateConverter`になります。文字列が入っている場合は、`StrCategoryConverter`に渡されます。

@@13@@

ロケーターとフォーマッターを備えた独自のコンバーターを提供する下流のライブラリは、いくつもあります。物理単位のサポートは、[astropy](https://www.astropy.org)、[pint](https://pint.readthedocs.io)、[unyt](https://unyt.readthedocs.io)などが提供しています。

[pandas](https://pandas.pydata.org)や[nc-time-axis](https://nc-time-axis.readthedocs.io)（したがって[xarray](https://docs.xarray.dev)も）のような高レベルのライブラリは、datetimeを独自にサポートしています。このサポートは、Matplotlib本来のdatetimeのサポートと互換性がないことがあります。これらのライブラリを使っている場合は、Matplotlibのロケーターとフォーマッターを使うときに注意が必要です。
