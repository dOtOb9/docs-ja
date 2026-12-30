# 表の可視化

この節では、[[io.formats.style.Styler|Styler]]クラスを使った、表形式のデータの可視化を紹介します。グラフによる可視化については、[グラフによる可視化](doc:user_guide/visualization.html)を参照してください。この文書はJupyter Notebookとして書かれていて、[こちら](https://nbviewer.org/github/pandas-dev/pandas/blob/main/doc/source/user_guide/style.ipynb)で閲覧またはダウンロードできます。

## Stylerオブジェクトと表示のカスタマイズ {#styler-object-and-customising-the-display}

スタイルの設定と出力の表示のカスタマイズは、DataFrameのデータを処理した**後**に行ってください。DataFrameをさらに変更しても、Stylerは動的には更新**されません**。`DataFrame.style`属性は、[[io.formats.style.Styler|Styler]]オブジェクトを返すプロパティです。このオブジェクトには`_repr_html_`メソッドが定義されているので、Jupyter Notebookでは自動的に描画されます。

Stylerは、大きなデータにも使えますが、主に小さなデータ向けに設計されています。現在、次の形式に出力できます。

- HTML
- LaTeX
- 文字列（とその延長としてのCSV）
- Excel
- （JSONは現在使えません）

このうち最初の3つには、出力の書式を設定し、カスタマイズするための表示用のメソッドがあります。これには次のものがあります。

- [[io.formats.style.Styler.format|.format()]]と[[io.formats.style.Styler.format_index|.format_index()]]を使った、値、インデックス、列のヘッダーの書式設定
- [[io.formats.style.Styler.relabel_index|.relabel_index()]]を使った、インデックスや列のヘッダーのラベルの変更
- [[io.formats.style.Styler.hide|.hide()]]を使った、特定の列、インデックスや列のヘッダー、インデックスの名前の非表示
- [[io.formats.style.Styler.concat|.concat()]]を使った、似たDataFrameの連結

## 表示の書式設定 {#formatting-the-display}

### 値の書式設定 {#formatting-values}

[[io.formats.style.Styler|Styler]]は、データの値でもインデックスや列のヘッダーでも、*表示*する値と*実際*の値を区別します。表示する値は、各セルに文字列として出力されます。これを制御するには、[[io.formats.style.Styler.format|.format()]]メソッドと[[io.formats.style.Styler.format_index|.format_index()]]メソッドを使い、[書式指定文字列](https://docs.python.org/ja/3/library/string.html#format-specification-mini-language)か、1つの値を受け取って文字列を返す呼び出し可能オブジェクトに従って操作します。これは、表全体、インデックス、個々の列、MultiIndexのレベルに対して定義できます。インデックスの名前を上書きすることもできます。

さらに、format関数には、浮動小数点数の書式設定を助ける**precision**引数、ほかのロケールに対応するための**decimal**と**thousands**の区切り文字、欠損データを表示するための**na_rep**引数、安全なHTMLや安全なLaTeXの表示を助ける**escape**引数と**hyperlinks**引数があります。デフォルトの書式設定は、`styler.format.precision`などのpandasのグローバルオプションに従うように設定されていて、`with pd.option_context('format.precision', 2):`を使って制御できます。

@@1@@

Stylerを使って表示を操作する機能が便利なのは、インデックスとデータの値をほかの目的のためにそのまま保つことで、より自由に制御できるからです。好きなように表示するために、DataFrameを上書きする必要はありません。次は、インデックス参照と計算には元のデータを使いながら、書式設定の関数を使う、より総合的な例です。

@@2@@

@@3@@

### データの非表示 {#hiding-data}

インデックスと列のヘッダーは、完全に非表示にできます。また、除きたい行や列を選択することもできます。どちらも同じメソッドで行います。

引数なしで[[io.formats.style.Styler.hide|.hide()]]を呼び出すと、インデックスが描画されなくなります。これは、インデックスが整数の場合に便利です。同じように、ほかの引数なしで[[io.formats.style.Styler.hide|.hide(axis="columns")]]を呼び出すと、列のヘッダーを非表示にできます。

同じ[[io.formats.style.Styler.hide|.hide()]]メソッドを呼び出し、`subset`引数に、行/列のラベル、リストのようなもの、または行/列のラベルのスライスを渡すと、特定の行や列が描画されなくなります。

非表示にしても、CSSクラスの整数の並びは変わりません。たとえば、DataFrameの最初の2列を非表示にした場合、`col0`と`col1`は単に無視されるので、列のクラスの番号は`col2`から始まります。

@@4@@

この機能を逆にして、**表示する**ものを指定するには、非表示にする項目のリストを組み立てるのが最善です。

@@5@@

### DataFrameの出力の連結 {#concatenating-dataframe-outputs}

2つ以上のStylerは、同じ列を持っていれば連結できます。これは、DataFrameの要約統計量を示すのにとても便利で、DataFrame.aggと組み合わせてよく使われます。

連結するオブジェクトはStylerなので、下に示すように、それぞれ独立してスタイルを設定でき、連結してもそれらのスタイルは保たれます。

@@6@@

## StylerオブジェクトとHTML {#styler-object-and-html}

[[io.formats.style.Styler|Styler]]は、もともと、HTMLの幅広い書式設定のオプションに対応するために作られました。HTMLの出力では、HTMLの`<table>`を作り、CSSのスタイル言語を使って、色、フォント、罫線、背景などの多くの要素を操作します。HTMLの表のスタイル設定について詳しくは、[こちら](https://www.w3schools.com/html/html_tables.asp)を参照してください。これにより、そのままでも高い柔軟性があり、ウェブ開発者がDataFrameを既存のユーザーインターフェースのデザインに組み込むこともできます。

下にデフォルトの出力を示します。これは、DataFrameの標準のHTML表現とよく似ています。しかし、まだスタイルを作っていなくても、このHTMLでは、すでに各セルにいくつかのCSSクラスが付いています。これらは、[[io.formats.style.Styler.to_html|.to_html()]]メソッドを呼び出すと確認できます。このメソッドは、生のHTMLを文字列で返すので、さらに処理したり、ファイルに追加したりするのに便利です。詳しくは[CSSとHTMLの詳細](#more-about-css-and-html)を参照してください。この節では、このデフォルトの出力を、より伝わりやすいDataFrameの出力に変える手順も説明します。たとえば、次のような`s`を組み立てる方法です。

@@7@@

@@8@@

最初の手順として、DataFrameからStylerオブジェクトを作り、[[io.formats.style.Styler.hide|.hide()]]で不要な列を非表示にして、目的の範囲を選択します。

@@9@@

## スタイルを追加するメソッド {#methods-to-add-styles}

[[io.formats.style.Styler|Styler]]に独自のCSSスタイルを追加するには、**主に3つの方法**があります。

- [[io.formats.style.Styler.set_table_styles|.set_table_styles()]]を使って、指定した内部CSSで表の広い範囲を制御します。表のスタイルでは、表のすべての部分を個別に制御するCSSのセレクターとプロパティを柔軟に追加できますが、個々のセルの指定には扱いにくいものです。また、表のスタイルはExcelに書き出せないことに注意してください。
- [[io.formats.style.Styler.set_td_classes|.set_td_classes()]]を使って、外部のCSSクラスをデータセルに直接結び付けるか、[[io.formats.style.Styler.set_table_styles|.set_table_styles()]]で作った内部のCSSクラスを結び付けます。[こちら](#setting-classes-and-linking-to-external-css)を参照してください。これらは、列のヘッダーの行やインデックスには使えず、Excelにも書き出されません。
- [[io.formats.style.Styler.apply|.apply()]]関数と[[io.formats.style.Styler.map|.map()]]関数を使って、特定のデータセルに内部CSSを直接追加します。[こちら](#styler-functions)を参照してください。v1.4.0以降は、列のヘッダーの行やインデックスに直接作用するメソッドの[[io.formats.style.Styler.apply_index|.apply_index()]]と[[io.formats.style.Styler.map_index|.map_index()]]もあります。Excelに書き出されるスタイルを追加するのは、これらのメソッドだけであることに注意してください。これらのメソッドは、[[DataFrame.apply()]]や[[DataFrame.map()]]と同じように動作します。

## 表のスタイル {#table-styles}

表のスタイルは、列のヘッダーとインデックスを含む、表のすべての部分を個別に制御できるほど柔軟です。しかし、個々のデータセルや、あらゆる種類の条件付き書式のために入力するのは煩雑なことがあります。そのため、表のスタイルは、行全体や列全体を一度に設定するような、広い範囲のスタイル設定に使うことを勧めます。

表のスタイルは、全体に共通するホバーの機能を作る場合のように、表全体に一度に適用できる機能を制御するためにも使います。`:hover`擬似セレクターや、そのほかの擬似セレクターは、この方法でだけ使えます。

次のような、CSSのセレクターとプロパティ（属性と値の組）の通常の書き方を再現するとします。

```css
tr:hover {
  background-color: #ffff99;
}
```

[[io.formats.style.Styler.set_table_styles|.set_table_styles()]]にスタイルを渡すのに必要な形式は、それぞれCSSのセレクターとCSSのプロパティを持つ、辞書のリストです。プロパティは、2要素のタプルのリストか、通常のCSS文字列にできます。例を示します。

@@10@@

次に、表の特定の部分を対象とするスタイルをもう少し追加します。ここでは注意が必要です。*メソッドを連鎖*しているので、既存のスタイルを`overwrite`（上書き）**しない**ように、メソッドに明示的に指示する必要があります。

@@11@@

便利な方法として（*バージョン1.2.0以降*）、行または列のキーを含む**辞書**を[[io.formats.style.Styler.set_table_styles|.set_table_styles()]]に渡すこともできます。内部では、Stylerは、キーの位置を調べ、必要に応じて、与えられたCSSのセレクターに、対応する`.col<m>`または`.row<n>`クラスを追加するだけです。

@@12@@

## クラスの設定と外部CSSとの結び付け {#setting-classes-and-linking-to-external-css}

ウェブサイトを設計したことがあれば、その中の表とセルのオブジェクトのスタイルを制御する外部のCSSファイルを、おそらくすでに持っているでしょう。すべてのCSSをpythonの中に複製する（そして保守の作業も重複させる）よりも、これらの既存のファイルを使いたいことがあります。

### 表の属性 {#table-attributes}

[[io.formats.style.Styler.set_table_attributes|.set_table_attributes()]]を使うと、主となる`<table>`に`class`をとても簡単に追加できます。このメソッドでは、インラインスタイルも付けられます。詳しくは[CSSの階層](#css-hierarchies)を参照してください。

@@13@@

### データセルのCSSクラス {#data-cell-css-classes}

*バージョン1.2.0で追加*

[[io.formats.style.Styler.set_td_classes|.set_td_classes()]]メソッドは、元の[[io.formats.style.Styler|Styler]]のDataFrameと一致するインデックスと列を持つDataFrameを受け取ります。そのDataFrameには、個々のデータセル（`<table>`の`<td>`要素）に追加するCSSクラスの文字列が入ります。ここでは、外部のCSSを使わず、内部でクラスを作り、表のスタイルに追加します。罫線の追加は、[ツールチップの節](#tooltips-and-captions)まで取っておきます。

@@14@@

## Stylerの関数 {#styler-functions}

### データへの作用 {#acting-on-data}

スタイルの関数を渡すには、次のメソッドを使います。どちらのメソッドも、関数（とほかのいくつかのキーワード引数）を受け取り、それを特定の方法でDataFrameに適用して、CSSのスタイルを描画します。

- [[io.formats.style.Styler.map|.map()]]（要素ごと）：1つの値を受け取り、CSSの属性と値の組の文字列を返す関数を受け取ります。
- [[io.formats.style.Styler.apply|.apply()]]（列/行/表ごと）：SeriesかDataFrameを受け取り、同じ形状のSeries、DataFrame、またはnumpy配列を返す関数を受け取ります。返されるものの各要素は、CSSの属性と値の組の文字列です。このメソッドは、`axis`キーワード引数に応じて、DataFrameの各列または各行を1つずつ、または表全体を一度に渡します。列ごとの場合は`axis=0`、行ごとの場合は`axis=1`、表全体を一度に処理する場合は`axis=None`を使います。

このメソッドは、複数の複雑な論理をデータセルに適用するのに強力です。これを示すために、新しいDataFrameを作ります。

@@15@@

たとえば、値が負の場合にテキストに色を付ける関数を作り、無視できるほど小さい値のセルを部分的に薄くする関数と連鎖できます。これは各要素を順に見るので、`map`を使います。

@@16@@

行、列、DataFrame全体の最大値を強調表示する関数も作れます。この場合は`apply`を使います。下では、列の最大値を強調表示します。

@@17@@

同じ関数を異なる軸に使えます。ここでは、DataFrameの最大値を紫で、行の最大値をピンクで強調表示します。

@@18@@

この最後の例は、一部のスタイルがほかのスタイルで上書きされる様子を示しています。一般に、最後に適用したスタイルが有効になりますが、詳しくは[CSSの階層の節](#css-hierarchies)を参照してください。これらのスタイルを、DataFrameのより細かい部分に適用することもできます。詳しくは、[部分的なスライスの節](#finer-control-with-slicing)を参照してください。

クラスだけを使って、この機能の一部を再現することもできますが、より煩雑になることがあります。[最適化の項目3](#set-classes-instead-of-using-styler-functions)を参照してください。

:::tip[デバッグのヒント]

スタイルの関数をうまく書けない場合は、`DataFrame.apply`に渡してみてください。内部では、`Styler.apply`は`DataFrame.apply`を使うので、結果は同じになるはずです。`DataFrame.apply`を使うと、目的の関数が各セルに出力するCSS文字列を調べられます。

:::

### インデックスと列のヘッダーへの作用 {#acting-on-the-index-and-column-headers}

ヘッダーに対しても、次のメソッドを使って同じように適用できます。

- [[io.formats.style.Styler.map_index|.map_index()]]（要素ごと）：1つの値を受け取り、CSSの属性と値の組の文字列を返す関数を受け取ります。
- [[io.formats.style.Styler.apply_index|.apply_index()]]（レベルごと）：Seriesを受け取り、同じ形状のSeriesまたはnumpy配列を返す関数を受け取ります。返されるものの各要素は、CSSの属性と値の組の文字列です。このメソッドは、Indexの各レベルを1つずつ渡します。インデックスのスタイルを設定するには`axis=0`を、列のヘッダーのスタイルを設定するには`axis=1`を使います。

`MultiIndex`の`level`を選択できますが、現在、これらのメソッドでは、同じような`subset`の適用はできません。

@@19@@

## ツールチップとキャプション {#tooltips-and-captions}

表のキャプションは、[[io.formats.style.Styler.set_caption|.set_caption()]]メソッドで追加できます。キャプションに関するCSSは、表のスタイルを使って制御できます。

@@20@@

ツールチップの追加（*バージョン1.3.0以降*）には、[[io.formats.style.Styler.set_tooltips|.set_tooltips()]]メソッドを使います。データセルにCSSクラスを追加するのと同じように、共通するインデックスと列を持つ、文字列のDataFrameを指定します。標準のデフォルトがあるので、ツールチップの`css_class`の名前やcssの`props`を指定する必要はありませんが、見た目をもっと制御したい場合は指定できます。

@@21@@

この表に残された作業は、読み手の注意をツールチップに引くための、強調表示の罫線を追加することだけです。前と同じように、表のスタイルを使って内部のCSSクラスを作ります。**クラスを設定すると必ず上書きされる**ので、前のクラスも必ず追加する必要があります。

@@22@@

## スライスによる細かい制御 {#finer-control-with-slicing}

これまでに示した`Styler.apply`関数と`Styler.map`関数の例では、`subset`引数を使いませんでした。これは、高い柔軟性をもたらす便利な引数です。特定の行や列にスタイルを適用でき、その論理を`style`関数の中に書く必要がありません。

`subset`に渡した値は、DataFrameのスライスと似た動作をします。

- スカラーは、列のラベルとして扱われます
- リスト（またはSeriesやNumPy配列）は、複数の列のラベルとして扱われます
- タプルは、`(row_indexer, column_indexer)`として扱われます

最後の場合のタプルを組み立てるには、`pd.IndexSlice`を使うとよいでしょう。この機能を示すために、MultiIndexを持つDataFrameを作ります。

@@23@@

subsetを使って、3列目と4列目の最大値を赤いテキストで強調表示します。スライスした部分の領域は黄色で強調表示します。

@@24@@

上で提案したように`IndexSlice`と組み合わせると、両方の次元にわたって、より柔軟に選択できます。

@@25@@

`axis=1`とともに使うと、行の一部を選択する柔軟性も得られます。

@@26@@

**条件による絞り込み**もできます。

列1と列3の合計が-2.0より小さい場合にだけ、列2と列4の最大値を強調表示したいとします（実質的に行`(:,'r2')`を除きます）。

@@27@@

:::note[訳注]

データは乱数なので、条件に合う行は実行するたびに変わります。この例では、`r1`の行が条件に合っています。

:::

現在は、ラベルによるスライスだけに対応しています。位置によるスライスと、呼び出し可能オブジェクトには対応していません。

スタイルの関数が`subset`か`axis`のキーワード引数を使う場合は、関数を`functools.partial`で包み、そのキーワードを部分適用するとよいでしょう。

```python
my_func2 = functools.partial(my_func, subset=42)
```

## 最適化 {#optimization}

一般に、小さな表やほとんどの場合では、描画されるHTMLを最適化する必要はなく、あまり勧めません。検討する価値があるのは、次の2つの場合です。

- 非常に大きなHTMLの表を描画し、スタイルを設定する場合。特定のブラウザーでは性能の問題があります。
- `Styler`を使ってオンラインのユーザーインターフェースの一部を動的に作り、ネットワークの性能を改善したい場合。

ここでは、次の手順を実施することを勧めます。

### 1. UUIDとcell_idsの削除 {#remove-uuid-and-cell-ids}

`uuid`を無視し、`cell_ids`を`False`に設定します。これにより、不要なHTMLを避けられます。

:::warning[最適でない例]

@@28@@

:::

:::tip[よりよい例]

@@29@@

:::

### 2. 表のスタイルの使用 {#use-table-styles}

可能な場合は（たとえば、すべてのセル、行、列を一度に設定する場合は）、表のスタイルを使ってください。CSSは、ほとんどの場合、ほかの形式より効率的だからです。

:::warning[最適でない例]

@@30@@

:::

:::tip[よりよい例]

@@31@@

:::

### 3. Stylerの関数の代わりにクラスを設定する {#set-classes-instead-of-using-styler-functions}

多くのセルに同じスタイルを適用する大きなDataFrameでは、スタイルをセルに直接適用するよりも、スタイルをクラスとして宣言し、それらのクラスをデータセルに適用するほうが効率的なことがあります。ただし、最適化を気にしない場合は、Stylerの関数のAPIを使うほうがおそらく簡単です。

:::warning[最適でない例]

@@32@@

:::

:::tip[よりよい例]

@@33@@

:::

### 4. ツールチップを使わない {#don-t-use-tooltips}

ツールチップが動作するには`cell_ids`が必要で、*すべての*データセルに対して余分なHTML要素が生成されます。

### 5. 1バイトも無駄にできない場合は文字列の置き換えを使う {#if-every-byte-counts-use-string-replacement}

デフォルトのcssの辞書を置き換えると、不要なHTMLを取り除いたり、デフォルトのクラス名を短くしたりできます。CSSについては、[下](#more-about-css-and-html)でもう少し詳しく説明しています。

@@34@@

@@35@@

## 組み込みのスタイル {#builtin-styles}

一部のスタイル設定の関数はよく使われるので、自分で書いて適用しなくても済むように、`Styler`に「組み込んで」あります。現在、このような関数には次のものがあります。

- [[io.formats.style.Styler.highlight_null|.highlight_null]]：欠損データを見つけるために使います。
- [[io.formats.style.Styler.highlight_min|.highlight_min]]と[[io.formats.style.Styler.highlight_max|.highlight_max]]：データの両端の値を見つけるために使います。
- [[io.formats.style.Styler.highlight_between|.highlight_between]]と[[io.formats.style.Styler.highlight_quantile|.highlight_quantile]]：データの中の階級を見つけるために使います。
- [[io.formats.style.Styler.background_gradient|.background_gradient]]：セル自身の値、またはほかの値に基づき、数値の尺度でセルを強調表示する柔軟なメソッドです。
- [[io.formats.style.Styler.text_gradient|.text_gradient]]：セル自身の値、またはほかの値に基づき、数値の尺度でテキストを強調表示する、同じようなメソッドです。
- [[io.formats.style.Styler.bar|.bar]]：セルの背景に小さなグラフを表示します。

各関数の個別のドキュメントには、引数の例がさらに載っていることがよくあります。

### 欠損値の強調表示 {#highlight-null}

@@36@@

### 最小値と最大値の強調表示 {#highlight-min-or-max}

@@37@@

### 範囲内の値の強調表示 {#highlight-between}

このメソッドは、浮動小数点数の範囲を受け付けます。インデックスが一致していれば、NumPy配列やSeriesも受け付けます。

@@38@@

### 分位数の強調表示 {#highlight-quantile}

最も高い、または最も低いパーセンタイルの値を見つけるのに便利です。

@@39@@

### 背景のグラデーションとテキストのグラデーション {#background-gradient-and-text-gradient}

`background_gradient`メソッドと`text_gradient`メソッドを使うと、「ヒートマップ」を作れます。これらにはmatplotlibが必要です。ここでは、きれいなカラーマップを得るために[Seaborn](https://seaborn.pydata.org/)を使います。

@@40@@

@@41@@

[[io.formats.style.Styler.background_gradient|.background_gradient]]と[[io.formats.style.Styler.text_gradient|.text_gradient]]には、グラデーションと色をカスタマイズするためのキーワード引数がいくつもあります。ドキュメントを参照してください。

### プロパティの設定 {#set-properties}

スタイルが実際には値に依存しない場合は、`Styler.set_properties`を使います。これは、すべてのセルに対して関数が同じプロパティを返す場合の、`.map`の簡単なラッパーにすぎません。

@@42@@

### 棒グラフ {#bar-charts}

DataFrameに「棒グラフ」を含められます。

@@43@@

追加のキーワード引数を使うと、中央揃えと位置をもっと細かく制御できます。また、小さい値と大きい値を強調表示する`[color_negative, color_positive]`のリストや、matplotlibのカラーマップを渡せます。

例として、新しい`align`オプションを使い、限界を決める`vmin`と`vmax`、図の`width`、セルのcssの`props`を組み合わせて設定し、テキストと棒を表示する余地を残すように、上の例を変える方法を示します。さらに、`text_gradient`を使って、matplotlibのカラーマップで棒と同じ色をテキストに付けます（ただし、この場合は、おそらくこの追加の効果がないほうが見やすいでしょう）。

@@44@@

次の例は、新しいalignオプションの動作を示すことを目的としています。

@@45@@

## スタイルの共有 {#sharing-styles}

DataFrameのために組み立てたすてきなスタイルがあり、同じスタイルを2つ目のDataFrameに適用したいとします。`df1.style.export`でスタイルを書き出し、`df1.style.set`で2つ目のDataFrameに読み込みます。

@@46@@

@@47@@

:::note[訳注]

原文の本文には`df1.style.set`とありますが、コードのとおり、読み込みに使うメソッドは`use`です。

:::

スタイルがデータに応じて決まるものでも、共有できることに注目してください。スタイルは、`use`した新しいDataFrameに対して再評価されます。

## 制限 {#limitations}

- DataFrameだけに使えます（`Series.to_frame().style`を使ってください）
- インデックスと列に重複があってもかまいませんが、一部のスタイル設定の関数は、重複のないインデックスでだけ動作します。
- 大きなデータの省略表示はなく、組み立ての性能はあまりよくありません。ただし、[HTMLの最適化](#optimization)がいくつかあります
- 適用できるのはスタイルだけです。サブクラス化を使わない限り、新しいHTMLの要素は挿入できません。

## そのほかの楽しく便利なもの {#other-fun-and-useful-stuff}

興味深い例をいくつか示します。

### ウィジェット {#widgets}

`Styler`は、ウィジェットと非常にうまく連携します。自分でノートブックを実行せずにオンラインでこれを見ている場合、カラーパレットを対話的に調整する体験はできません。

@@48@@

### 拡大表示 {#magnify}

@@49@@

@@50@@

### 固定されたヘッダー {#sticky-headers}

ノートブックで大きな行列やDataFrameを表示するときに、列と行のヘッダーを常に見えるようにしたい場合は、表のスタイルのCSSを操作する[[io.formats.style.Styler.set_sticky|.set_sticky]]メソッドを使えます。

@@51@@

MultiIndexや、特定のレベルだけを固定することもできます。

@@52@@

### HTMLのエスケープ {#html-escaping}

HTMLの中にHTMLを表示する必要がある場合、描画する側が区別できないと少し厄介です。これに対処するには、`escape`書式設定オプションを使えます。それ自体がHTMLを含む書式設定の中で使うこともできます。

HTMLを配信するために、利用者から受け取った信頼できない入力に`Styler`を使う場合は、セキュリティの脆弱性を防ぐために入力をエスケープする必要があることに注意してください。詳しくは、Jinja2のドキュメントを参照してください。

@@53@@

@@54@@

@@55@@

## Excelへの書き出し {#export-to-excel}

（*バージョン0.20.0以降*）`OpenPyXL`エンジンか`XlsxWriter`エンジンを使って、スタイル付きの`DataFrame`をExcelのワークシートに書き出す機能に、ある程度対応しています。処理されるCSS2.2のプロパティには、次のものがあります。

- `background-color`
- `border-style`のプロパティ
- `border-width`のプロパティ
- `border-color`のプロパティ
- `color`
- `font-family`
- `font-style`
- `font-weight`
- `text-align`
- `text-decoration`
- `vertical-align`
- `white-space: nowrap`

ほかに、次の点があります。

- 罫線の一括指定と辺ごとの指定のプロパティに対応しています（例：`border-style`と`border-left-style`）。すべての辺（`border: 1px solid green`）または指定した辺（`border-left: 1px solid green`）の`border`の一括指定にも対応しています。`border`の一括指定を使うと、その前に設定した罫線のプロパティは上書きされます（詳しくは[CSS Working Group](https://drafts.csswg.org/css-backgrounds/#border-shorthands)を参照してください）
- 現在は、CSS2の名前付きの色と、`#rgb`または`#rrggbb`の形の16進数の色だけに対応しています。
- 次の擬似的なCSSのプロパティを使って、Excel固有のスタイルのプロパティも設定できます。
  - `number-format`
  - `border-style`（Excel固有のスタイル：「hair」、「mediumDashDot」、「dashDotDot」、「mediumDashDotDot」、「dashDot」、「slantDashDot」、「mediumDashed」）

表のレベルのスタイルと、データセルのCSSクラスは、Excelへの書き出しに含まれません。個々のセルのプロパティは、`Styler.apply`メソッドか`Styler.map`メソッドで割り当てる必要があります。

@@56@@

出力のスクリーンショットを示します。

![スタイル付きのDataFrameを書き出したExcelのスプレッドシート](./img/style-excel.png)

## LaTeXへの書き出し {#export-to-latex}

（*バージョン1.3.0以降*）`Styler`のLaTeXへの書き出しに対応しています。[[io.formats.style.Styler.to_latex|.to_latex]]メソッドのドキュメントに、詳しい説明と多くの例があります。

## CSSとHTMLの詳細 {#more-about-css-and-html}

CSS（Cascading Style Sheet）は、ブラウザーがHTMLの要素を描画する方法を変えるために設計された言語で、独特の癖があります。CSSはエラーを報告しません。知らせることなくエラーを無視し、オブジェクトを意図どおりに描画しないだけなので、いら立たしいことがあります。ここでは、`Styler`がHTMLを作り、CSSと連携する方法をごく簡単に説明し、よくある落とし穴を避けるための助言をします。

### CSSのクラスとID {#css-classes-and-ids}

各セルに付くCSSの`class`の正確な構造は、次のとおりです。

- インデックスの名前と列の名前のセルには、`index_name`と`level<k>`が含まれます。`k`は、MultiIndexでのレベルです
- インデックスのラベルのセルには、次のものが含まれます
  - `row_heading`
  - `level<k>`。`k`は、MultiIndexでのレベルです
  - `row<m>`。`m`は、行の数値の位置です
- 列のラベルのセルには、次のものが含まれます
  - `col_heading`
  - `level<k>`。`k`は、MultiIndexでのレベルです
  - `col<n>`。`n`は、列の数値の位置です
- データセルには、次のものが含まれます
  - `data`
  - `row<m>`。`m`は、セルの数値の位置です。
  - `col<n>`。`n`は、セルの数値の位置です。
- 空白のセルには、`blank`が含まれます
- 省略されたセルには、`col_trim`または`row_trim`が含まれます

`id`の構造は`T_uuid_level<k>_row<m>_col<n>`です。`level<k>`は見出しだけに使われ、見出しには、`row<m>`と`col<n>`のうち必要なほうだけが付きます。デフォルトでは、同じノートブックやページの中で、あるDataFrameのスタイルが別のDataFrameのスタイルと衝突しないように、行/列の識別子の前に、DataFrameごとに固有のUUIDも付けています。UUIDの使い方について詳しくは、[最適化](#optimization)を参照してください。

[[io.formats.style.Styler.to_html|.to_html()]]メソッドを呼び出すと、HTMLの例を確認できます。

@@57@@

### CSSの階層 {#css-hierarchies}

これまでの例は、CSSのスタイルが重なると、HTMLの描画で最後に来るものが優先されることを示しています。そのため、次の2つは異なる結果になります。

@@58@@

@@59@@

これが成り立つのは、階層、つまり重要度が等しいCSSの規則の場合だけです。[CSSの詳細度についてはこちら](https://www.w3schools.com/css/css_specificity.asp)に詳しい説明がありますが、ここでの目的には、要点をまとめれば十分です。

各HTML要素のCSSの重要度の点数は、ゼロから始めて、次の値を加えて求めます。

- インラインのstyle属性は1000
- IDごとに100
- 属性、クラス、擬似クラスごとに10
- 要素名または擬似要素ごとに1

これを使って、次の設定の動作を説明しましょう。

@@60@@

このテキストは赤です。生成されたセレクター`#T_a_ td`は101（IDと要素）の値を持つのに対して、`#T_a_row0_col0`は100（ID）の値しか持たないので、HTMLでは後に来るにもかかわらず、下位とみなされるためです。

@@61@@

上の場合、テキストは青です。セレクター`#T_b_ .cls-1`は110（IDとクラス）の値を持ち、これが優先されるためです。

@@62@@

ここでは、別の表のスタイルを作りました。今度は、セレクター`T_c_ td.data`（ID、要素、クラス）が111に上がります。

スタイルが適用されず、どうしてもうまくいかない場合は、切り札の`!important`を試してください。

@@63@@

ようやく緑のテキストになりました！

## 拡張性 {#extensibility}

pandasの中核は、「高性能で使いやすいデータ構造」であり、これからもそうあり続けます。それを踏まえて、`DataFrame.style`が次の2つの目標を達成することを願っています。

- 対話的に使って快適で、多くの作業に「十分によい」APIを提供する
- 専用のライブラリを構築するための基盤を提供する

これをもとに優れたライブラリを作ったら、ぜひ知らせてください。[リンク](https://pandas.pydata.org/community/ecosystem.html)します。

### サブクラス化 {#subclassing}

デフォルトのテンプレートが必要に合わない場合は、Stylerをサブクラス化し、テンプレートを拡張または上書きできます。ここでは、デフォルトのテンプレートを拡張して、各表の前に独自のヘッダーを挿入する例を示します。

@@64@@

次のテンプレートを使います。

@@65@@

テンプレートを作ったので、それを認識する`Styler`のサブクラスを用意する必要があります。

@@66@@

環境のローダーに、元のローダーを含めていることに注目してください。これは、元のテンプレートを拡張するので、Jinjaの環境がそれを見つけられる必要があるためです。

これで、この独自のスタイラーを使えます。`__init__`はDataFrameを受け取ります。

@@67@@

独自のテンプレートは、`table_title`キーワードを受け付けます。`.to_html`メソッドで値を指定できます。

@@68@@

便利なように、独自のサブクラスと同じことをする`Styler.from_custom_template`メソッドがあります。

@@69@@

#### テンプレートの構造 {#template-structure}

スタイルを生成するテンプレートと、表を生成するテンプレートの構造を示します。

スタイルのテンプレート：

@@70@@

表のテンプレート：

@@71@@

詳しくは、[GitHubのリポジトリ](https://github.com/pandas-dev/pandas)のテンプレートを参照してください。
