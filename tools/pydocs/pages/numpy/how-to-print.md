# NumPy配列の表示

このページでは、NumPy配列を表示するときの書式を制御する方法を説明します。これらの表示オプションは配列にだけ適用され、スカラーには適用されないことに注意してください。

## 表示オプションの定義 {#defining-printing-options}

### 設定を全体に適用する {#applying-settings-globally}

[[set_printoptions|numpy.set_printoptions]]を使うと、実行中のセッション全体の表示オプションを変更できます。現在の表示設定を調べるには、[[get_printoptions|numpy.get_printoptions]]を使います。

@@1@@

デフォルトの設定に戻すには、次のようにします。

@@2@@

### 設定を一時的に適用する {#applying-settings-temporarily}

[[printoptions|numpy.printoptions]]をコンテキストマネージャーとして使うと、特定のスコープの中だけで、表示設定を一時的に上書きできます。

@@3@@

[[set_printoptions|numpy.set_printoptions]]に使えるキーワードは、すべて[[printoptions|numpy.printoptions]]にも使えます。

## 精度の桁数の変更 {#changing-the-number-of-digits-of-precision}

デフォルトで表示される小数部の桁数は8です。この数は`precision`キーワードを使って変更できます。

@@4@@

`floatmode`オプションは、`precision`の設定をどう解釈するかを決めます。デフォルトの`floatmode=maxprec_equal`では、値を一意に表すのに必要な最小の桁数で、すべての要素の桁数をそろえて表示します。`precision`で指定した桁数ちょうどで表示したい場合は、`floatmode=fixed`を使います。

@@5@@

## `nan`と`inf`の表示の変更 {#changing-how-nan-and-inf-are-displayed}

デフォルトでは、[numpy.nan](doc:reference/constants.html#numpy.nan)は`nan`、[numpy.inf](doc:reference/constants.html#numpy.inf)は`inf`と表示されます。これらの表現は、`nanstr`オプションと`infstr`オプションを使って上書きできます。

@@6@@

## 指数表記の制御 {#controlling-scientific-notations}

デフォルトでは、NumPyは次の場合に指数表記を使います。

- 最も小さい数の絶対値が`1e-4`より小さい場合
- 最も大きい絶対値と最も小さい絶対値の比が`1e3`より大きい場合

@@7@@

指数表記を使わず、常に固定小数点表記を使うには、`suppress=True`に設定します。

@@8@@

## 独自の書式化関数の適用 {#applying-custom-formatting-functions}

`formatter`キーワードを使うと、特定のデータ型またはすべてのデータ型に、独自の書式化関数を適用できます。サポートしている書式のキーについて詳しくは、[[set_printoptions|numpy.set_printoptions]]を参照してください。

たとえば、[datetime64](doc:reference/arrays.scalars.html#numpy.datetime64)の値を独自の関数で書式化するには、次のようにします。

@@9@@
