# 時系列と日付の機能

pandasには、あらゆる分野の時系列データを扱うための、幅広い機能があります。pandasは、NumPyの`datetime64`と`timedelta64` dtypeを使って、`scikits.timeseries`などのほかのPythonライブラリの多くの機能をまとめるとともに、時系列データを操作するための新しい機能を数多く作り出しました。

たとえば、pandasでは次のことができます。

さまざまな情報源と形式の時系列の情報を解析する。

@@1@@

固定の頻度の日付と時間の範囲の並びを生成する。

@@2@@

日時をタイムゾーンの情報とともに操作、変換する。

@@3@@

時系列を特定の頻度にリサンプリング、変換する。

@@4@@

絶対的または相対的な時間の増分で、日付と時刻を演算する。

@@5@@

pandasには、上の作業やそのほかの作業を行うための、比較的コンパクトで自己完結したツール群があります。

## 概要 {#overview}

pandasは、時間に関係する4つの一般的な概念を扱います。

1. 日時：タイムゾーンに対応した、特定の日付と時刻。標準ライブラリの`datetime.datetime`に似ている。
2. 時間差：絶対的な時間の長さ。標準ライブラリの`datetime.timedelta`に似ている。
3. 時間の範囲：ある時点と、それに関連付けられた頻度で定義される時間の範囲。
4. 日付オフセット：暦の計算に従う、相対的な時間の長さ。`dateutil`パッケージの`dateutil.relativedelta.relativedelta`に似ている。

| 概念 | スカラーのクラス | 配列のクラス | pandasのデータ型 | 主な作成方法 |
| --- | --- | --- | --- | --- |
| 日時 | `Timestamp` | `DatetimeIndex` | `datetime64[us]`または`datetime64[us, tz]` | `to_datetime`または`date_range` |
| 時間差 | `Timedelta` | `TimedeltaIndex` | `timedelta64[us]` | `to_timedelta`または`timedelta_range` |
| 時間の範囲 | `Period` | `PeriodIndex` | `period[freq]` | `Period`または`period_range` |
| 日付オフセット | `DateOffset` | `None` | `None` | `DateOffset` |

