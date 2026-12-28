# 時系列データを簡単に扱う

@@1@@

<details>
<summary>このチュートリアルで使うデータ：大気質のデータ</summary>

NO<sub>2</sub>と、2.5マイクロメートル未満の粒子状物質についての大気質データを使います。[OpenAQ](https://openaq.org)が公開しているもので、[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使ってダウンロードしました。`air_quality_no2_long.csv`データセットには、パリ、アントワープ、ロンドンの測定局*FR04014*、*BETR801*、*London Westminster*のNO<sub>2</sub>の値が入っています。

[元データ](https://github.com/pandas-dev/pandas/tree/main/doc/data/air_quality_no2_long.csv)

</details>

@@2@@

@@3@@

## pandasの日時プロパティを使う {#using-pandas-datetime-properties}

> `datetime`列の日付を、プレーンテキストではなく日時オブジェクトとして扱いたい。

@@4@@

最初、`datetime`の値は文字列なので、日時の操作（年や曜日の抽出など）はできません。`to_datetime`関数を適用すると、pandasが文字列を解釈し、日時（つまり`datetime64[us, UTC]`）オブジェクトに変換します。pandasでは、標準ライブラリの`datetime.datetime`に似たこの日時オブジェクトを、[[Timestamp|pandas.Timestamp]]と呼びます。

:::note

多くのデータセットでは、列のどれかに日時の情報が入っています。[[read_csv()|pandas.read_csv()]]や[[read_json()|pandas.read_json()]]などの入力関数では、`parse_dates`引数に、Timestampとして読み込む列のリストを渡すと、データを読み込むときに日付に変換できます。

@@5@@

:::

[[Timestamp|pandas.Timestamp]]オブジェクトはなぜ便利なのでしょうか。いくつかの例で説明します。

> 扱っている時系列データセットの、最初と最後の日付は？

@@6@@

日時に[[Timestamp|pandas.Timestamp]]を使うと、日付の情報で計算したり、比較したりできます。そのため、時系列の長さを求められます。

@@7@@

結果は[[Timedelta|pandas.Timedelta]]オブジェクトです。Pythonの標準ライブラリの`datetime.timedelta`に似ていて、時間の長さを表します。

:::info[ユーザーガイド]

pandasが対応しているさまざまな時間の概念は、[時間に関する概念](doc:user_guide/timeseries.html#timeseries-overview)の節で説明しています。

:::

> 測定した月だけを含む新しい列を`DataFrame`に追加したい。

@@8@@

日付に`Timestamp`オブジェクトを使うと、pandasの時間に関する多くのプロパティを使えます。たとえば`month`のほか、`year`や`quarter`などです。これらのプロパティには、すべて`dt`アクセサーでアクセスできます。

:::info[ユーザーガイド]

日付のプロパティの一覧は、[日時の構成要素の表](doc:user_guide/timeseries.html#timeseries-components)にあります。日時のプロパティを返す`dt`アクセサーについては、[dtアクセサー](doc:user_guide/basics.html#basics-dt-accessors)の節で詳しく説明しています。

:::

> 各測定局の、曜日ごとのNO<sub>2</sub>の平均濃度は？

@@9@@

[統計量の計算のチュートリアル](doc:getting_started/intro_tutorials/06_calculate_statistics.html)で紹介した、`groupby`による分割-適用-結合のパターンを覚えていますか？ここでは、**曜日ごと**、**測定局ごと**に、統計量（NO<sub>2</sub>の平均など）を計算したいのです。曜日でグループ化するために、pandasの`Timestamp`の日時プロパティ`day_of_week`（月曜が0、日曜が6）を使います。これも`dt`アクセサーでアクセスできます。測定局と曜日の両方でグループ化すると、それぞれの組み合わせについて平均を計算できます。

:::danger

これらの例では非常に短い時系列を使っているので、分析の結果は長期的な傾向を代表するものではありません！

:::

> すべての測定局を合わせた時系列について、1日の中での典型的なNO<sub>2</sub>の変化をグラフにしたい。つまり、1日の各時刻の平均値は？

@@10@@

前の例と同じように、**1日の各時刻について**統計量（NO<sub>2</sub>の平均など）を計算したいので、ここでも分割-適用-結合の方法を使えます。この場合は、pandasの`Timestamp`の日時プロパティ`hour`を使います。これも`dt`アクセサーでアクセスできます。

## インデックスとしての日時 {#datetime-as-index}

[表の形を変えるチュートリアル](doc:getting_started/intro_tutorials/07_reshape_table_layout.html)では、[[pivot()]]を使って、各測定局の測定値を別々の列にしました。

@@11@@

:::note

データをピボットすると、日時の情報が表のインデックスになりました。一般に、列をインデックスにするには`set_index`関数を使います。

:::

日時のインデックス（つまり`DatetimeIndex`）を使うと、強力な機能を利用できます。たとえば、時系列のプロパティを得るのに`dt`アクセサーは不要で、インデックスから直接プロパティを使えます。

@@12@@

ほかにも、期間の一部を簡単に選択できることや、グラフの時間軸が調整されることなどの利点があります。手元のデータで試してみましょう。

> 5月20日から5月21日の終わりまでの、各測定局のNO<sub>2</sub>の値をグラフにしたい。

@@13@@

`DatetimeIndex`では、**日時として解釈できる文字列**を渡して、データの特定の部分を選択できます。

:::info[ユーザーガイド]

`DatetimeIndex`と、文字列によるスライスについて詳しくは、[時系列のインデックス指定](doc:user_guide/timeseries.html#timeseries-datetimeindex)の節を参照してください。

:::

## 時系列を別の頻度にリサンプリングする {#resample-a-time-series-to-another-frequency}

> 現在の1時間ごとの時系列の値を、各測定局の月ごとの最大値に集約したい。

@@14@@

日時のインデックスを持つ時系列データの非常に強力な機能が、時系列を別の頻度に変換する[[Series.resample()|resample()]]です（たとえば、1秒ごとのデータを5分ごとのデータに変換します）。

[[Series.resample()|resample()]]メソッドは、groupby操作に似ています。

- 目的の頻度を表す文字列（`M`、`5H`など）を使って、時間をもとにグループ化する
- `mean`や`max`などの集約関数が必要である

:::info[ユーザーガイド]

時系列の頻度を表す別名の一覧は、[オフセットの別名の一覧表](doc:user_guide/timeseries.html#timeseries-offset-aliases)にあります。

:::

時系列の頻度が定義されている場合は、`freq`属性で確認できます。

@@15@@

> 各測定局の、NO<sub>2</sub>の1日の平均値をグラフにしたい。

@@16@@

:::info[ユーザーガイド]

時系列の`resample`の機能について詳しくは、[リサンプリング](doc:user_guide/timeseries.html#timeseries-resampling)の節を参照してください。

:::

:::tip[覚えておくこと]

- 日付を表す有効な文字列は、`to_datetime`関数や、読み込み関数の機能で日時オブジェクトに変換できる
- pandasの日時オブジェクトでは、計算、論理演算、`dt`アクセサーによる便利な日付のプロパティを使える
- `DatetimeIndex`には、これらの日付のプロパティがあり、便利なスライスができる
- `resample`は、時系列の頻度を変える強力なメソッドである

:::

:::info[ユーザーガイド]

時系列の全体像は、[時系列と日付の機能](doc:user_guide/timeseries.html#timeseries)のページにあります。

:::
