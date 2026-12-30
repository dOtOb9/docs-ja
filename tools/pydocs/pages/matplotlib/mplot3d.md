# mplot3dツールキット

mplot3dツールキットを使った3Dプロットの生成を説明します。

このチュートリアルでは、さまざまな3Dプロットを紹介します。図をクリックすると、その図を生成するコードを含む、ギャラリーの例の全体を見られます。

（[[Axes3D]]クラスの）3D Axesは、キーワード引数`projection="3d"`を[[Figure.add_subplot]]に渡して作ります。

@@1@@

2Dのサブプロットと同じように、同じ図に複数の3Dサブプロットを追加できます。

[![1つの図に並べた2つの3Dサブプロット](gallery:mplot3d/subplot3d)](doc:gallery/mplot3d/subplot3d.html)

:::note[バージョン3.2.0で変更]
Matplotlib 3.2.0より前は、[[Figure.add_subplot]]で「3d」の投影法を使えるようにするために、[[mpl_toolkits.mplot3d]]モジュールを明示的にインポートする必要がありました。
:::

mplot3dツールキットについて詳しくは、[mplot3dのFAQ](ref:toolkit_mplot3d-faq)を参照してください。

## 折れ線グラフ {#line-plots}

APIのドキュメントは[[Axes3D.plot]]を参照してください。

[![3Dの折れ線グラフ](gallery:mplot3d/lines3d)](doc:gallery/mplot3d/lines3d.html)

## 散布図 {#scatter-plots}

APIのドキュメントは[[Axes3D.scatter]]を参照してください。

[![3Dの散布図](gallery:mplot3d/scatter3d)](doc:gallery/mplot3d/scatter3d.html)

## ワイヤーフレーム {#wireframe-plots}

APIのドキュメントは[[Axes3D.plot_wireframe]]を参照してください。

[![3Dのワイヤーフレーム](gallery:mplot3d/wire3d)](doc:gallery/mplot3d/wire3d.html)

## 曲面プロット {#surface-plots}

APIのドキュメントは[[Axes3D.plot_surface]]を参照してください。

[![3Dの曲面プロット](gallery:mplot3d/surface3d)](doc:gallery/mplot3d/surface3d.html)

## 三角形分割の曲面プロット {#tri-surface-plots}

APIのドキュメントは[[Axes3D.plot_trisurf]]を参照してください。

[![三角形分割した3Dの曲面プロット](gallery:mplot3d/trisurf3d)](doc:gallery/mplot3d/trisurf3d.html)

## 等高線図 {#contour-plots}

APIのドキュメントは[[Axes3D.contour]]を参照してください。

[![3Dの等高線図](gallery:mplot3d/contour3d)](doc:gallery/mplot3d/contour3d.html)

## 塗りつぶし等高線図 {#filled-contour-plots}

APIのドキュメントは[[Axes3D.contourf]]を参照してください。

[![3Dの塗りつぶし等高線図](gallery:mplot3d/contourf3d)](doc:gallery/mplot3d/contourf3d.html)

:::note[バージョン1.1.0で追加]
contourf3dの2つ目の例で紹介している機能は、バージョン1.1.0のバグ修正の結果として使えるようになりました。
:::

## 3Dの線のあいだの塗りつぶし {#fill-between-3d-lines}

APIのドキュメントは[[Axes3D.fill_between]]を参照してください。

[![2本の3Dの線のあいだを塗りつぶした図](gallery:mplot3d/fillbetween3d)](doc:gallery/mplot3d/fillbetween3d.html)

:::note[バージョン3.10で追加]
この機能はバージョン3.10で追加されました。
:::

## 多角形のプロット {#polygon-plots}

APIのドキュメントは[[Axes3D.add_collection3d]]を参照してください。

[![3D空間に並べた多角形のプロット](gallery:mplot3d/polys3d)](doc:gallery/mplot3d/polys3d.html)

## 棒グラフ {#bar-plots}

APIのドキュメントは[[Axes3D.bar]]を参照してください。

[![3D空間に並べた棒グラフ](gallery:mplot3d/bars3d)](doc:gallery/mplot3d/bars3d.html)

## 矢印プロット {#quiver}

APIのドキュメントは[[Axes3D.quiver]]を参照してください。

[![3Dの矢印プロット](gallery:mplot3d/quiver3d)](doc:gallery/mplot3d/quiver3d.html)

## 3Dの中の2Dプロット {#2d-plots-in-3d}

[![3Dの中に描いた2Dプロット](gallery:mplot3d/2dcollections3d)](doc:gallery/mplot3d/2dcollections3d.html)

## テキスト {#text}

APIのドキュメントは[[Axes3D.text]]を参照してください。

[![3Dの中に置いたテキスト](gallery:mplot3d/text3d)](doc:gallery/mplot3d/text3d.html)