日時と時間差のデフォルトの分解能はマイクロ秒（「us」）ですが、秒（「s」）、ミリ秒（「ms」）、ナノ秒（「ns」）にも対応しています。分解能は、[[Series.dt.as_unit()|as_unit()]]で変えられます。算術演算では、オペランドの分解能が保たれます。[Timedeltaの算術演算](doc:user_guide/timedeltas.html#timedeltas-unit-preserving-arithmetic)を参照してください。

時系列データでは、時間の要素に基づいて操作できるように、時間の成分を[[Series]]や[[DataFrame]]のインデックスで表すのが慣例です。

@@6@@

ただし、[[Series]]と[[DataFrame]]では、時間の成分をデータそのものとして直接扱うこともできます。

@@7@@

[[Series]]と[[DataFrame]]のコンストラクターに`datetime`、`timedelta`、`Period`のデータを渡すと、これらのための拡張データ型と機能を使えます。ただし、`DateOffset`のデータは`object`のデータとして保存されます。

@@8@@

最後に、pandasは、日時、時間差、時間の範囲のnullを`NaT`で表します。これは、日付のような値の欠損やnullを表すのに便利で、浮動小数点数のデータでの`np.nan`と似た動作をします。

@@9@@

## タイムスタンプと時間の範囲 {#timestamps-vs-time-spans}

タイムスタンプの付いたデータは、値を時点に関連付ける、最も基本的な種類の時系列データです。pandasのオブジェクトでは、時点を使うことを意味します。

@@10@@

しかし、多くの場合、変化を表す変数などは、時間の範囲に関連付けるほうが自然です。`Period`が表す範囲は、明示的に指定することも、日時の文字列の形式から推測することもできます。

例を示します。

@@11@@

[[Timestamp]]と[[Period]]は、インデックスとして使えます。`Timestamp`のリストと`Period`のリストは、それぞれ自動的に[[DatetimeIndex]]と[[PeriodIndex]]に変換されます。

@@12@@

pandasでは、両方の表現を扱い、互いに変換できます。pandasの内部では、タイムスタンプは`Timestamp`のインスタンスで、タイムスタンプの並びは`DatetimeIndex`のインスタンスで表されます。規則的な時間の範囲については、スカラーの値に`Period`オブジェクトを、範囲の並びに`PeriodIndex`を使います。

## タイムスタンプへの変換 {#converting-to-timestamps}

文字列、エポック、またはそれらが混ざった、日付のようなオブジェクトの[[Series]]やリストのようなオブジェクトを変換するには、`to_datetime`関数を使います。`Series`を渡すと（同じインデックスを持つ）`Series`が返り、リストのようなものは`DatetimeIndex`に変換されます。

@@13@@

日が先に来る（つまりヨーロッパ式の）日付を使う場合は、`dayfirst`フラグを渡せます。

@@14@@

:::warning

上の例のとおり、`dayfirst`は厳密ではありません。日が先に来るものとして日付を解析できない場合は、`dayfirst`が`False`であるかのように解析され、警告も出ます。

:::

`to_datetime`に1つの文字列を渡すと、1つの`Timestamp`が返ります。`Timestamp`も文字列の入力を受け付けますが、`dayfirst`や`format`のような文字列の解析のオプションは受け付けません。これらが必要な場合は、`to_datetime`を使ってください。

@@15@@

`DatetimeIndex`コンストラクターを直接使うこともできます。

@@16@@

文字列「infer」を渡すと、作成時に推測された頻度を、インデックスの頻度に設定できます。

@@17@@

ほとんどの場合、（[[to_datetime()]]、[[DatetimeIndex]]、[[Timestamp]]のどれかで）文字列を日時に解析すると、単位がマイクロ秒（「us」）のオブジェクトになります。この規則の例外は、文字列がナノ秒の精度を持つ場合で、結果の単位は「ns」になります。

@@18@@

:::note[バージョン3.0.0で変更]

以前は、[[to_datetime()]]と[[DatetimeIndex]]は、常に文字列を「ns」の単位に解析していました。pandas 2.xの間は、[[Timestamp]]は、入力文字列の細かさによって「s」、「ms」、「us」、「ns」のどれかになっていました。

:::

### format引数の指定 {#providing-a-format-argument}

必須の日時の文字列に加えて、`format`引数を渡すと、決まった解析方法を指定できます。これにより、変換がかなり速くなる可能性もあります。

@@19@@

`format`オプションを指定するときに使える選択肢について詳しくは、Pythonの[datetimeのドキュメント](https://docs.python.org/ja/3/library/datetime.html#strftime-and-strptime-behavior)を参照してください。

### DataFrameの複数の列から日時を組み立てる {#assembling-datetime-from-multiple-dataframe-columns}

整数や文字列の列を持つ`DataFrame`を渡して、`Timestamp`の`Series`を組み立てることもできます。

@@20@@

組み立てるのに必要な列だけを渡せます。

@@21@@

`pd.to_datetime`は、列名の中から、日時の成分の標準的な名称を探します。次のものです。

- 必須：`year`、`month`、`day`
- 省略可能：`hour`、`minute`、`second`、`millisecond`、`microsecond`、`nanosecond`

### 無効なデータ {#invalid-data}

デフォルトの動作`errors='raise'`では、解析できない場合にエラーが送出されます。

@@22@@

`errors='coerce'`を渡すと、解析できないデータが`NaT`（非時刻）に変換されます。

@@23@@

### エポックのタイムスタンプ {#epoch-timestamps}

pandasは、整数または浮動小数点数のエポック時刻を、`Timestamp`と`DatetimeIndex`に変換できます。`unit`を指定しない場合、デフォルトの単位はナノ秒です。ただし、エポックは別の`unit`で保存されていることも多く、その単位を指定できます。これらは、`origin`引数で指定した開始点から計算されます。

@@24@@

:::note

`unit`引数では、[上](#providing-a-format-argument)で説明した`format`引数と同じ文字列は使いません。使える単位は、[[to_datetime()|pandas.to_datetime()]]のドキュメントに載っています。

:::

`tz`引数を指定して、エポックのタイムスタンプから[[Timestamp]]や[[DatetimeIndex]]を作ると、ValueErrorが送出されます。別のタイムゾーンの現地時刻でのエポックがある場合は、エポックをタイムゾーンなしのタイムスタンプとして読み込んでから、適切なタイムゾーンにローカライズできます。

@@25@@

:::note

エポック時刻は、最も近いナノ秒に丸められます。

:::

:::warning

浮動小数点数のエポック時刻を変換すると、不正確で予期しない結果になることがあります。[Pythonの浮動小数点数](https://docs.python.org/ja/3/tutorial/floatingpoint.html#tut-fp-issues)の精度は、10進数でおよそ15桁です。浮動小数点数から高精度の`Timestamp`に変換するときの丸めは避けられません。正確な精度を得る唯一の方法は、固定幅の型（たとえばint64）を使うことです。

@@26@@

:::

:::info[関連項目]

[`origin`引数の使用](#using-the-origin-parameter)

:::

### タイムスタンプからエポックへの変換 {#from-timestamps-to-epoch}

上の操作を逆にする、つまり`Timestamp`から「unix」エポックに変換するには、次のようにします。

@@27@@

エポック（UTCの1970年1月1日の午前0時）を引き、次に「単位」（1秒）で切り捨て除算をします。

@@28@@

:::note

この変換に[[Timestamp.timestamp()]]が使われているのを見ることもあるかもしれません。上のように明示的に引き算する方法をおすすめします。タイムゾーンなしの値をUTCとして扱うことがはっきりするからです。[[Timestamp.timestamp()]]は、タイムゾーンなしの`Timestamp`をUTCとして扱います。これは、タイムゾーンなしの値を現地時刻と解釈する、標準ライブラリの`datetime.datetime.timestamp`とは一致*しません*。

:::

この変換を行うもう1つの一般的な方法は、整数のdtypeに直接変換することです。得られる整数は、datetime64 dtypeの単位、つまり分解能によって変わることに注意してください。

@@29@@

### `origin`引数の使用 {#using-the-origin-parameter}

`origin`引数を使うと、`DatetimeIndex`を作るときの別の開始点を指定できます。たとえば、開始日として1960-01-01を使うには、次のようにします。

@@30@@

デフォルトは`origin='unix'`で、`1970-01-01 00:00:00`になります。一般に「unixエポック」やPOSIX時刻と呼ばれるものです。

@@31@@

## タイムスタンプの範囲の生成 {#generating-ranges-of-timestamps}

タイムスタンプのインデックスを生成するには、`DatetimeIndex`か`Index`のコンストラクターを使い、日時オブジェクトのリストを渡します。

@@32@@

実際には、多数のタイムスタンプを持つ非常に長いインデックスが必要になることが多いため、この方法はとても面倒です。規則的な頻度のタイムスタンプが必要なら、[[date_range()]]関数と[[bdate_range()]]関数を使って`DatetimeIndex`を作れます。`date_range`のデフォルトの頻度は**暦日**で、`bdate_range`のデフォルトは**営業日**です。

@@33@@

`date_range`や`bdate_range`などの便利な関数では、さまざまな[頻度の別名](#offset-aliases)を利用できます。

@@34@@

`date_range`と`bdate_range`を使うと、`start`、`end`、`periods`、`freq`などの引数をさまざまに組み合わせて、日付の範囲を簡単に生成できます。開始日と終了日は厳密に両端を含むので、指定した日付の外の日付は生成されません。

@@35@@

`start`、`end`、`periods`を指定すると、`start`から`end`まで（両端を含む）の等間隔の日付の範囲が生成されます。結果の`DatetimeIndex`の要素数は`periods`になります。

@@36@@

### 独自の頻度の範囲 {#custom-frequency-ranges}

`bdate_range`は、`weekmask`引数と`holidays`引数を使って、独自の頻度の日付の範囲も生成できます。これらの引数は、独自の頻度の文字列を渡した場合にだけ使われます。

@@37@@

:::info[関連項目]

[独自の営業日](#custom-business-days)

:::

## タイムスタンプの制限 {#timestamp-limitations}

[[Timestamp]]は64ビット整数で時刻を表すので、表せる範囲は、選んだ分解能（`unit`）によって決まります。デフォルトのナノ秒の分解能では、範囲はおよそ584年に制限されます。秒のような粗い分解能では、範囲はおよそ`+/- 2.9e11`年に広がります。

クラスの属性[[Timestamp.min]]、[[Timestamp.max]]、[[Timestamp.resolution]]は、デフォルトでナノ秒の場合の制限を示します。

@@38@@

[[Timestamp]]の*インスタンス*では、同じ属性が、そのインスタンスの分解能の限界と刻み幅を示します。

@@39@@

[[Timestamp]]を作ると、入力を表すのに十分な広さの分解能が自動的に選ばれます。そのため、ナノ秒の範囲の外の値（`"3000-06-10"`など）は、[[errors.OutOfBoundsDatetime|OutOfBoundsDatetime]]を送出せず、より粗い単位を使って解析されます。

@@40@@

異なる分解能は、[[Timestamp.as_unit()]]で互いに変換できます。

:::info[関連項目]

[範囲外の期間の表現](#representing-out-of-bounds-spans)

:::

## インデックス操作 {#indexing}

`DatetimeIndex`の主な用途の1つは、pandasのオブジェクトのインデックスにすることです。`DatetimeIndex`クラスには、時系列に関する多くの最適化が含まれています。

- さまざまなオフセットの広い範囲の日付が、内部であらかじめ計算され、キャッシュされる。これにより、以降の日付の範囲の生成が非常に速くなる（スライスを取り出すだけで済む）。
- pandasのオブジェクトの`shift`メソッドを使って、高速にずらせる。
- 頻度が同じで重なりのある`DatetimeIndex`オブジェクトの和集合を、非常に高速に求められる（高速なデータの位置合わせに重要）。
- `year`や`month`などのプロパティで、日付のフィールドにすばやくアクセスできる。
- `snap`のような規則化の関数と、非常に高速な`asof`のロジックがある。

`DatetimeIndex`オブジェクトには、通常の`Index`オブジェクトの基本的な機能がすべてあるほか、頻度を簡単に処理するための、時系列に特化した高度なメソッドが数多くあります。

:::info[関連項目]

[再インデックスのメソッド](doc:user_guide/basics.html#basics-reindexing)

:::

:::note

pandasは、日付のインデックスがソートされていることを強制しませんが、日付がソートされていない場合、これらのメソッドの一部は、予期しない動作や正しくない動作をすることがあります。

:::

`DatetimeIndex`は通常のインデックスのように使え、選択やスライスなどの賢い機能をすべて備えています。

@@41@@

### 文字列の一部によるインデックス操作 {#partial-string-indexing}

日付や、タイムスタンプとして解析できる文字列を、インデックスの引数として渡せます。

@@42@@

長い時系列にアクセスしやすくするために、年、または年と月を文字列で渡すこともできます。

@@43@@

この種類のスライスは、`DatetimeIndex`を持つ`DataFrame`でも動作します。文字列の一部による選択はラベルによるスライスの一種なので、端点は**含まれます**。含まれる日付に一致する時刻も含まれます。

:::note

1つの文字列とgetitemで`DataFrame`の行を選択する方法（例：`frame[dtstring]`）は、使えなくなりました。代わりに`.loc`を使ってください（例：`frame.loc[dtstring]`）。

:::

@@44@@

次の例は、月の最初の時刻から始まり、月の最後の日付と時刻まで含みます。

@@45@@

次の例は、**最終日のすべての時刻を含む**終了時刻を指定します。

@@46@@

次の例は、**正確な**終了時刻を指定します（上とは同じではありません）。

@@47@@

次の例では、終点がインデックスの一部なので、終点を含めて終わります。

@@48@@

`DatetimeIndex`の文字列の一部によるインデックス操作は、`MultiIndex`を持つ`DataFrame`でも動作します。

@@49@@

文字列によるスライスでは、UTCオフセットも考慮されます。

@@50@@

### スライスと完全一致 {#slice-vs-exact-match}

インデックスの引数として使う同じ文字列でも、インデックスの分解能によって、スライスとして扱われることも、完全一致として扱われることもあります。文字列がインデックスより粗い場合はスライスとして、そうでない場合は完全一致として扱われます。

分解能が分のインデックスを持つ`Series`オブジェクトを考えてみましょう。

@@51@@

分より粗いタイムスタンプの文字列では、`Series`オブジェクトが得られます。

@@52@@

分解能が分の（またはそれより細かい）タイムスタンプの文字列では、代わりにスカラーが得られます。つまり、スライスには変換されません。

@@53@@

インデックスの分解能が秒の場合、分の精度のタイムスタンプでは`Series`が得られます。

@@54@@

タイムスタンプの文字列がスライスとして扱われる場合は、`DataFrame`でも`.loc[]`でインデックス操作に使えます。

@@55@@

:::note

[上で述べた](#partial-string-indexing)ように、`[]`と1つの文字列で`DataFrame`の行を選択する方法は、使えなくなりました。代わりに`.loc`を使ってください。

@@56@@

:::

`DatetimeIndex`の分解能は、日より粗くできないことにも注意してください。

@@57@@

### 正確なインデックス操作 {#exact-indexing}

前の節で説明したように、`DatetimeIndex`で文字列の一部を使うインデックス操作は、期間の「精度」、つまりインデックスの分解能に対して区間がどれだけ細かく指定されているかによって変わります。それに対して、`Timestamp`や`datetime`オブジェクトは正確な意味を持つので、それらを使うインデックス操作は正確です。これらも、*両方の端点を含む*という意味論に従います。

これらの`Timestamp`と`datetime`オブジェクトは、明示的に指定していなくても、正確な`hours, minutes, seconds`を持ちます（値は`0`です）。

@@58@@

デフォルトを使わない場合は次のとおりです。

@@59@@

### 端点を含まないスライス {#non-inclusive-slicing}

上の節で述べたように、`DatetimeIndex`でのラベルによるスライスは、**両方の端点を含みます**。これは、終点が除かれるPythonの標準的なシーケンスのスライスとは異なります。

開区間や半開区間を使ってデータを選択する必要がある場合（たとえば`start < t < end`や`start <= t < end`）は、ブール値によるインデックス操作を使えます。

@@60@@

`"2000-01-02"`と`"2000-01-04"`の間の（両方の端点を除く）すべての要素を選択します。

@@61@@

半開区間の（左を含み、右を除く）要素を選択します。

@@62@@

ブール値によるインデックス操作の効率が良くない大きな時系列では、[[Index.get_slice_bound()|get_slice_bound()]]を`.iloc`と組み合わせて、ソートされたインデックスで端点を含まないスライスを行えます。

@@63@@

ここで、`side="right"`は`"2000-01-02"`の直後の位置を返し、`side="left"`は`"2000-01-04"`そのものの位置を返します。`.iloc`はPythonの標準的な半開区間のスライスを使うので、結果では両方の端点が除かれます。

### 時刻の選択 {#selecting-a-time-of-day}

[文字列の一部によるインデックス操作](#partial-string-indexing)と同じように、[[DataFrame.at_time()|at_time()]]メソッドと[[DataFrame.between_time()|between_time()]]メソッドはオブジェクトのインデックスに作用し、日付に関係なく、1日の中の時刻で行を選択します。[[DataFrame.at_time()|at_time()]]は、特定の時刻のすべてのタイムスタンプを選択します。

@@64@@

[[DataFrame.between_time()|between_time()]]は、時刻が2つの時刻の間にある行を選択します。デフォルトでは両方の端点を含みます。`inclusive`引数で、それぞれの端点を含むかどうかを制御できます。

@@65@@

どちらのメソッドも、`datetime.time`オブジェクトも受け付けます。

@@66@@

### 切り詰めとファンシーインデックス {#truncating-fancy-indexing}

スライスに似た、便利な関数[[DataFrame.truncate()|truncate()]]があります。部分的に一致する日付をすべて返すスライスとは違って、`truncate`は、`DatetimeIndex`で指定されていない日付の成分の値を0とみなすことに注意してください。

@@67@@

`DatetimeIndex`の頻度の規則性を崩すような複雑なファンシーインデックスでも、頻度は失われますが、結果は`DatetimeIndex`になります。

@@68@@

## 時刻と日付の成分 {#time-date-components}

`Timestamp`や、`DatetimeIndex`のようなタイムスタンプの集まりから、時刻と日付のいくつかのプロパティにアクセスできます。

| プロパティ | 説明 |
| --- | --- |
| year | 日時の年 |
| month | 日時の月 |
| day | 日時の日 |
| hour | 日時の時 |
| minute | 日時の分 |
| second | 日時の秒 |
| microsecond | 日時のマイクロ秒 |
| nanosecond | 日時のナノ秒 |
| date | datetime.dateを返す（タイムゾーンの情報を含まない） |
| time | datetime.timeを返す（タイムゾーンの情報を含まない） |
| timetz | タイムゾーンの情報を持つ現地時刻のdatetime.timeを返す |
| dayofyear | 年の初めから数えた日の番号 |
| day_of_year | 年の初めから数えた日の番号 |
| dayofweek | 曜日の番号（月曜日=0、日曜日=6） |
| day_of_week | 曜日の番号（月曜日=0、日曜日=6） |
| weekday | 曜日の番号（月曜日=0、日曜日=6） |
| quarter | 日付の四半期（1〜3月=1、4〜6月=2など） |
| days_in_month | 日時の月の日数 |
| is_month_start | （頻度で定義される）月の最初の日かどうか |
| is_month_end | （頻度で定義される）月の最後の日かどうか |
| is_quarter_start | （頻度で定義される）四半期の最初の日かどうか |
| is_quarter_end | （頻度で定義される）四半期の最後の日かどうか |
| is_year_start | （頻度で定義される）年の最初の日かどうか |
| is_year_end | （頻度で定義される）年の最後の日かどうか |
| is_leap_year | 日付がうるう年に属するかどうか |

:::note

`DatetimeIndex.isocalendar().week`を使うと、年の中の週の情報にアクセスできます。

:::

さらに、日時のような値を持つ`Series`では、[.dtアクセサー](doc:user_guide/basics.html#basics-dt-accessors)の節で詳しく説明しているように、`.dt`アクセサーでこれらのプロパティにアクセスできます。

ISO 8601規格のISO年の、年、週、日の成分も取得できます。

@@69@@

## DateOffsetオブジェクト {#dateoffset-objects}

これまでの例では、頻度の文字列（例：`'D'`）を使って、次のものを定義する頻度を指定していました。

- [[date_range()]]を使うときの、[[DatetimeIndex]]の日時の間隔
- [[Period]]や[[PeriodIndex]]の頻度

これらの頻度の文字列は、[[tseries.offsets.DateOffset|DateOffset]]オブジェクトとそのサブクラスに対応します。[[tseries.offsets.DateOffset|DateOffset]]は、時間の長さを表す[[Timedelta]]に似ていますが、暦の期間の特定の規則に従います。たとえば、[[Timedelta]]の1日は、常に日時を24時間進めます。一方、[[tseries.offsets.DateOffset|DateOffset]]の1日は、夏時間のために1日が23時間、24時間、25時間のどれであっても、日時を翌日の同じ時刻に進めます。ただし、[[tseries.offsets.DateOffset|DateOffset]]のサブクラスのうち、1時間以下のもの（`Hour`、`Minute`、`Second`、`Milli`、`Micro`、`Nano`）はすべて[[Timedelta]]のように動作し、絶対的な時間に従います。

基本的な[[tseries.offsets.DateOffset|DateOffset]]は、`dateutil.relativedelta`（[relativedeltaのドキュメント](https://dateutil.readthedocs.io/en/stable/relativedelta.html)）と同じように動作し、指定した暦の期間だけ日時をずらします。ずらすには、算術演算子（`+`）を使えます。

@@70@@

ほとんどの`DateOffset`には、関連付けられた頻度の文字列、つまりオフセットの別名があり、キーワード引数`freq`に渡せます。使える日付オフセットと、関連付けられた頻度の文字列は次のとおりです。

| 日付オフセット | 頻度の文字列 | 説明 |
| --- | --- | --- |
| [[tseries.offsets.DateOffset\|DateOffset]] | なし | 汎用のオフセットのクラス。デフォルトは絶対的な24時間 |
| [[tseries.offsets.BDay\|BDay]]または[[tseries.offsets.BusinessDay\|BusinessDay]] | `'B'` | 営業日（平日） |
| [[tseries.offsets.CDay\|CDay]]または[[tseries.offsets.CustomBusinessDay\|CustomBusinessDay]] | `'C'` | 独自の営業日 |
| [[tseries.offsets.Week\|Week]] | `'W'` | 1週間。特定の曜日を基点にすることもできる（基点の曜日は、週の期間の最後の日） |
| [[tseries.offsets.WeekOfMonth\|WeekOfMonth]] | `'WOM'` | 各月の第y週のx番目の曜日 |
| [[tseries.offsets.LastWeekOfMonth\|LastWeekOfMonth]] | `'LWOM'` | 各月の最終週のx番目の曜日 |
| [[tseries.offsets.MonthEnd\|MonthEnd]] | `'ME'` | 暦の月末 |
| [[tseries.offsets.MonthBegin\|MonthBegin]] | `'MS'` | 暦の月初 |
| [[tseries.offsets.BMonthEnd\|BMonthEnd]]または[[tseries.offsets.BusinessMonthEnd\|BusinessMonthEnd]] | `'BME'` | 営業日の月末 |
| [[tseries.offsets.BMonthBegin\|BMonthBegin]]または[[tseries.offsets.BusinessMonthBegin\|BusinessMonthBegin]] | `'BMS'` | 営業日の月初 |
| [[tseries.offsets.CBMonthEnd\|CBMonthEnd]]または[[tseries.offsets.CustomBusinessMonthEnd\|CustomBusinessMonthEnd]] | `'CBME'` | 独自の営業日の月末 |
| [[tseries.offsets.CBMonthBegin\|CBMonthBegin]]または[[tseries.offsets.CustomBusinessMonthBegin\|CustomBusinessMonthBegin]] | `'CBMS'` | 独自の営業日の月初 |
| [[tseries.offsets.SemiMonthEnd\|SemiMonthEnd]] | `'SME'` | 15日（またはほかのday_of_month）と、暦の月末 |
| [[tseries.offsets.SemiMonthBegin\|SemiMonthBegin]] | `'SMS'` | 15日（またはほかのday_of_month）と、暦の月初 |
| [[tseries.offsets.QuarterEnd\|QuarterEnd]] | `'QE'` | 暦の四半期末 |
| [[tseries.offsets.QuarterBegin\|QuarterBegin]] | `'QS'` | 暦の四半期初 |
| [[tseries.offsets.BQuarterEnd\|BQuarterEnd]] | `'BQE'` | 営業日の四半期末 |
| [[tseries.offsets.BQuarterBegin\|BQuarterBegin]] | `'BQS'` | 営業日の四半期初 |
| [[tseries.offsets.FY5253Quarter\|FY5253Quarter]] | `'REQ'` | 小売業の（52-53週の）四半期 |
| [[tseries.offsets.HalfYearEnd\|HalfYearEnd]] | `'HYE'` | 暦の半期末 |
| [[tseries.offsets.HalfYearBegin\|HalfYearBegin]] | `'HYS'` | 暦の半期初 |
| [[tseries.offsets.BHalfYearEnd\|BHalfYearEnd]] | `'BHYE'` | 営業日の半期末 |
| [[tseries.offsets.BHalfYearBegin\|BHalfYearBegin]] | `'BHYS'` | 営業日の半期初 |
| [[tseries.offsets.YearEnd\|YearEnd]] | `'YE'` | 暦の年末 |
| [[tseries.offsets.YearBegin\|YearBegin]] | `'YS'`または`'BYS'` | 暦の年初 |
| [[tseries.offsets.BYearEnd\|BYearEnd]] | `'BYE'` | 営業日の年末 |
| [[tseries.offsets.BYearBegin\|BYearBegin]] | `'BYS'` | 営業日の年初 |
| [[tseries.offsets.FY5253\|FY5253]] | `'RE'` | 小売業の（52-53週の）年 |
| [[tseries.offsets.Easter\|Easter]] | なし | 復活祭の祝日 |
| [[tseries.offsets.BusinessHour\|BusinessHour]] | `'bh'` | 営業時間 |
| [[tseries.offsets.CustomBusinessHour\|CustomBusinessHour]] | `'cbh'` | 独自の営業時間 |
| [[tseries.offsets.Day\|Day]] | `'D'` | 暦の1日 |
| [[tseries.offsets.Hour\|Hour]] | `'h'` | 1時間 |
| [[tseries.offsets.Minute\|Minute]] | `'min'` | 1分 |
| [[tseries.offsets.Second\|Second]] | `'s'` | 1秒 |
| [[tseries.offsets.Milli\|Milli]] | `'ms'` | 1ミリ秒 |
| [[tseries.offsets.Micro\|Micro]] | `'us'` | 1マイクロ秒 |
| [[tseries.offsets.Nano\|Nano]] | `'ns'` | 1ナノ秒 |

`DateOffset`には、オフセットに対して有効な日付まで、日付をそれぞれ前または後ろに移動する`rollforward()`メソッドと`rollback()`メソッドもあります。たとえば、営業日のオフセットは平日に対して働くので、週末（土曜日と日曜日）に当たる日付を月曜日に進めます。

@@71@@

どちらのメソッドも、移動するのは*条件に当てはまる*場合だけです。すでに有効なオフセットの日付は、そのまま返されます。そのため、このような日付では`rollforward()`と`rollback()`の結果は同じです。日付がすでに有効かどうかを調べるには`is_on_offset()`を使い、無条件に移動するにはオフセットを足すか引いてください。

@@72@@

これらの操作は、デフォルトで時刻（時、分など）の情報を保ちます。時刻を午前0時に戻すには、（操作に時刻の情報を含めたいかどうかによって）操作を適用する前か後に`normalize()`を使います。

@@73@@

### 引数を取るオフセット {#parametric-offsets}

オフセットの中には、作るときに「引数を指定」して、動作を変えられるものがあります。たとえば、週ごとのデータを生成する`Week`オフセットは`weekday`引数を受け付け、生成される日付は常に特定の曜日になります。

@@74@@

`normalize`オプションは、足し算と引き算で有効です。

@@75@@

もう1つの例は、`YearEnd`に特定の終わりの月を指定することです。

@@76@@

### `Series`や`DatetimeIndex`でのオフセットの使用 {#using-offsets-with-series-datetimeindex}

オフセットは、`Series`や`DatetimeIndex`で使って、各要素に適用できます。

@@77@@

オフセットのクラスが`Timedelta`に直接対応する場合（`Hour`、`Minute`、`Second`、`Micro`、`Milli`、`Nano`）は、`Timedelta`とまったく同じように使えます。ほかの例は、[Timedeltaの節](doc:user_guide/timedeltas.html#timedeltas-operations)を参照してください。

@@78@@

一部のオフセット（`BQuarterEnd`など）には、ベクトル化された実装がないことに注意してください。使うことはできますが、計算がかなり遅くなることがあり、`PerformanceWarning`が表示されます。

@@79@@

### 独自の営業日 {#custom-business-days}

`CDay`クラス、つまり`CustomBusinessDay`クラスは、引数を取る`BusinessDay`クラスです。その地域の祝日と週末の慣習を考慮した、独自の営業日のカレンダーを作るために使えます。

興味深い例として、金曜日と土曜日を週末とするエジプトを見てみましょう。

@@80@@

曜日の名前に対応付けてみましょう。

@@81@@

祝日のカレンダーを使って、祝日のリストを指定できます。詳しくは、[祝日のカレンダー](#holidays-holiday-calendars)の節を参照してください。

@@82@@

特定の祝日のカレンダーに従う月ごとのオフセットは、いつもの方法で定義できます。

@@83@@

:::note

頻度の文字列「C」は、CustomBusinessDayのDateOffsetが使われていることを示します。CustomBusinessDayは引数を取る型なので、CustomBusinessDayのインスタンスは互いに異なることがあり、頻度の文字列「C」からはそれがわからない点に注意することが重要です。そのため、利用者は、自分のアプリケーションの中で、頻度の文字列「C」が一貫して使われるようにする必要があります。

:::

### 営業時間 {#business-hour}

`BusinessHour`クラスは、`BusinessDay`での営業時間を表し、特定の開始時刻と終了時刻を使えます。

デフォルトでは、`BusinessHour`は9:00〜17:00を営業時間とします。`BusinessHour`を足すと、`Timestamp`が1時間単位で進みます。対象の`Timestamp`が営業時間の外にある場合は、次の営業時間に移動してから進みます。結果が営業時間の終わりを超える場合、残りの時間は次の営業日に加えられます。

@@84@@

キーワードで`start`と`end`の時刻を指定することもできます。引数は、`hour:minute`の形の`str`か、`datetime.time`のインスタンスでなければなりません。営業時間に秒、マイクロ秒、ナノ秒を指定すると、`ValueError`になります。

@@85@@

`end`より遅い`start`の時刻を渡すと、深夜の営業時間を表します。この場合、営業時間は午前0時を超えて、翌日と重なります。有効な営業時間かどうかは、有効な`BusinessDay`から始まったかどうかで区別されます。

@@86@@

営業時間の外の時刻に`BusinessHour.rollforward`と`rollback`を適用すると、次の営業時間の始まり、または前日の終わりになります。ほかのオフセットとは違って、`BusinessHour.rollforward`は、定義上、`apply`とは異なる結果を出力することがあります。

これは、ある日の営業時間の終わりが、次の日の営業時間の始まりと等しいからです。たとえば、デフォルトの営業時間（9:00〜17:00）では、`2014-08-01 17:00`と`2014-08-04 09:00`の間に隔たりはありません（0分です）。

@@87@@

`BusinessHour`は、土曜日と日曜日を休日とみなします。任意の祝日を使うには、次の節で説明する`CustomBusinessHour`オフセットを使えます。

### 独自の営業時間 {#custom-business-hour}

`CustomBusinessHour`は、`BusinessHour`と`CustomBusinessDay`を組み合わせたもので、任意の祝日を指定できます。`CustomBusinessHour`は、指定した独自の祝日を飛ばすことを除いて、`BusinessHour`と同じように動作します。

@@88@@

`BusinessHour`と`CustomBusinessDay`のどちらかで使えるキーワード引数を使えます。

@@89@@

### オフセットの別名 {#offset-aliases}

よく使われる時系列の頻度には、いくつかの文字列の別名があります。これらの別名を*オフセットの別名*と呼びます。

| 別名 | 説明 |
| --- | --- |
| B | 営業日の頻度 |
| C | 独自の営業日の頻度 |
| D | 暦日の頻度 |
| W | 週の頻度（デフォルトの基点は日曜日。つまりW-SUN） |
| ME | 月末の頻度 |
| SME | 半月末の頻度（15日と月末） |
| BME | 営業日の月末の頻度 |
| CBME | 独自の営業日の月末の頻度 |
| MS | 月初の頻度 |
| SMS | 半月初の頻度（1日と15日） |
| BMS | 営業日の月初の頻度 |
| CBMS | 独自の営業日の月初の頻度 |
| QE | 四半期末の頻度 |
| BQE | 営業日の四半期末の頻度 |
| QS | 四半期初の頻度 |
| BQS | 営業日の四半期初の頻度 |
| YE | 年末の頻度 |
| BYE | 営業日の年末の頻度 |
| YS | 年初の頻度 |
| BYS | 営業日の年初の頻度 |
| h | 1時間の頻度 |
| bh | 営業時間の頻度 |
| cbh | 独自の営業時間の頻度 |
| min | 1分の頻度 |
| s | 1秒の頻度 |
| ms | ミリ秒 |
| us | マイクロ秒 |
| ns | ナノ秒 |

:::note

上のオフセットの別名を使う場合、[[date_range()]]や[[bdate_range()]]などの関数は、`start_date`と`end_date`で定義される区間にあるタイムスタンプだけを返すことに注意してください。`start_date`が頻度に対応しない場合、返されるタイムスタンプは、次の有効なタイムスタンプから始まります。`end_date`も同じで、返されるタイムスタンプは、前の有効なタイムスタンプで終わります。

たとえば、オフセット`MS`で、`start_date`が月の最初の日でない場合、返されるタイムスタンプは翌月の最初の日から始まります。`end_date`が月の最初の日でない場合、返される最後のタイムスタンプは、その月の最初の日になります。

@@90@@

上の例で、[[date_range()]]と[[bdate_range()]]は、`start_date`と`end_date`の間の有効なタイムスタンプだけを返すことがわかります。これらが、指定した頻度で有効なタイムスタンプでない場合は、`start_date`では次の値に（`end_date`では前の値に）移動します。

:::

### 期間の別名 {#period-aliases}

よく使われる時系列の頻度には、いくつかの文字列の別名があります。これらの別名を*期間の別名*と呼びます。

| 別名 | 説明 |
| --- | --- |
| B | 営業日の頻度 |
| D | 暦日の頻度 |
| W | 週の頻度（デフォルトの基点は日曜日。つまりW-SUN） |
| M | 月の頻度 |
| Q | 四半期の頻度 |
| Y | 年の頻度 |
| h | 1時間の頻度 |
| min | 1分の頻度 |
| s | 1秒の頻度 |
| ms | ミリ秒 |
| us | マイクロ秒 |
| ns | ナノ秒 |

### 別名の組み合わせ {#combining-aliases}

前に見たように、別名とオフセットのインスタンスは、ほとんどの関数で置き換えて使えます。

@@91@@

日のオフセットと、日より細かいオフセットを組み合わせられます。

@@92@@

### 基点付きのオフセット {#anchored-offsets}

一部の頻度では、基点を示す接尾辞を指定できます。

| 別名 | 説明 |
| --- | --- |
| W-SUN | 週の頻度。週は日曜日に終わる。「W」と同じ |
| W-MON | 週の頻度。週は月曜日に終わる |
| W-TUE | 週の頻度。週は火曜日に終わる |
| W-WED | 週の頻度。週は水曜日に終わる |
| W-THU | 週の頻度。週は木曜日に終わる |
| W-FRI | 週の頻度。週は金曜日に終わる |
| W-SAT | 週の頻度。週は土曜日に終わる |
| (B)QE-DEC | 四半期の頻度。年は12月に終わる。「QE」と同じ |
| (B)QE-JAN | 四半期の頻度。年は1月に終わる |
| (B)QE-FEB | 四半期の頻度。年は2月に終わる |
| (B)QE-MAR | 四半期の頻度。年は3月に終わる |
| (B)QE-APR | 四半期の頻度。年は4月に終わる |
| (B)QE-MAY | 四半期の頻度。年は5月に終わる |
| (B)QE-JUN | 四半期の頻度。年は6月に終わる |
| (B)QE-JUL | 四半期の頻度。年は7月に終わる |
| (B)QE-AUG | 四半期の頻度。年は8月に終わる |
| (B)QE-SEP | 四半期の頻度。年は9月に終わる |
| (B)QE-OCT | 四半期の頻度。年は10月に終わる |
| (B)QE-NOV | 四半期の頻度。年は11月に終わる |
| (B)QS-JAN | 四半期の頻度。年は1月に始まる。「QS」と同じ |
| (B)QS-FEB | 四半期の頻度。年は2月に始まる |
| (B)QS-MAR | 四半期の頻度。年は3月に始まる |
| (B)QS-APR | 四半期の頻度。年は4月に始まる |
| (B)QS-MAY | 四半期の頻度。年は5月に始まる |
| (B)QS-JUN | 四半期の頻度。年は6月に始まる |
| (B)QS-JUL | 四半期の頻度。年は7月に始まる |
| (B)QS-AUG | 四半期の頻度。年は8月に始まる |
| (B)QS-SEP | 四半期の頻度。年は9月に始まる |
| (B)QS-OCT | 四半期の頻度。年は10月に始まる |
| (B)QS-NOV | 四半期の頻度。年は11月に始まる |
| (B)QS-DEC | 四半期の頻度。年は12月に始まる |
| (B)YE-DEC | 年の頻度。基点は12月末。「YE」と同じ |
| (B)YE-JAN | 年の頻度。基点は1月末 |
| (B)YE-FEB | 年の頻度。基点は2月末 |
| (B)YE-MAR | 年の頻度。基点は3月末 |
| (B)YE-APR | 年の頻度。基点は4月末 |
| (B)YE-MAY | 年の頻度。基点は5月末 |
| (B)YE-JUN | 年の頻度。基点は6月末 |
| (B)YE-JUL | 年の頻度。基点は7月末 |
| (B)YE-AUG | 年の頻度。基点は8月末 |
| (B)YE-SEP | 年の頻度。基点は9月末 |
| (B)YE-OCT | 年の頻度。基点は10月末 |
| (B)YE-NOV | 年の頻度。基点は11月末 |
| (B)YS-JAN | 年の頻度。基点は1月初め。「YS」と同じ |
| (B)YS-FEB | 年の頻度。基点は2月初め |
| (B)YS-MAR | 年の頻度。基点は3月初め |
| (B)YS-APR | 年の頻度。基点は4月初め |
| (B)YS-MAY | 年の頻度。基点は5月初め |
| (B)YS-JUN | 年の頻度。基点は6月初め |
| (B)YS-JUL | 年の頻度。基点は7月初め |
| (B)YS-AUG | 年の頻度。基点は8月初め |
| (B)YS-SEP | 年の頻度。基点は9月初め |
| (B)YS-OCT | 年の頻度。基点は10月初め |
| (B)YS-NOV | 年の頻度。基点は11月初め |
| (B)YS-DEC | 年の頻度。基点は12月初め |

これらは、`date_range`、`bdate_range`、`DatetimeIndex`のコンストラクター、そのほかpandasの時系列に関するさまざまな関数の引数として使えます。

任意の日付から1年ごとのように、基点のない暦の間隔にするには、`freq=pd.DateOffset(years=1)`のような[[tseries.offsets.DateOffset|DateOffset]]を渡します。

### 基点付きのオフセットの意味論 {#anchored-offset-semantics}

特定の頻度の始まりや終わりを基点とするオフセット（`MonthEnd`、`MonthBegin`、`WeekEnd`など）では、前後への移動に次の規則が適用されます。

`n`が0でない場合、指定した日付が基点の上になければ、次の（前の）基点に移動し、さらに`|n|-1`回だけ前後に移動します。

@@93@@

指定した日付が基点の上に*ある*場合は、`|n|`個の基点だけ前後に移動します。

@@94@@

`n=0`の場合、日付が基点の上にあれば移動せず、そうでなければ次の基点まで進みます。

@@95@@

### 祝日と祝日のカレンダー {#holidays-holiday-calendars}

祝日とカレンダーを使うと、`CustomBusinessDay`や、あらかじめ決められた祝日の集まりが必要なほかの分析で使う祝日の規則を、簡単に定義できます。`AbstractHolidayCalendar`クラスには、祝日のリストを返すために必要なメソッドがすべてあり、特定の祝日のカレンダーのクラスでは、`rules`だけを定義すれば済みます。さらに、クラスの属性`start_date`と`end_date`は、どの日付の範囲で祝日を生成するかを決めます。すべてのカレンダーのサブクラスに範囲を適用するには、`AbstractHolidayCalendar`クラスでこれらを上書きしてください。用意されているカレンダーは`USFederalHolidayCalendar`だけで、主に、ほかのカレンダーを作るときの例としての役割を果たします。

固定の日付の祝日（例：米国の戦没将兵追悼記念日や7月4日）では、祝日が週末などの休みでない日に当たった場合にいつ休むかを、振替の規則で決めます。定義されている規則は次のとおりです。

| 規則 | 説明 |
| --- | --- |
| next_workday | 次の平日に移動する。常に1日以上進む |
| previous_workday | 前の平日に移動する。常に1日以上戻る |
| nearest_workday | 土曜日を金曜日に、日曜日を月曜日に移動する |
| before_nearest_workday | `nearest_workday`を適用してから、その日の前の平日に移動する |
| after_nearest_workday | `nearest_workday`を適用してから、その日の次の平日に移動する |
| sunday_to_monday | 日曜日を次の月曜日に移動する |
| next_monday_or_tuesday | 土曜日を月曜日に、日曜日と月曜日を火曜日に移動する |
| previous_friday | 土曜日と日曜日を前の金曜日に移動する |
| next_monday | 土曜日と日曜日を次の月曜日に移動する |
| weekend_to_monday | `next_monday`と同じ |

祝日と祝日のカレンダーを定義する例を示します。

@@96@@

:::tip[ヒント]

`weekday=MO(2)`は、`2 * Week(weekday=2)`と同じです。

:::

このカレンダーを使ってインデックスを作ったり、オフセットの演算をしたりすると、週末と祝日（戦没将兵追悼記念日と7月4日）が飛ばされます。たとえば次の例は、`ExampleCalendar`を使って独自の営業日のオフセットを定義します。ほかのオフセットと同じように、`DatetimeIndex`を作るために使ったり、`datetime`や`Timestamp`オブジェクトに足したりできます。

@@97@@

範囲は、`AbstractHolidayCalendar`のクラスの属性`start_date`と`end_date`で定義されます。デフォルトは次のとおりです。

@@98@@

これらの日付は、属性にdatetime、Timestamp、文字列を設定して上書きできます。

@@99@@

どのカレンダーのクラスにも、`get_calendar`関数を使って、名前でアクセスできます。この関数は、祝日のクラスのインスタンスを返します。インポートしたカレンダーのクラスは、自動的にこの関数で使えるようになります。また、`HolidayCalendarFactory`を使うと、カレンダーを組み合わせたカレンダーや、規則を追加したカレンダーを簡単に作れます。

@@100@@

## 時系列に関するインスタンスメソッド {#time-series-related-instance-methods}

### ずらし（シフト/ラグ） {#shifting-lagging}

時系列の値を、時間の前後に*ずらしたい*ことがあります。そのためのメソッドは[[Series.shift()|shift()]]で、pandasのすべてのオブジェクトで使えます。

@@101@@

`shift`メソッドは`freq`引数を受け付けます。この引数には、`DateOffset`クラス、`timedelta`のようなオブジェクト、または[オフセットの別名](#offset-aliases)を指定できます。

`freq`を指定すると、`shift`メソッドは、データとインデックスの対応を変えるのではなく、インデックスのすべての日付を変えます。

@@102@@

`freq`を指定した場合は、データの対応が変わらないので、先頭の要素がNaNにならないことに注意してください。

### 頻度の変換 {#frequency-conversion}

頻度を変えるための主な関数は、[[Series.asfreq()|asfreq()]]メソッドです。`DatetimeIndex`では、これは基本的に[[Series.reindex()|reindex()]]の薄くて便利なラッパーにすぎず、`date_range`を生成して`reindex`を呼び出します。

@@103@@

`asfreq`にはさらに便利な機能があり、頻度の変換後に生じる隙間を補間するメソッドを指定できます。

@@104@@

### 前方と後方への穴埋め {#filling-forward-backward}

`asfreq`と`reindex`に関連するものとして、[[Series.fillna()|fillna()]]があります。これは[欠損データの節](doc:user_guide/missing_data.html#missing-data-fillna)で説明しています。

### Pythonの日時への変換 {#converting-to-python-datetimes}

`to_pydatetime`メソッドを使うと、`DatetimeIndex`を、Pythonネイティブの[`datetime.datetime`](https://docs.python.org/ja/3/library/datetime.html#datetime.datetime)オブジェクトの配列に変換できます。

## リサンプリング {#resampling}

pandasには、頻度の変換の際にリサンプリングの操作（たとえば、1秒ごとのデータを5分ごとのデータに変換する）を行うための、単純で強力かつ効率的な機能があります。これは金融の分野で非常によく使われますが、それに限りません。

[[Series.resample()|resample()]]は、時間に基づくgroupbyで、各グループに集約のメソッドを適用します。高度な使い方については、[クックブックの例](doc:user_guide/cookbook.html#cookbook-resample)を参照してください。

`resample()`メソッドは、`DataFrameGroupBy`オブジェクトから直接使えます。[groupbyのドキュメント](doc:user_guide/groupby.html#groupby-transform-window-resample)を参照してください。

### 基本 {#basics}

@@105@@

`resample`関数はとても柔軟で、頻度の変換とリサンプリングの操作を制御するさまざまな引数を指定できます。

`sum`、`mean`、`std`、`sem`、`max`、`min`、`median`、`first`、`last`、`ohlc`を含め、[GroupBy](doc:reference/groupby.html#api-groupby)で使える組み込みのメソッドはすべて、返されるオブジェクトのメソッドとして使えます。

@@106@@

ダウンサンプリングでは、`closed`を「left」か「right」に設定して、区間のどちらの端を閉じるかを指定できます。

@@107@@

`label`のような引数は、結果のラベルを操作するために使います。`label`は、結果のラベルを区間の始まりにするか終わりにするかを指定します。

@@108@@

:::warning

`label`と`closed`のデフォルト値は、「ME」、「YE」、「QE」、「BME」、「BYE」、「BQE」、「W」を除くすべての頻度のオフセットで「**left**」です。これらの例外では、デフォルトは「right」です。

このため、意図せず先を見てしまうことがあります。つまり、後の時刻の値が前の時刻に引き戻されます。頻度が[[tseries.offsets.BusinessDay|BusinessDay]]の次の例を見てください。

@@109@@

日曜日の値が、前の金曜日に引き戻されていることに注目してください。日曜日の値が月曜日に送られるようにするには、代わりに次のようにします。

@@110@@

:::

`axis`引数は0か1に設定でき、`DataFrame`の指定した軸をリサンプリングできます。

`kind`を「timestamp」か「period」に設定すると、結果のインデックスを、タイムスタンプの表現と時間の範囲の表現の間で変換できます。デフォルトでは、`resample`は入力の表現を保ちます。

期間のデータをリサンプリングするときは、`convention`を「start」か「end」に設定できます（詳しくは下を参照してください）。これは、頻度の低い期間を頻度の高い期間に変換する方法を指定します。

### アップサンプリング {#upsampling}

アップサンプリングでは、アップサンプリングの方法と、できた隙間を補間する`limit`引数を指定できます。

@@111@@

### 疎なリサンプリング {#sparse-resampling}

疎な時系列とは、リサンプリングしたい時間の長さに比べて、点がずっと少ない時系列のことです。疎な系列を単純にアップサンプリングすると、途中の値が大量に生成される可能性があります。これらの値を埋めるメソッドを使いたくない場合、つまり`fill_method`が`None`の場合、途中の値は`NaN`で埋められます。

`resample`は時間に基づくgroupbyなので、すべてが`NaN`ではないグループだけを効率的にリサンプリングする方法があります。

@@112@@

系列の範囲全体にリサンプリングしたい場合は、次のようにします。

@@113@@

代わりに、点のあるグループだけをリサンプリングするには、次のようにします。

@@114@@

### 集約 {#aggregation}

`resample()`メソッドは、`pandas.api.typing.Resampler`のインスタンスを返します。[集約API](doc:user_guide/basics.html#basics-aggregate)、[groupby API](doc:user_guide/groupby.html#groupby-aggregate)、[ウィンドウAPI](doc:user_guide/window.html#window-overview)と同じように、`Resampler`では、一部を選んでリサンプリングできます。

`DataFrame`をリサンプリングすると、デフォルトではすべての列に同じ関数が適用されます。

@@115@@

標準のgetitemを使って、特定の1つまたは複数の列を選択できます。

@@116@@

関数のリストや辞書を渡して集約し、`DataFrame`を出力できます。

@@117@@

リサンプリングした`DataFrame`では、各列に適用する関数のリストを渡せます。階層的インデックスを持つ集約の結果が得られます。

@@118@@

`aggregate`に辞書を渡すと、`DataFrame`の列に異なる集約を適用できます。

@@119@@

関数の名前は文字列でもかまいません。文字列が有効であるためには、リサンプリングしたオブジェクトに実装されていなければなりません。

@@120@@

さらに、列ごとに別々の複数の集約関数を指定することもできます。

@@121@@

`DataFrame`のインデックスが日時のようなものではなく、フレームの日時のような列に基づいてリサンプリングしたい場合は、その列を`on`キーワードに渡せます。

@@122@@

同じように、`MultiIndex`の日時のようなレベルでリサンプリングしたい場合は、その名前か位置を`level`キーワードに渡せます。

@@123@@

### グループの反復 {#iterating-through-groups}

`Resampler`オブジェクトがあれば、グループ化されたデータの反復はとても自然で、[`itertools.groupby()`](https://docs.python.org/ja/3/library/itertools.html#itertools.groupby)と似た働きをします。

@@124@@

詳しくは、[グループの反復](doc:user_guide/groupby.html#groupby-iterating-label)か[`Resampler.__iter__`](https://pandas.pydata.org/docs/reference/resampling.html)を参照してください。

### `origin`や`offset`によるビンの開始位置の調整 {#use-origin-or-offset-to-adjust-the-start-of-the-bins}

グループ化のビンは、時系列の開始点の日の始まりに基づいて調整されます。これは、日の倍数の頻度（`30D`など）や、1日を割り切る頻度（`90s`や`1min`など）ではうまくいきます。この基準を満たさない頻度では、一貫しない結果になることがあります。この動作を変えるには、`origin`引数で固定のTimestampを指定できます。

例を示します。

@@125@@

`origin`のデフォルト値（`'start_day'`）を使うと、`'2000-10-02 00:00:00'`より後の結果が、時系列の開始位置によって異なることがわかります。

@@126@@

`origin`を`'epoch'`に設定すると、`'2000-10-02 00:00:00'`より後の結果が、時系列の開始位置に関係なく同じになることがわかります。

@@127@@

必要なら、`origin`に独自のタイムスタンプを使えます。

@@128@@

必要なら、デフォルトの`origin`に加えられる`offset`のTimedeltaで、ビンを調整することもできます。この時系列では、次の2つの例は同じ結果になります。

@@129@@

最後の例で、`origin`に`'start'`を使っていることに注目してください。この場合、`origin`は時系列の最初の値に設定されます。

### 後方へのリサンプリング {#backward-resample}

ビンの始まりを調整する代わりに、ビンの終わりを固定して、指定した`freq`で後方にリサンプリングする必要があることもあります。最後の値は最後のビンの端点とみなされるべきなので、後方へのリサンプリングでは、`closed`のデフォルトは`'right'`になります。

`origin`は`'end'`に設定できます。特定の`Timestamp`のインデックスの値は、現在の`Timestamp`から`freq`を引いた時刻から、現在の`Timestamp`までの、右側を閉じた区間のリサンプリングの結果を表します。

@@130@@

また、`'start_day'`オプションに対して、`end_day`も使えます。これは、最大の`Timestamp`を切り上げた午前0時を基準点に設定します。

@@131@@

上の結果は、次の計算により、最後のビンの右端として`2000-10-02 00:29:00`を使います。

@@132@@

## 時間の範囲の表現 {#time-span-representation}

pandasでは、規則的な時間の区間は`Period`オブジェクトで表され、`Period`オブジェクトの並びは`PeriodIndex`に集められます。`PeriodIndex`は、便利な関数`period_range`で作れます。

### Period {#period}

`Period`は、時間の範囲（1日、1か月、1四半期など）を表します。範囲は、次のように`freq`キーワードに頻度の別名を使って指定できます。`freq`は`Period`の範囲を表すので、「-3D」のように負にはできません。

@@133@@

期間に整数を足したり引いたりすると、期間はそれ自身の頻度の分だけずれます。`freq`（範囲）の異なる`Period`どうしの算術演算はできません。

@@134@@

`Period`のfreqが日またはそれより細かい場合（`D`、`h`、`min`、`s`、`ms`、`us`、`ns`）、結果が同じfreqになるなら、`offsets`や`timedelta`のようなものを足せます。そうでない場合は、`ValueError`が送出されます。

@@135@@

@@136@@

`Period`の頻度がそれ以外の場合は、同じ`offsets`だけを足せます。そうでない場合は、`ValueError`が送出されます。

@@137@@

@@138@@

頻度が同じ`Period`のインスタンスの差を取ると、その間にある頻度の単位の数が返ります。

@@139@@

### PeriodIndexとperiod_range {#periodindex-and-period-range}

`Period`オブジェクトの規則的な並びは、`PeriodIndex`に集められます。`PeriodIndex`は、便利な関数`period_range`で作れます。

@@140@@

`PeriodIndex`コンストラクターを直接使うこともできます。

@@141@@

倍数の付いた頻度を渡すと、その倍数の範囲を持つ`Period`の並びが出力されます。

@@142@@

`start`や`end`が`Period`オブジェクトの場合は、`PeriodIndex`コンストラクターの頻度に一致する`PeriodIndex`の、基点となる端点として使われます。

@@143@@

`DatetimeIndex`と同じように、`PeriodIndex`もpandasのオブジェクトのインデックスとして使えます。

@@144@@

`PeriodIndex`は、`Period`と同じ規則の足し算と引き算に対応しています。

@@145@@

`PeriodIndex`には、`period`という名前の独自のdtypeがあります。[期間のdtype](#period-dtypes)を参照してください。

### 期間のdtype {#period-dtypes}

`PeriodIndex`には、独自の`period` dtypeがあります。これは、[タイムゾーン付きのdtype](#time-zone-series-operations)（`datetime64[ns, tz]`）に似た、pandasの拡張dtypeです。

`period` dtypeは`freq`属性を保持し、[頻度の文字列](#period-aliases)を使って、`period[D]`や`period[M]`のように`period[freq]`の形で表されます。

@@146@@

`period` dtypeは、`.astype(...)`で使えます。`.asfreq()`のように`PeriodIndex`の`freq`を変えたり、`to_period()`のように`DatetimeIndex`を`PeriodIndex`に変換したりできます。

@@147@@

### PeriodIndexの文字列の一部によるインデックス操作 {#periodindex-partial-string-indexing}

PeriodIndexは、単調でないインデックスでの、文字列の一部によるスライスに対応しています。

`DatetimeIndex`と同じ方法で、`PeriodIndex`を持つ`Series`や`DataFrame`に日付と文字列を渡せます。詳しくは、[DatetimeIndexの文字列の一部によるインデックス操作](#partial-string-indexing)を参照してください。

@@148@@

`PeriodIndex`より低い頻度を表す文字列を渡すと、その部分のスライスのデータが返ります。

@@149@@

`DatetimeIndex`と同じように、結果には端点が含まれます。次の例は、10:00から11:59までのデータをスライスします。

@@150@@

### PeriodIndexの頻度の変換とリサンプリング {#frequency-conversion-and-resampling-with-periodindex}

`Period`と`PeriodIndex`の頻度は、`asfreq`メソッドで変換できます。12月に終わる2011会計年度から始めましょう。

@@151@@

月の頻度に変換できます。`how`引数を使って、始まりの月を返すか終わりの月を返すかを指定できます。

@@152@@

便利な省略形「s」と「e」もあります。

@@153@@

「上位の期間」（たとえば、年の頻度は四半期の頻度の上位の期間です）に変換すると、入力の期間を含む上位の期間が自動的に返ります。

@@154@@

年が11月に終わる年の頻度に変換したので、2011年12月の月の期間は、実際には2012 Y-NOVの期間に含まれることに注意してください。

基点付きの頻度による期間の変換は、経済学やビジネスなどの分野でよく使われる、さまざまな四半期データを扱うのに特に便利です。多くの組織は、会計年度が始まり、終わる月を基準にして四半期を定義しています。そのため、2011年の第1四半期は、2010年に始まることも、2011年に入って数か月後に始まることもあります。pandasは、基点付きの頻度により、`Q-JAN`から`Q-DEC`までのすべての四半期の頻度を扱えます。

`Q-DEC`は、通常の暦の四半期を定義します。

@@155@@

`Q-MAR`は、3月に終わる会計年度を定義します。

@@156@@

## 表現の間の変換 {#converting-between-representations}

タイムスタンプの付いたデータは、`to_period`でPeriodIndexの付いたデータに、`to_timestamp`でその逆に変換できます。

@@157@@

「s」と「e」を使って、期間の始まりまたは終わりのタイムスタンプを返せることを思い出してください。

@@158@@

期間とタイムスタンプの間の変換により、便利な算術関数を使えるようになります。次の例では、年が11月に終わる四半期の頻度を、四半期の終わりの翌月末の午前9時に変換します。

@@159@@

:::note[訳注]

原文は「翌月末」（end of the month following the quarter end）と説明していますが、実行結果のとおり、このコードが返すのは四半期の終わりの翌月の**初日**の午前9時です。

:::

## 範囲外の期間の表現 {#representing-out-of-bounds-spans}

`Timestamp`の限界の外のデータがある場合（[タイムスタンプの制限](#timestamp-limitations)を参照）は、`PeriodIndex`や`Period`の`Series`を使って計算できます。

@@160@@

`int64`のYYYYMMDD形式の表現から変換するには、次のようにします。

@@161@@

これらは、簡単に`PeriodIndex`に変換できます。

@@162@@

## タイムゾーンの扱い {#time-zone-handling}

pandasは、`zoneinfo`、`pytz`、`dateutil`ライブラリや、標準ライブラリの[`datetime.timezone`](https://docs.python.org/ja/3/library/datetime.html#datetime.timezone)オブジェクトを使って、異なるタイムゾーンのタイムスタンプを扱う豊富な機能を提供します。

### タイムゾーンの使用 {#working-with-time-zones}

デフォルトでは、pandasのオブジェクトはタイムゾーンの情報を持ちません。

@@163@@

これらの日付をタイムゾーンにローカライズする（タイムゾーンなしの日付に特定のタイムゾーンを割り当てる）には、`tz_localize`メソッドか、[[date_range()]]、[[Timestamp]]、[[DatetimeIndex]]の`tz`キーワード引数を使えます。`zoneinfo`、`pytz`、`dateutil`のタイムゾーンオブジェクトか、Olsonタイムゾーンデータベースの文字列を渡せます。Olsonのタイムゾーンの文字列は、デフォルトで`zoneinfo`のタイムゾーンオブジェクトを返します。`dateutil`のタイムゾーンオブジェクトを返すには、文字列の前に`dateutil/`を付けます。

- `zoneinfo`で使えるタイムゾーンの一覧は、[`zoneinfo.available_timezones()`](https://docs.python.org/ja/3/library/zoneinfo.html#zoneinfo.available_timezones)で得られます。
- `pytz`（任意）がインストールされていれば、`pytz.all_timezones`で、一般的な（そしてあまり一般的でない）タイムゾーンの一覧が得られます。
- `dateutil`はOSのタイムゾーンを使うので、決まった一覧はありません。一般的なタイムゾーンでは、名前は`zoneinfo`と同じです。

@@164@@

@@165@@

`UTC`タイムゾーンは`dateutil`では特別で、`dateutil.tz.tzutc`のインスタンスとして明示的に作る必要があることに注意してください。ほかのタイムゾーンのオブジェクトも、先に明示的に作れます。

@@166@@

タイムゾーン付きのpandasのオブジェクトを、あるタイムゾーンから別のタイムゾーンに変換するには、`tz_convert`メソッドを使います。

@@167@@

:::warning

タイムゾーンのライブラリの間での変換には注意してください。タイムゾーンによっては、ライブラリごとに定義が異なることがあります。これは、`US/Eastern`のような「標準的な」タイムゾーンより、珍しいタイムゾーンで問題になります。

:::

:::warning

タイムゾーンのライブラリのバージョンが異なると、タイムゾーンの定義が等しいとみなされないことがあるので注意してください。あるバージョンを使ってローカライズし、保存したデータを、別のバージョンで操作すると、問題が起こることがあります。このような場合の対処方法は、[こちら](doc:user_guide/io.html#io-hdf5-notes)を参照してください。

:::

:::warning

将来の時刻については、どのタイムゾーンのライブラリでも、タイムゾーン間（およびUTCとの間）の正しい変換を保証できないことに注意してください。タイムゾーンのUTCからのオフセットは、それぞれの政府によって変更されることがあるからです。

:::

内部では、すべてのタイムスタンプがUTCで保存されています。タイムゾーン付きの[[DatetimeIndex]]や[[Timestamp]]の値のフィールド（日、時、分など）は、そのタイムゾーンの現地時刻になります。ただし、UTCの値が同じタイムスタンプは、タイムゾーンが異なっていても、等しいとみなされます。

@@168@@

異なるタイムゾーンの[[Series]]の間で操作すると、データがUTCのタイムスタンプで位置合わせされ、UTCの[[Series]]になります。

@@169@@

タイムゾーンの情報を取り除くには、`tz_localize(None)`か`tz_convert(None)`を使います。`tz_localize(None)`は、タイムゾーンを取り除いて、現地時刻の表現にします。`tz_convert(None)`は、UTCに変換した後でタイムゾーンを取り除きます。

@@170@@

### fold {#fold}

曖昧な時刻について、pandasでは、キーワード専用引数foldを明示的に指定できます。夏時間のため、夏時間から標準時に移るときに、時計の上では同じ時刻が2回現れることがあります。foldは、日時のようなものが、時計が曖昧な時刻を指す1回目（0）と2回目（1）のどちらに対応するかを表します。foldは、タイムゾーンなしの`datetime.datetime`（詳しくは[datetimeのドキュメント](https://docs.python.org/ja/3/library/datetime.html)を参照）や[[Timestamp]]から作る場合と、成分から作る場合（下を参照）にだけ使えます。foldは、`zoneinfo`と`dateutil`のタイムゾーンで使えます。曖昧な日時の扱い方を直接制御する必要がある場合は、曖昧な日時をローカライズするときに[[Timestamp.tz_localize()]]を使うことをおすすめします。

@@171@@

### ローカライズするときの曖昧な時刻 {#ambiguous-times-when-localizing}

現地のタイムゾーンの夏時間（DST）により、1日のうちに同じ時刻が2回現れる（「時計が戻る」）ことがあるため、`tz_localize`は、タイムスタンプのUTCオフセットを決められないことがあります。次のオプションを使えます。

- `'raise'`：`ValueError`を送出する（デフォルトの動作）
- `'infer'`：タイムスタンプの単調性に基づいて、正しいオフセットを推測しようとする
- `'NaT'`：曖昧な時刻を`NaT`に置き換える
- `bool`：`True`は夏時間の時刻を、`False`は夏時間でない時刻を表す。時刻の並びには、`bool`の値の配列のようなものを使える

@@172@@

これは、曖昧な時刻（`'11/06/2011 01:00'`）があるので失敗します。

@@173@@

次のように指定して、これらの曖昧な時刻を処理します。

@@174@@

### ローカライズするときの存在しない時刻 {#nonexistent-times-when-localizing}

夏時間への移行によって現地時刻が1時間進み、存在しない現地時刻ができる（「時計が進む」）こともあります。存在しない時刻を含む時系列をローカライズするときの動作は、`nonexistent`引数で制御できます。次のオプションを使えます。

- `'raise'`：`ValueError`を送出する（デフォルトの動作）
- `'NaT'`：存在しない時刻を`NaT`に置き換える
- `'shift_forward'`：存在しない時刻を、最も近い実在の時刻まで進める
- `'shift_backward'`：存在しない時刻を、最も近い実在の時刻まで戻す
- timedeltaオブジェクト：存在しない時刻を、timedeltaの長さだけずらす

@@175@@

存在しない時刻をローカライズすると、デフォルトではエラーが送出されます。

@@176@@

存在しない時刻を`NaT`に変換するか、時刻をずらします。

@@177@@

### タイムゾーン付きのSeriesの操作 {#time-zone-series-operations}

タイムゾーン**なし**の値を持つ[[Series]]は、`datetime64[us]`のdtypeで表されます。

@@178@@

タイムゾーン**付き**の値を持つ[[Series]]は、`datetime64[us, tz]`のdtypeで表されます。`tz`はタイムゾーンです。

@@179@@

どちらの[[Series]]のタイムゾーンの情報も、`.dt`アクセサーで操作できます。[dtアクセサーの節](doc:user_guide/basics.html#basics-dt-accessors)を参照してください。

たとえば、タイムゾーンなしのタイムスタンプをローカライズし、タイムゾーン付きに変換するには、次のようにします。

@@180@@

タイムゾーンの情報は、`astype`メソッドでも操作できます。このメソッドは、異なるタイムゾーン付きのdtypeの間で変換できます。

@@181@@

:::note

`Series`で[[Series.to_numpy()]]を使うと、データのNumPy配列が返ります。NumPyは現在、タイムゾーンに対応していません（現地のタイムゾーンで*表示*はされますが）。そのため、タイムゾーン付きのデータでは、Timestampのオブジェクト配列が返ります。

@@182@@

デフォルトのobject dtypeは、ネイティブの`datetime64`の配列よりかなり遅く、多くのメモリを使います。性能を良くするには、`dtype`を明示的に渡します。

@@183@@

これは、UTCに変換してタイムゾーンを取り除き、ネイティブの`datetime64`の配列を返します。要素ごとのタイムゾーンの情報を保つ必要がある場合（たとえば、Seriesに戻す場合）は、`dtype=object`を明示的に使います。

@@184@@

:::
