# 軸の目盛り

それぞれのAxesのx軸とy軸には、使っているスケールに応じたデフォルトの目盛りの「ロケーター」と「フォーマッター」があります（[軸のスケール](ref:user_axes_scales)を参照）。目盛りと目盛りラベルは、[[~axes.Axes.set_xticks]]のような高レベルのメソッドを使うか、ロケーターとフォーマッターを軸に直接設定することで、カスタマイズできます。

## 位置と書式の手動での指定 {#manual-location-and-formats}

目盛りの位置と書式をカスタマイズする最も簡単な方法は、[[~axes.Axes.set_xticks]]と[[~axes.Axes.set_yticks]]を使うことです。これらは、主目盛りにも補助目盛りにも使えます。

@@1@@

`labels`引数の長さは、目盛りの指定に使う配列の長さと同じでなければならないことに注意してください。

デフォルトでは、[[~axes.Axes.set_xticks]]と[[~axes.Axes.set_yticks]]は軸の主目盛りに作用しますが、補助目盛りを追加することもできます。

@@2@@

## ロケーターとフォーマッター {#locators-and-formatters}

上のように目盛りを手動で設定する方法は、特定の最終的なプロットには適していますが、利用者がAxesを操作しても、それに合わせて変わることはありません。より低いレベルでは、Matplotlibには、軸の現在の表示範囲に応じて目盛りを自動的に選ぶための`Locators`と、目盛りラベルの書式を自動的に整えるための`Formatters`があります。

Matplotlibが提供するロケーターの全一覧は[目盛りの位置](ref:locators)に、フォーマッターの一覧は[目盛りの書式](ref:formatters)にあります。

@@3@@

同様に、それぞれの軸の主目盛りと補助目盛りに「フォーマッター」を指定できます。

目盛りの書式は、[[~axis.Axis.set_major_formatter]]または[[~axis.Axis.set_minor_formatter]]関数で設定します。次のものを受け取ります。

- 書式文字列。暗黙的に[[~ticker.StrMethodFormatter]]を作ります。
- 関数。暗黙的に[[~ticker.FuncFormatter]]を作ります。
- [[~ticker.Formatter]]のサブクラスのインスタンス。最もよく使われるのは次のものです。

  - [[~ticker.NullFormatter]]：目盛りにラベルを付けません。
  - [[~ticker.StrMethodFormatter]]：文字列の`str.format`メソッドを使います。
  - [[~ticker.FormatStrFormatter]]：%形式の書式を使います。
  - [[~ticker.FuncFormatter]]：関数でラベルを定義します。
  - [[~ticker.FixedFormatter]]：ラベルの文字列を明示的に設定します。
  - [[~ticker.ScalarFormatter]]：スカラーのデフォルトのフォーマッターで、書式文字列を自動的に選びます。
  - [[~ticker.PercentFormatter]]：ラベルをパーセントとして書式化します。

全一覧は[目盛りの書式](ref:formatters)を参照してください。

@@4@@

## 目盛りのスタイル（目盛りのパラメータ） {#styling-ticks-tick-parameters}

目盛りの外観は、軸の個々の[[~axis.Tick]]を見つけることで、低いレベルで制御できます。しかし、通常は[[~axes.Axes.tick_params]]を使って、すべてのオブジェクトを一度に変更するのが最も簡単です。

`tick_params`メソッドは、目盛りの次のプロパティを変更できます。

- 長さ
- 向き（枠の内側か外側か）
- 色
- 幅と長さ
- 目盛りをAxesの下、上、左、右に描くかどうか

目盛りラベルも制御できます。

- labelsize（フォントサイズ）
- labelcolor（ラベルの色）
- labelrotation
- labelbottom、labeltop、labelleft、labelright

さらに、目盛りラベルが目盛りからどれだけ離れているかを指定するキーワード引数*pad*もあります。

最後に、グリッドの線のスタイルを設定できます。

- grid_color
- grid_alpha
- grid_linewidth
- grid_linestyle

これらのプロパティはすべて、一方の軸に限って適用することも、主目盛りだけ、または補助目盛りだけに適用することもできます。

@@5@@

## 目盛りのオブジェクト {#tick-objects}

:::warning[警告]

目盛りは、自動スケーリングと表示範囲の仕組みによって管理されています。この仕組みは、必要に応じて目盛りを作成、移動、削除することがあります。

目盛りのインスタンスを直接扱うのは最後の手段にしてください。手動で行った変更がこの仕組みによって意図せず上書きされないように、注意深く扱う必要があります。

目盛りの設定を[[axes.Axes.tick_params|Axes.tick_params]]で実現できる場合（[目盛りのスタイル](#styling-ticks-tick-parameters)を参照）は、その方法を優先してください。

:::

技術的には、目盛りは[[axis.Tick]]オブジェクトによって実現されています。これは次のものからなります。

- `tick1line` / `tick2line`：軸の両側の目盛り線
- `label1` / `label2`：軸の両側の目盛りラベル
- `gridline`：グリッド線

これらのオブジェクトは、[Axesのメソッド](ref:axes-api-ticks)と[Axisのメソッド](ref:axis-api-ticks)を通じて公開されており、特定の目盛り線や目盛りラベルだけに別の色を付けるなど、徹底したカスタマイズができます。

@@6@@

目盛りは自動的に管理されるものなので、このような操作が意味を持つのは、出力が静的な場合（Jupyterのinlineバックエンドを使うときや、図をファイルに保存するときなど）か、軸の表示範囲が変わらないと分かっている場合（固定のロケーターを使うときなど）だけです。

それに対して、[[axes.Axes.tick_params|Axes.tick_params]]はデフォルトのプロパティを設定するので、現在の目盛りと今後の目盛りのすべてに適用されます。
