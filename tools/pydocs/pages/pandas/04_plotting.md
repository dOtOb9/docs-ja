# pandasでグラフを作る

![DataFrameの.plot.*メソッドで、さまざまなグラフを作れる](./img/04_plot_overview.svg)

@@1@@

<details>
<summary>このチュートリアルで使うデータ：大気質のデータ</summary>

NO<sub>2</sub>についての大気質データを使います。[OpenAQ](https://openaq.org)が公開しているもので、[py-openaq](http://dhhagan.github.io/py-openaq/index.html)パッケージを使って取得しました。`air_quality_no2.csv`データセットには、パリ、アントワープ、ロンドンの測定局*FR04014*、*BETR801*、*London Westminster*のNO<sub>2</sub>の値が入っています。

[元データ](https://github.com/pandas-dev/pandas/tree/main/doc/data/air_quality_no2.csv)

</details>

@@2@@

:::note

`read_csv`関数に渡した`index_col=0`は、最初の（0番目の）列を`DataFrame`のインデックスにします。`parse_dates=True`は、その列の日付を[[Timestamp]]オブジェクトに変換します。

:::

> データをすばやく目で確かめたい。

@@3@@

`DataFrame`では、pandasはデフォルトで、数値データの列ごとに1本の折れ線を描きます。

> 表の列のうち、パリのデータだけをグラフにしたい。

@@4@@

特定の列をグラフにするには、[データの選択のチュートリアル](doc:getting_started/intro_tutorials/03_subset_data.html)の選択方法と、[[DataFrame.plot|plot()]]メソッドを組み合わせます。このように、[[DataFrame.plot|plot()]]メソッドは`Series`と`DataFrame`のどちらでも使えます。

> ロンドンとパリで測定されたNO<sub>2</sub>の値を、グラフで比べたい。

@@5@@

`plot`関数を使うと、デフォルトの`line`（折れ線）のほかにも、さまざまな種類のグラフでデータを描けます。標準的なPythonのコードで、使えるグラフのメソッドの一覧を見てみましょう。

@@6@@

:::note

IPythonやJupyter Notebookなど、多くの開発環境では、TABキーで使えるメソッドの一覧を表示できます。たとえば、`air_quality.plot.`に続けてTABを押します。

:::

その1つが[[DataFrame.plot.box()]]で、[箱ひげ図](https://ja.wikipedia.org/wiki/箱ひげ図)を描きます。`box`メソッドは、大気質の例のデータに適用できます。

@@7@@

:::info[ユーザーガイド]

デフォルトの折れ線グラフ以外のグラフについては、[対応しているグラフの種類](doc:user_guide/visualization.html#visualization-other)の節を参照してください。

:::

> 列ごとに別々のサブプロットに描きたい。

@@8@@

`plot`関数の`subplots`引数を使うと、データの列ごとに別々のサブプロットを作れます。pandasの各グラフ関数で使える組み込みのオプションは、一度見ておく価値があります。

:::info[ユーザーガイド]

そのほかの書式のオプションは、[グラフの書式](doc:user_guide/visualization.html#visualization-formatting)の節で説明しています。

:::

> できたグラフをさらに調整、拡張したり、保存したりしたい。

@@9@@

pandasが作るグラフのオブジェクトは、どれも[Matplotlib](https://matplotlib.org/)のオブジェクトです。Matplotlibにはグラフを調整するオプションがたくさんあります。pandasとMatplotlibのつながりを明示すると、Matplotlibのすべての機能をグラフに使えます。前の例では、この方法を使っています。

@@10@@

:::tip[覚えておくこと]

- `.plot.*`メソッドは、SeriesとDataFrameのどちらにも使える
- デフォルトでは、各列が別々の要素（折れ線、箱ひげ図など）として描かれる
- pandasで作ったグラフは、どれもMatplotlibのオブジェクトである

:::

:::info[ユーザーガイド]

pandasでのグラフ作成の全体像は、[可視化のページ](doc:user_guide/visualization.html#visualization)にあります。

:::
