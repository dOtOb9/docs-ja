# ウィンドウ操作

pandasには、ウィンドウ操作を行うためのコンパクトなAPIがあります。ウィンドウ操作とは、滑らせながら動かす値の区画に対して集約を行う操作です。このAPIは`groupby`のAPIと似た働きをします。[[Series]]や[[DataFrame]]で、必要な引数を渡してウィンドウのメソッドを呼び出し、続けて集約関数を呼び出します。

@@1@@

ウィンドウは、現在の観測からウィンドウの長さだけさかのぼって作られます。上の結果は、次のように区切ったデータの合計を取って求められます。

@@2@@

## 概要 {#overview}

pandasは、4種類のウィンドウ操作に対応しています。

1. ローリングウィンドウ：値の上を滑る、固定長または可変長の汎用のウィンドウ
2. 重み付きウィンドウ：`scipy.signal`ライブラリが提供する、重み付きの、矩形でないウィンドウ
3. 拡張ウィンドウ：値を累積するウィンドウ
4. 指数加重ウィンドウ：値を累積し、指数的に重みを付けるウィンドウ

| 考え方 | メソッド | 返されるオブジェクト | 時間に基づくウィンドウ | groupbyとの連結 | tableメソッド | オンライン操作 |
| --- | --- | --- | --- | --- | --- | --- |
| ローリングウィンドウ | `rolling` | `pandas.api.typing.Rolling` | はい | はい | はい | いいえ |
| 重み付きウィンドウ | `rolling` | `pandas.api.typing.Window` | いいえ | いいえ | いいえ | いいえ |
| 拡張ウィンドウ | `expanding` | `pandas.api.typing.Expanding` | いいえ | はい | はい | いいえ |
| 指数加重ウィンドウ | `ewm` | `pandas.api.typing.ExponentialMovingWindow` | いいえ | はい | いいえ | はい |

上の表のとおり、一部の操作では、時間のオフセットに基づいてウィンドウを指定できます。

@@3@@

さらに、一部のメソッドでは、`groupby`操作とウィンドウ操作をつなげられます。まず指定したキーでデータをグループ化し、その後でグループごとにウィンドウ操作を行います。

@@4@@

:::note

ウィンドウ操作が現在対応しているのは数値データ（整数と浮動小数点数）だけで、必ず`float64`の値を返します。

:::

:::warning

