# カラーバーの配置

カラーバーは、画像データの定量的な範囲を示します。カラーバーのための場所を空ける必要があるため、図の中への配置は単純ではありません。

## カラーバーの自動的な配置 {#automatic-placement-of-colorbars}

最も単純なのは、それぞれのAxesにカラーバーを付ける場合です。この例では、カラーバーが親のAxesから場所を少し奪っていることに注意してください。

@@1@@

最初の列は、両方の行に同じ種類のデータがあるので、カラーバーを1つだけにしたいかもしれません。そのためには、[[Figure.colorbar]]のキーワード引数*ax*に、Axesのリストを渡します。

@@2@@

場所を奪われると、同じサブプロットのレイアウトにあるAxesの大きさが揃わなくなることがあります。次の例のように、それぞれのプロットのx軸を比較できるようにしたい場合、これはたいてい望ましくありません。

@@3@@

これは、ほかのAxesにもカラーバーを追加してから削除するなど、さまざまな方法で回避できます。しかし、最も簡単なのは[constrained layout](ref:constrainedlayout_guide)を使うことです。

@@4@@

この方法を使うと、かなり複雑なカラーバーのレイアウトもできます。この例は、`layout='constrained'`を使うとはるかにうまくいきます。

@@5@@

## カラーバーと親のAxesの間隔の調整 {#adjusting-the-spacing-between-colorbars-and-parent-axes}

カラーバーと親のAxesの距離は、キーワード引数*pad*で調整できます。単位は、親のAxesの幅に対する割合です。デフォルトは、縦方向のAxesでは0.05、横方向のAxesでは0.15です。

@@6@@

constrained layoutを使わない場合は、padの指定によって親のAxesが縮みます。

@@7@@

## カラーバーの手動での配置 {#manual-placement-of-colorbars}

`colorbar`による自動的な配置では、望む結果にならないことがあります。その場合は、Axesを手動で作り、それをキーワード引数*cax*に渡して、`colorbar`にそのAxesを使わせることができます。

### `inset_axes`を使う {#using-inset-axes}

カラーバーに使うAxesとして、どの種類のAxesも手動で作れます。中でも[[axes.Axes.inset_axes|Axes.inset_axes]]は、親のAxesの子になり、親に対する相対的な位置で配置できるので便利です。ここでは、親のAxesの下端の近くの中央にカラーバーを追加します。

@@8@@

グラフ上の特定のデータの位置にAxesを置きたい場合は、[[axes.Axes.inset_axes|Axes.inset_axes]]でキーワード引数*transform*を使い、位置をデータ座標で指定することもできます。

@@9@@

### 縦横比を固定したAxesに付けるカラーバー {#colorbars-attached-to-fixed-aspect-ratio-axes}

縦横比を固定したAxesは、元のデータの縦横比を保つために、高さが縮むことがあります。その結果、次の例のように、カラーバーが対応するAxesより高くなることがあります。

@@10@@

カラーバーの大きさを親のAxesに自動的に合わせるには、`layout='compressed'`を使えます。これにより、図の大きさが変わったり、縦横比を固定したAxesがズームインまたはズームアウトされたりしても、カラーバーの大きさが親のAxesに合うように動的に変わります。

@@11@@

代わりに、[[axes.Axes.inset_axes|Axes.inset_axes]]とAxesに対する相対座標を使って、カラーバーの位置を手動で決めることもできます。この方法では、カラーバーの配置を正確に制御できます。ただし、レイアウトエンジンを使わないと、カラーバーが図の境界からはみ出して、切り取られることがあります。

@@12@@

[[axes.Axes.inset_axes|Axes.inset_axes]]とAxesに対する相対座標（[変換のチュートリアル](ref:transforms_tutorial)を参照）を使って、これを手動で行うこともできます。レイアウトエンジンを使わないと、カラーバーは図の右側で切り取られることに注意してください。

@@13@@

:::info[関連項目]

[axes_grid1ツールキット](ref:axes_grid)にも、カラーバー用のAxesを手動で作る方法があります。

- [inset_locatorによるカラーバーの大きさの制御](ref:demo-colorbar-with-inset-locator)
- [AxesDividerによるカラーバー](ref:demo-colorbar-with-axes-divider)

:::
