# オプションと設定

## 概要 {#overview}

pandasには、[[DataFrame]]の表示やデータの動作などに関する全体の動作を設定、変更するためのオプションAPIがあります。

オプションには、大文字と小文字を区別しない、「ドットでつないだ形」の完全な名前があります（例：`display.max_rows`）。トップレベルの`options`属性の属性として、オプションを直接取得、設定できます。

@@1@@

このAPIは、`pandas`名前空間から直接使える、5つの関数からなります。

- [[get_option()]] / [[set_option()]]：1つのオプションの値を取得、設定する
- [[reset_option()]]：1つ以上のオプションをデフォルト値に戻す
- [[describe_option()]]：1つ以上のオプションの説明を表示する
- [[option_context()]]：一連のオプションを使ってコードブロックを実行し、実行後に前の設定に戻す

:::note

開発者向けの詳しい情報は、[pandas/core/config_init.py](https://github.com/pandas-dev/pandas/blob/main/pandas/core/config_init.py)を参照してください。

:::

上のすべての関数は、曖昧さのない部分文字列に一致させるために、引数として正規表現のパターン（`re.search`の形式）を受け付けます。

@@2@@

次の例は、`display.max_colwidth`、`display.max_rows`、`display.max_columns`などの複数のオプション名に一致するので、**動作しません**。

@@3@@

:::warning

この形の省略表記を使うと、将来のバージョンで似た名前の新しいオプションが追加されたときに、コードが動かなくなる可能性があります。

:::

## 使えるオプション {#available-options}

[[describe_option()]]を使うと、使えるオプションの一覧と説明を取得できます。引数なしで[[describe_option()]]を呼び出すと、使えるすべてのオプションの説明が表示されます。

@@4@@

## オプションの取得と設定 {#getting-and-setting-options}

上で説明したように、[[get_option()]]と[[set_option()]]は、pandas名前空間から使えます。オプションを変更するには、`set_option('オプションの正規表現', new_value)`を呼び出します。

@@5@@

:::note

`'mode.sim_interactive'`オプションは、主にデバッグの目的で使われます。

:::

[[reset_option()]]を使うと、設定をデフォルト値に戻せます。

@@6@@

（正規表現を使って）複数のオプションを一度に戻すこともできます。

@@7@@

[[option_context()]]コンテキストマネージャーは、トップレベルのAPIから使えます。指定したオプションの値を使ってコードを実行でき、`with`ブロックを抜けると、オプションの値は自動的に元に戻ります。

@@8@@

## Python/IPython環境での起動時のオプションの設定 {#setting-startup-options-in-python-ipython-environment}

Python/IPython環境の起動スクリプトを使って、pandasをインポートし、オプションを設定しておくと、pandasでの作業が効率的になります。そのためには、目的のプロファイルの起動ディレクトリに、`.py`または`.ipy`スクリプトを作ります。起動フォルダーがデフォルトのIPythonプロファイルにある場合の例は、次の場所です。

@@9@@

詳しくは[IPythonのドキュメント](https://ipython.readthedocs.io/en/stable/interactive/tutorial.html#startup-files)を参照してください。pandasの起動スクリプトの例を示します。

@@10@@

## よく使うオプション {#frequently-used-options}

よく使う表示オプションの例を示します。

`display.max_rows`と`display.max_columns`は、フレームを整形して表示するときの、行と列の最大の数を設定します。切り詰められた行は、省略記号に置き換えられます。

@@11@@

`display.max_rows`を超えると、切り詰めた表示に何行を示すかが、`display.min_rows`オプションで決まります。

@@12@@

`display.expand_frame_repr`を使うと、[[DataFrame]]の表現を、すべての列を折り返して複数のページにわたって表示できます。

@@13@@

`display.large_repr`は、`max_columns`や`max_rows`を超える[[DataFrame]]を、切り詰めたフレームとして表示するか、要約として表示するかを決めます。

@@14@@

`display.max_colwidth`は、列の最大の幅を設定します。この長さ以上のセルは、省略記号で切り詰められます。

@@15@@

`display.max_info_columns`は、[[DataFrame.info()|info()]]を呼び出したときに表示する列の数のしきい値を設定します。

@@16@@

`display.max_info_rows`：[[DataFrame.info()|info()]]は、普通、各列のnullの数を表示します。大きな[[DataFrame]]では、これがかなり遅くなることがあります。`max_info_rows`と`max_info_cols`は、このnullの確認を、それぞれ指定した行と列までに制限します。[[DataFrame.info()|info()]]のキーワード引数`show_counts=True`を使うと、この設定より優先されます。

@@17@@

`display.precision`は、出力の表示の精度を、小数点以下の桁数で設定します。

@@18@@

`display.chop_threshold`は、[[Series]]や[[DataFrame]]を表示するときに、0に丸めるしきい値を設定します。この設定は、数値が保存される精度を変えません。

@@19@@

`display.colheader_justify`は、見出しの位置揃えを制御します。オプションは`'right'`と`'left'`です。

@@20@@

## 数値の書式 {#number-formatting}

pandasでは、コンソールでの数値の表示方法も設定できます。小数点以下の桁数を制御するには、`display.precision`を使います。

@@21@@

個々の[[DataFrame]]の丸めを制御するには、[[DataFrame.round()|round()]]を使います。

## Unicodeの書式 {#unicode-formatting}

:::warning

このオプションを有効にすると、DataFrameとSeriesの表示が遅くなります。本当に必要な場合にだけ使ってください。

:::

中国語、日本語、韓国語の文字や、ほとんどの絵文字など、一部のUnicode文字は、ラテン文字の2倍の幅で表示されます。DataFrameやSeriesにこれらの文字が含まれていると、デフォルトの出力モードでは正しくそろわないことがあります。

@@22@@

`display.unicode.east_asian_width`を有効にすると、pandasは各文字の[東アジアの文字幅](https://unicode.org/reports/tr11/)のプロパティを確認します。その名前とは違って、ほとんどの絵文字も幅が広いものとされています。このオプションを`True`に設定すると、これらの文字を正しくそろえられます。

@@23@@

さらに、幅が「曖昧な」Unicode文字は、端末の設定やエンコーディングによって、1文字分にも2文字分にもなります。`display.unicode.ambiguous_as_wide`オプションを使うと、この曖昧さに対処できます。

デフォルトでは、次の例の「¡」（逆さの感嘆符）のような「曖昧な」文字の幅は1とみなされます。

@@24@@

`display.unicode.ambiguous_as_wide`を有効にすると、pandasはこれらの文字の幅を2と解釈します（このオプションは、`display.unicode.east_asian_width`が有効な場合にだけ効果があることに注意してください）。

ただし、端末に合わない設定にすると、これらの文字が正しくそろわなくなります。

@@25@@

## テーブルスキーマの表示 {#table-schema-display}

[[DataFrame]]と[[Series]]は、デフォルトでテーブルスキーマの表現を発行します。`display.html.table_schema`オプションを使うと、これを全体で有効にできます。

@@26@@

シリアル化されて発行されるのは、`'display.max_rows'`の行だけです。