ウィンドウの集約メソッドの一部（`mean`、`sum`、`var`、`std`）では、内部のウィンドウのアルゴリズムが合計を累積するため、数値の精度が落ちることがあります。値の大きさの違いが`1/np.finfo(np.double).eps`（およそ$$4.5 \times 10^{15}$$）になると、桁落ちが起こります。大きな値は、その値を含まないウィンドウにも影響することがある点に注意が必要です。精度をできるだけ保つために、ローリングの合計の計算には[カハンの加算アルゴリズム](https://en.wikipedia.org/wiki/Kahan_summation_algorithm)が使われます。

:::

一部のウィンドウ操作では、コンストラクターで`method='table'`オプションも使えます。これは、一度に1つの列ではなく、[[DataFrame]]全体に対してウィンドウ操作を行います。列の多い[[DataFrame]]で性能が良くなることや、ウィンドウ操作の中でほかの列を利用できることが利点です。`method='table'`オプションは、対応するメソッドの呼び出しで`engine='numba'`を指定した場合にだけ使えます。

たとえば、重みの列を別に指定して、[[api.typing.Rolling.apply()|apply()]]で[加重平均](https://en.wikipedia.org/wiki/Weighted_arithmetic_mean)を計算できます。

@@5@@

一部のウィンドウ操作では、ウィンドウのオブジェクトを作った後に`online`メソッドも使えます。このメソッドが返す新しいオブジェクトには、新しい[[DataFrame]]や[[Series]]オブジェクトを渡して、新しい値でウィンドウの計算を続けられます（つまり、オンライン計算です）。

この新しいウィンドウのオブジェクトでは、まず集約メソッドを呼び出して、オンライン計算の最初の状態を「準備」しなければなりません。その後、新しい[[DataFrame]]や[[Series]]オブジェクトを`update`引数に渡して、ウィンドウの計算を続けられます。

@@6@@

@@7@@

すべてのウィンドウ操作には`min_periods`引数があります。これは、ウィンドウに必要な、`np.nan`でない値の最小の数を決めます。足りない場合、結果の値は`np.nan`になります。`min_periods`のデフォルトは、時間に基づくウィンドウでは1、固定長のウィンドウでは`window`です。

@@8@@

さらに、すべてのウィンドウ操作で`aggregate`メソッドを使うと、ウィンドウに複数の集約を適用した結果を返せます。

@@9@@

## ローリングウィンドウ {#rolling-window}

汎用のローリングウィンドウは、観測の固定の数、またはオフセットに基づく可変の数で指定できます。時間に基づくオフセットを渡す場合、対応する時間のインデックスは単調でなければなりません。

@@10@@

使えるすべての集約関数は、[ローリングウィンドウの関数](doc:reference/window.html#api-functions-rolling)を参照してください。

### ウィンドウを中央に合わせる {#centering-windows}

デフォルトでは、ラベルはウィンドウの右端に設定されます。`center`キーワードを使うと、ラベルを中央に設定できます。

@@11@@

これは、日時のようなインデックスにも適用できます。

@@12@@

### ローリングウィンドウの端点 {#rolling-window-endpoints}

ローリングウィンドウの計算に区間の端点を含めるかどうかは、`closed`引数で指定できます。

| 値 | 動作 |
| --- | --- |
| `'right'` | 右の端点を閉じる |
| `'left'` | 左の端点を閉じる |
| `'both'` | 両方の端点を閉じる |
| `'neither'` | 端点を開く |

たとえば、右の端点を開くと、現在の情報が過去の情報に混ざってはいけない多くの問題で役立ちます。これにより、ローリングウィンドウで「その時点まで」の、しかしその時点は含まない統計量を計算できます。

@@13@@

### 独自のウィンドウのローリング {#custom-window-rolling}

`rolling`の`window`引数には、整数やオフセットのほかに、`BaseIndexer`のサブクラスも渡せます。これを使うと、ウィンドウの境界を計算する独自のメソッドを定義できます。`BaseIndexer`のサブクラスでは、2つの配列のタプルを返す`get_window_bounds`メソッドを定義する必要があります。1つ目の配列はウィンドウの開始のインデックス、2つ目の配列はウィンドウの終了のインデックスです。さらに、`num_values`、`min_periods`、`center`、`closed`、`step`が自動的に`get_window_bounds`に渡されるので、定義するメソッドは、必ずこれらの引数を受け取れなければなりません。

たとえば、次の[[DataFrame]]があり、

@@14@@

`use_expanding`が`True`のところでは拡張ウィンドウを、それ以外では大きさ1のウィンドウを使いたい場合は、次の`BaseIndexer`のサブクラスを作れます。

@@15@@

`BaseIndexer`のサブクラスのほかの例は、[こちら](https://github.com/pandas-dev/pandas/blob/main/pandas/core/indexers/objects.py)で見られます。

それらの例の中で注目すべきサブクラスの1つは、`VariableOffsetWindowIndexer`です。`BusinessDay`のような固定でないオフセットで、ローリング操作を行えます。

@@16@@

問題によっては、未来の情報を分析に使えます。たとえば、各データ点が実験から読み込んだ完全な時系列で、背後にある条件を取り出すことが目的の場合です。このような場合は、前方を見るローリングウィンドウの計算が役に立つことがあります。そのために、[[api.indexers.FixedForwardWindowIndexer|FixedForwardWindowIndexer]]クラスがあります。この[[api.indexers.BaseIndexer|BaseIndexer]]のサブクラスは、前方を見る、閉じた固定幅のローリングウィンドウを実装していて、次のように使えます。

@@17@@

次の例のように、スライスしてからローリングの集約を適用し、結果を反転しても、同じことができます。

@@18@@

### ローリングのapply {#rolling-apply}

[[api.typing.Rolling.apply()|apply()]]関数は、追加の`func`引数を取り、汎用のローリング計算を行います。`func`引数には、ndarrayの入力から1つの値を作る、1つの関数を渡します。`raw`は、ウィンドウを[[Series]]オブジェクトに変換するか（`raw=False`）、ndarrayオブジェクトに変換するか（`raw=True`）を指定します。

@@19@@

### Numbaエンジン {#numba-engine}

さらに、任意の依存ライブラリとして[Numba](https://numba.pydata.org/)がインストールされていれば、[[api.typing.Rolling.apply()|apply()]]で利用できます。`engine='numba'`引数と`engine_kwargs`引数を指定すると、applyの集約をNumbaで実行できます（`raw`も`True`に設定しなければなりません）。引数の一般的な使い方と性能についての注意は、[Numbaによる性能の向上](doc:user_guide/enhancingperf.html#enhancingperf-numba)を参照してください。

Numbaは、最大で2つの処理に適用されます。

1. `func`が標準のPython関数の場合、エンジンは渡された関数を[JIT](https://numba.readthedocs.io/en/stable/user/overview.html)コンパイルします。`func`には、JITコンパイル済みの関数も渡せます。その場合、エンジンは関数をもう一度JITコンパイルしません。
2. エンジンは、各ウィンドウにapplyの関数を適用するforループをJITコンパイルします。

`engine_kwargs`引数は、[numba.jitデコレーター](https://numba.readthedocs.io/en/stable/user/jit.html)に渡されるキーワード引数の辞書です。これらのキーワード引数は、（標準のPython関数の場合は）渡した関数と、各ウィンドウに対するapplyのforループの*両方*に適用されます。

`mean`、`median`、`max`、`min`、`sum`、`std`、`var`でも、`engine`引数と`engine_kwargs`引数を使えます。

### 2変数のウィンドウ関数 {#binary-window-functions}

[[api.typing.Rolling.cov()|cov()]]と[[api.typing.Rolling.corr()|corr()]]は、2つの[[Series]]や、[[DataFrame]]と[[Series]]、[[DataFrame]]と[[DataFrame]]の任意の組み合わせについて、移動ウィンドウの統計量を計算できます。それぞれの場合の動作は次のとおりです。

- 2つの[[Series]]：その組の統計量を計算する
- [[DataFrame]]と[[Series]]：DataFrameの各列と渡したSeriesの統計量を計算し、DataFrameを返す
- [[DataFrame]]と[[DataFrame]]：デフォルトでは、名前が一致する列の統計量を計算し、DataFrameを返す。キーワード引数`pairwise=True`を渡すと、列のすべての組の統計量を計算し、対象の日付を値とする[[MultiIndex]]を持つ[[DataFrame]]を返す（[次の節](#computing-rolling-pairwise-covariances-and-correlations)を参照）

例を示します。

@@20@@

### ローリングのペアごとの共分散と相関の計算 {#computing-rolling-pairwise-covariances-and-correlations}

金融データの分析などの分野では、時系列の集まりの共分散行列と相関行列を計算することがよくあります。移動ウィンドウの共分散行列と相関行列が必要になることもよくあります。これは、`pairwise`キーワード引数を渡して行えます。[[DataFrame]]を入力した場合、対象の日付を`index`とする、MultiIndexを持つ[[DataFrame]]が得られます。DataFrameの引数が1つの場合は、`pairwise`引数を省略することもできます。

:::note

欠損値は無視され、各要素は、ペアごとにそろっている観測を使って計算されます。

欠損データがランダムに欠けていると仮定すると、これは共分散行列の不偏な推定になります。しかし、推定された共分散行列が半正定値であることは保証されないので、この推定は多くの用途では受け入れられないかもしれません。推定した相関の絶対値が1より大きくなったり、共分散行列が逆行列を持たなかったりする可能性があります。詳しくは[共分散行列の推定](https://en.wikipedia.org/w/index.php?title=Estimation_of_covariance_matrices)を参照してください。

:::

@@21@@

## 重み付きウィンドウ {#weighted-window}

`.rolling`の`win_type`引数は、フィルター処理やスペクトル推定でよく使われる重み付きウィンドウを作ります。`win_type`は、[scipy.signalの窓関数](https://docs.scipy.org/doc/scipy/reference/signal.windows.html#module-scipy.signal.windows)に対応する文字列でなければなりません。これらのウィンドウを使うには、Scipyがインストールされている必要があります。Scipyの窓関数が取る追加の引数は、集約関数で指定しなければなりません。

@@22@@

使えるすべての集約関数は、[重み付きウィンドウの関数](doc:reference/window.html#api-functions-window)を参照してください。

## 拡張ウィンドウ {#expanding-window}

拡張ウィンドウは、その時点までに使えるすべてのデータを使った、集約の統計量の値を返します。この計算はローリングの統計量の特別な場合なので、pandasでは、次の2つの呼び出しが同じになるように実装されています。

@@23@@

使えるすべての集約関数は、[拡張ウィンドウの関数](doc:reference/window.html#api-functions-expanding)を参照してください。

## 指数加重ウィンドウ {#exponentially-weighted-window}

指数加重ウィンドウは拡張ウィンドウに似ていますが、それより前の各点は、現在の点に対して指数的に重みが小さくなります。

一般に、加重移動平均は次のように計算します。

$$
y_t = \frac{\sum_{i=0}^t w_i x_{t-i}}{\sum_{i=0}^t w_i},
$$

ここで、$$x_t$$は入力、$$y_t$$は結果、$$w_i$$は重みです。

使えるすべての集約関数は、[指数加重ウィンドウの関数](doc:reference/window.html#api-functions-ewm)を参照してください。

指数加重の関数は、2種類の指数的な重みに対応しています。デフォルトの`adjust=True`では、重み$$w_i = (1 - \alpha)^i$$を使います。次のようになります。

$$
y_t = \frac{x_t + (1 - \alpha)x_{t-1} + (1 - \alpha)^2 x_{t-2} + ...
+ (1 - \alpha)^t x_{0}}{1 + (1 - \alpha) + (1 - \alpha)^2 + ...
+ (1 - \alpha)^t}
$$

`adjust=False`を指定すると、移動平均は次のように計算されます。

$$
\begin{aligned}
y_0 &= x_0 \\
y_t &= (1 - \alpha) y_{t-1} + \alpha x_t,
\end{aligned}
$$

これは、次の重みを使うのと同じです。

$$
w_i = \begin{cases}
    \alpha (1 - \alpha)^i & \text{if } i < t \\
    (1 - \alpha)^i        & \text{if } i = t.
\end{cases}
$$

:::note

これらの式は、$$\alpha' = 1 - \alpha$$を使って、次のように書かれることもあります。

$$
y_t = \alpha' y_{t-1} + (1 - \alpha') x_t.
$$

:::

上の2種類に違いが生じるのは、有限の履歴を持つ系列を扱っているからです。`adjust=True`で、無限の履歴を持つ系列を考えます。

$$
y_t = \frac{x_t + (1 - \alpha)x_{t-1} + (1 - \alpha)^2 x_{t-2} + ...}
{1 + (1 - \alpha) + (1 - \alpha)^2 + ...}
$$

分母が、初項1、公比$$1 - \alpha$$の等比級数であることに注意すると、次のようになります。

$$
\begin{aligned}
y_t &= \frac{x_t + (1 - \alpha)x_{t-1} + (1 - \alpha)^2 x_{t-2} + ...}
{\frac{1}{1 - (1 - \alpha)}}\\
&= [x_t + (1 - \alpha)x_{t-1} + (1 - \alpha)^2 x_{t-2} + ...] \alpha \\
&= \alpha x_t + [(1-\alpha)x_{t-1} + (1 - \alpha)^2 x_{t-2} + ...]\alpha \\
&= \alpha x_t + (1 - \alpha)[x_{t-1} + (1 - \alpha) x_{t-2} + ...]\alpha\\
&= \alpha x_t + (1 - \alpha) y_{t-1}
\end{aligned}
$$

これは上の`adjust=False`と同じ式なので、無限の系列では2種類が等しいことがわかります。`adjust=False`の場合は、$$y_0 = x_0$$と$$y_t = \alpha x_t + (1 - \alpha) y_{t-1}$$が成り立ちます。つまり、$$x_0$$は普通の値ではなく、その時点までの無限の系列の指数加重モーメントである、という仮定が置かれています。

$$0 < \alpha \leq 1$$でなければなりません。$$\alpha$$を直接渡すこともできますが、指数加重モーメントの期間（span）、重心（com）、半減期（half-life）のどれかで考えるほうが簡単なことがよくあります。

$$
\alpha =
 \begin{cases}
     \frac{2}{s + 1},            & \text{for span}\ s \geq 1\\
     \frac{1}{1 + c},            & \text{for center of mass}\ c \geq 0\\
     1 - e^{\frac{\log 0.5}{h}}, & \text{for half-life}\ h > 0
 \end{cases}
$$

指数加重の関数には、**span**、**com**、**halflife**、**alpha**のうち、ちょうど1つを指定しなければなりません。

- **span**は、一般に「N日の指数加重移動平均」と呼ばれるものに対応する
- **com**（重心）は、より物理的に解釈でき、spanを使って$$c = (s - 1) / 2$$と考えられる
- **halflife**は、指数的な重みが半分になるまでの期間
- **alpha**は、平滑化係数を直接指定する

時刻のシーケンス`times`も指定する場合は、`halflife`を時間差に変換できる単位で指定して、観測の値が半分に減衰するまでの時間を表せます。

@@24@@

時刻のベクトルを入力した場合の指数加重平均は、次の式で計算されます。

$$
y_t = \frac{\sum_{i=0}^t 0.5^\frac{t_{t} - t_{i}}{\lambda} x_{i}}{\sum_{i=0}^t 0.5^\frac{t_{t} - t_{i}}{\lambda}},
$$

ExponentialMovingWindowには`ignore_na`引数もあり、途中のnullの値が重みの計算にどう影響するかを決めます。`ignore_na=False`（デフォルト）の場合、重みは絶対的な位置に基づいて計算されるので、途中のnullの値が結果に影響します。`ignore_na=True`の場合、重みは途中のnullの値を無視して計算されます。たとえば、`adjust=True`とすると、`ignore_na=False`の場合、`3, NaN, 5`の加重平均は次のように計算されます。

$$
\frac{(1-\alpha)^2 \cdot 3 + 1 \cdot 5}{(1-\alpha)^2 + 1}.
$$

一方、`ignore_na=True`の場合、加重平均は次のように計算されます。

$$
\frac{(1-\alpha) \cdot 3 + 1 \cdot 5}{(1-\alpha) + 1}.
$$

上で示した`adjust=False`の重みを使う`adjust=False`の場合も同じです。`adjust=False`とすると、`ignore_na=False`の場合、`3, NaN, 5`の加重平均は次のように計算されます。

$$
\frac{(1-\alpha)^2 \cdot 3 + \alpha \cdot 5}{(1-\alpha)^2 + \alpha},
$$

`ignore_na=True`の場合は、次のように計算されます。

$$
\frac{(1-\alpha) \cdot 3 + \alpha \cdot 5}{(1-\alpha) + \alpha}.
$$

:::note

`adjust=False`について上で示した漸化式$$y_t = (1 - \alpha) y_{t-1} + \alpha x_t$$は、欠損値がないことを仮定しています。重みの合計がちょうど1になるので成り立ちます。値が欠けていると、残りの観測の重みの合計は1にならず、正規化し直されます。そのため、欠けている要素の両側の値にこの漸化式を直接適用しても、結果は再現されません。

:::

@@25@@

[[api.typing.ExponentialMovingWindow.var()|var()]]、[[api.typing.ExponentialMovingWindow.std()|std()]]、[[api.typing.ExponentialMovingWindow.cov()|cov()]]関数には`bias`引数があり、結果を偏りのある統計量にするか、不偏統計量にするかを指定します。たとえば、`bias=True`の場合、`ewmvar(x)`は`ewmvar(x) = ewma(x**2) - ewma(x)**2`と計算されます。一方、`bias=False`（デフォルト）の場合は、偏りのある分散の統計量に、偏りを補正する次の係数が掛けられます。

$$
\frac{\left(\sum_{i=0}^t w_i\right)^2}{\left(\sum_{i=0}^t w_i\right)^2 - \sum_{i=0}^t w_i^2}.
$$

（$$w_i = 1$$の場合、これは$$N = t + 1$$とした通常の係数$$N / (N - 1)$$になります。）詳しくは、Wikipediaの[加重標本分散](https://en.wikipedia.org/wiki/Weighted_arithmetic_mean#Weighted_sample_variance)を参照してください。
