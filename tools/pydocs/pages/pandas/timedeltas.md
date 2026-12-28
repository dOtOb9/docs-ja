# 時間差

時間差（timedelta）は時刻の差で、日、時間、分、秒などの単位で表します。正の値にも負の値にもなります。

`Timedelta`は`datetime.timedelta`のサブクラスで、同じように動作します。さらに、`np.timedelta64`型との互換性があり、独自の表現、解析、属性を数多く備えています。

## 解析 {#parsing}

`Timedelta`のスカラーは、[ISO 8601の期間](https://ja.wikipedia.org/wiki/ISO_8601#継続時間)の文字列を含む、さまざまな引数で作れます。

@@1@@

作成には、[DateOffset](doc:user_guide/timeseries.html#timeseries-offsets)（`Hour, Minute, Second, Milli, Micro, Nano`）も使えます。

@@2@@

さらに、スカラーどうしの演算の結果も、`Timedelta`のスカラーになります。

@@3@@

### to_timedelta {#to-timedelta}

トップレベルの`pd.to_timedelta`を使うと、時間差と認識できる形式や値のスカラー、配列、リスト、Seriesを、`Timedelta`型に変換できます。入力がSeriesならSeriesを、スカラーのようなものならスカラーを作り、それ以外の場合は`TimedeltaIndex`を出力します。

1つの文字列をTimedeltaとして解析できます。

@@4@@

文字列のリストや配列も解析できます。

@@5@@

入力が数値の場合は、`unit`キーワード引数でTimedeltaの単位を指定します。

@@6@@

:::warning

文字列または文字列の配列を入力として渡した場合、`unit`キーワード引数は無視されます。単位のない文字列を渡した場合は、デフォルトの単位であるナノ秒とみなされます。

:::

### Timedeltaの制限 {#timedelta-limitations}

[[Timedelta]]は64ビット整数で時間を表すので、表せる範囲は、選んだ分解能（`unit`）によって決まります。クラスの属性[[Timedelta.min]]、[[Timedelta.max]]、[[Timedelta.resolution]]は、デフォルトでナノ秒の場合の制限を示します。

@@7@@

[[Timedelta]]の*インスタンス*では、同じ属性が、そのインスタンスの分解能の限界と刻み幅を示します。

@@8@@

異なる分解能は、[[Timedelta.as_unit()]]で互いに変換できます。

## 操作 {#operations}

SeriesやDataFrameを演算でき、`datetime64[ns]`のSeriesや`Timestamp`の引き算で、`timedelta64[ns]`のSeriesを作れます。

@@9@@

`timedelta64[ns]`のSeriesとスカラーの演算は次のとおりです。

@@10@@

`NaT`の値を含む時間差のSeriesにも対応しています。

@@11@@

日時と同じように、`np.nan`を使って要素を`NaT`に設定できます。

@@12@@

オペランドの順序は逆でもかまいません（1つのオブジェクトとSeriesの演算）。

@@13@@

フレームでは、`min, max`と、対応する`idxmin, idxmax`の操作を使えます。

@@14@@

`min, max, idxmin, idxmax`の操作は、Seriesでも使えます。スカラーの結果は`Timedelta`になります。

@@15@@

時間差にはfillnaを使えます。時間差を渡すと、特定の値で埋められます。

@@16@@

`Timedelta`では、符号の反転、掛け算、`abs`もできます。

@@17@@

## 集約 {#reductions}

`timedelta64[ns]`の数値の集約は、`Timedelta`オブジェクトを返します。いつものように、`NaT`は評価の際に飛ばされます。

@@18@@

## 頻度の変換 {#frequency-conversion}

TimedeltaのSeries、`TimedeltaIndex`、`Timedelta`は、astypeで特定の時間差のdtypeに変換すると、ほかの頻度に変換できます。

@@19@@

対応している「s」、「ms」、「us」、「ns」以外のtimedelta64の分解能では、代わりに別の時間差オブジェクトで割る方法があります。NumPyのスカラーによる割り算は真の除算ですが、astypeは切り捨て除算と同じであることに注意してください。

@@20@@

`timedelta64[ns]`のSeriesを、整数や整数のSeriesで割ったり掛けたりすると、dtypeが`timedelta64[ns]`の別のSeriesになります。

@@21@@

<Anchor id="timedeltas-unit-preserving-arithmetic" />

数値を掛けたり、数値で割ったりしても、オペランドの時間差の分解能（`unit`）は保たれます。結果がその単位の整数倍でない場合、端数は0に向かって切り捨てられます。そのため、粗い分解能では、気づかないうちに精度が失われることがあります。

@@22@@

端数が重要な場合は、演算の前に[[Timedelta.as_unit()]]か[[Series.dt.as_unit()]]でより細かい分解能に変換するか、切り捨て除算（`//`）を使って丸めを明示してください。

@@23@@

分解能の異なる、時間差のようなオペランドや日時のようなオペランドの足し算と引き算は、2つの分解能のうち細かいほうを返します。そのため、これらの演算では精度は失われません。

@@24@@

`timedelta64[ns]`のSeriesをスカラーの`Timedelta`で丸めて割る（切り捨て除算をする）と、整数のSeriesになります。

@@25@@

別の時間差のようなものや数値の引数との演算では、`Timedelta`のmod（%）とdivmodの操作が定義されています。

@@26@@

## 属性 {#attributes}

`days,seconds,microseconds,nanoseconds`属性を使って、`Timedelta`や`TimedeltaIndex`のさまざまな要素に直接アクセスできます。これらは`datetime.timedelta`が返す値と同じです。たとえば、`.seconds`属性は0以上1日未満の秒数を表します。値の符号は、`Timedelta`の符号に従います。

これらの操作には、`Series`の`.dt`プロパティからも直接アクセスできます。

:::note

これらの属性は、`Timedelta`の表示される値では**ない**ことに注意してください。表示される値を取り出すには、`.components`を使います。

:::

`Series`の場合は次のとおりです。

@@27@@

スカラーの`Timedelta`では、項目の値に直接アクセスできます。

@@28@@

`.components`プロパティを使うと、時間差を要素に分けた形にアクセスできます。`Series`と同じようなインデックスを持つ`DataFrame`が返ります。これらは、`Timedelta`の*表示される*値です。

@@29@@

`.isoformat`メソッドを使うと、`Timedelta`を[ISO 8601の期間](https://ja.wikipedia.org/wiki/ISO_8601#継続時間)の文字列に変換できます。

@@30@@

## TimedeltaIndex {#timedeltaindex}

時間差のインデックスを作るには、[[TimedeltaIndex]]か[[timedelta_range()]]コンストラクターを使います。

`TimedeltaIndex`には、文字列のようなもの、`Timedelta`、`timedelta`、`np.timedelta64`オブジェクトを渡せます。`np.nan/pd.NaT/nat`を渡すと、欠損値になります。

@@31@@

文字列「infer」を渡すと、作成時に推測された頻度を、インデックスの頻度に設定できます。

@@32@@

### 時間差の範囲の生成 {#generating-ranges-of-time-deltas}

[[date_range()]]と同じように、[[timedelta_range()]]を使って、規則的な範囲の`TimedeltaIndex`を作れます。`timedelta_range`のデフォルトの頻度は暦日です。

@@33@@

`timedelta_range`では、`start`、`end`、`periods`のさまざまな組み合わせを使えます。

@@34@@

`freq`引数には、さまざまな[頻度の別名](doc:user_guide/timeseries.html#timeseries-offset-aliases)を渡せます。

@@35@@

`start`、`end`、`periods`を指定すると、`start`から`end`まで（両端を含む）の等間隔の時間差の範囲が作られます。結果の`TimedeltaIndex`の要素数は`periods`になります。

@@36@@

### TimedeltaIndexの使用 {#using-the-timedeltaindex}

ほかの日時のようなインデックスである`DatetimeIndex`や`PeriodIndex`と同じように、`TimedeltaIndex`をpandasのオブジェクトのインデックスとして使えます。

@@37@@

選択も同じように働き、文字列のようなものやスライスは変換されます。

@@38@@

さらに、文字列の一部で選択すると、範囲が推測されます。

@@39@@

### 操作 {#timedeltaindex-operations}

最後に、`TimedeltaIndex`と`DatetimeIndex`の間では、NaTを保つ特定の組み合わせの操作ができます。

@@40@@

### 変換 {#conversions}

上の`Series`での頻度の変換と同じように、これらのインデックスを変換して別のIndexにできます。

@@41@@

スカラー型の演算も使えます。*異なる*種類のインデックスが返ることがあります。

@@42@@

## リサンプリング {#resampling}

[時系列のリサンプリング](doc:user_guide/timeseries.html#timeseries-resampling)と同じように、`TimedeltaIndex`でリサンプリングできます。

@@43@@
