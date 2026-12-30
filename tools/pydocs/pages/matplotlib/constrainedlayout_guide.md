# Constrained layoutガイド

*constrained layout*を使って、プロットを図の中にきれいに収める方法を説明します。

*constrained layout*は、利用者が要求した論理的なレイアウトを保ちながら、目盛りラベル、凡例、カラーバーなどの装飾が重ならないように、サブプロットを自動的に調整します。

*constrained layout*は[tight layout](ref:tight_layout_guide)に似ていますが、はるかに柔軟です。複数のAxesに付けたカラーバー（[カラーバーの配置](ref:colorbar_placement)）、入れ子のレイアウト（[[~Figure.subfigures]]）、複数の行や列にまたがるAxes（[[~pyplot.subplot_mosaic]]）を扱い、同じ行や列にあるAxesのスパインを揃えようとします。さらに、[compressed layout](#grids-of-fixed-aspect-ratio-axes-compressed-layout)は、縦横比を固定したAxesを互いに近づけようとします。このドキュメントでは、これらの機能と、最後に[実装の詳細](#notes-on-the-algorithm)のいくつかを説明します。

*constrained layout*は通常、図にAxesを追加する前に有効にする必要があります。その方法は2つあります。

- [[~pyplot.subplots]]、[[~pyplot.figure]]、[[~pyplot.subplot_mosaic]]の対応する引数を使います。例：

  @@1@@

- 次のように[rcParams](ref:customizing-with-dynamic-rc-settings)で有効にします。

  @@2@@

これらは、以降の節で詳しく説明します。

:::warning[警告]

[[~pyplot.tight_layout]]を呼び出すと、*constrained layout*は無効になります！

:::

## 簡単な例 {#simple-example}

Axesのデフォルトの配置では、Axesのタイトル、軸ラベル、目盛りラベルが図の領域からはみ出して、切り取られることがあります。

@@3@@

これを防ぐには、Axesの位置を調整する必要があります。サブプロットの場合は、[[Figure.subplots_adjust]]を使ってサブプロットのパラメータを手動で調整できます。しかし、図を作るときにキーワード引数`layout="constrained"`を指定すれば、調整が自動的に行われます。

@@4@@

複数のサブプロットがあるときは、異なるAxesのラベルが重なることがよくあります。

@@5@@

`plt.subplots`の呼び出しで`layout="constrained"`を指定すると、レイアウトが適切に制約されます。

@@6@@

## カラーバー {#colorbars}

[[Figure.colorbar]]でカラーバーを作る場合は、そのための場所を空ける必要があります。*constrained layout*は、これを自動的に行います。`use_gridspec=True`を指定しても無視されることに注意してください。このオプションは、`tight_layout`でレイアウトを改善するためのものだからです。

:::note

[[~axes.Axes.pcolormesh]]のキーワード引数には、このドキュメントの中で呼び出しを揃えるために、辞書（`pc_kwargs`）を使います。

:::

@@7@@

`colorbar`の`ax`引数にAxesのリスト（または、そのほかの反復可能なコンテナー）を指定すると、*constrained layout*は、指定したAxesから場所を取ります。

@@8@@

Axesのグリッドの内側にあるAxesのリストを指定すると、カラーバーは適切に場所を奪い、隙間を残します。それでも、すべてのサブプロットの大きさは同じままです。

@@9@@

## 図全体のタイトル {#suptitle}

*constrained layout*は、[[~Figure.suptitle]]のための場所も空けられます。

@@10@@

## 凡例 {#legends}

凡例は、親のAxesの外側にも置けます。*constrained layout*は、[[axes.Axes.legend|Axes.legend()]]についてはこれを扱えるように設計されています。ただし、[[Figure.legend()]]で作られた凡例は、*constrained layout*では（まだ）*扱えません*。

@@11@@

ただし、これはサブプロットのレイアウトから場所を奪います。

@@12@@

凡例やそのほかのArtistがサブプロットのレイアウトから場所を*奪わない*ようにするには、`leg.set_in_layout(False)`を使えます。もちろん、凡例が切り取られることにもなりますが、そのあとで`fig.savefig('outname.png', bbox_inches='tight')`を呼び出す場合には便利です。ただし、保存したファイルで正しく表示されるようにするには、凡例の`get_in_layout`の状態をもう一度切り替えなければなりません。また、出力の前に*constrained layout*でAxesの大きさを調整したい場合は、手動で描画を実行する必要があります。

@@13@@

保存したファイルは次のようになります。

![凡例が図の右側にはみ出さずに保存された、2つのサブプロットの図](./img/constrained_layout_1b.png)

この不便さを避けるもっと良い方法は、[[Figure.legend]]が提供する凡例のメソッドを使うことです。

@@14@@

保存したファイルは次のようになります。

![Figure.legendで作った凡例のある、2つのサブプロットの図](./img/constrained_layout_2b.png)

## パディングと間隔 {#padding-and-spacing}

Axesのあいだのパディングは、横方向は*w_pad*と*wspace*で、縦方向は*h_pad*と*hspace*で制御します。これらは[[~layout_engine.ConstrainedLayoutEngine.set]]で変更できます。*w/h_pad*は、Axesの周りの最小の間隔をインチ単位で表します。

@@15@@

サブプロットのあいだの間隔は、さらに*wspace*と*hspace*で設定します。これらは、サブプロットのグループ全体の大きさに対する割合で指定します。これらの値が*w_pad*や*h_pad*より小さい場合は、代わりに固定のパディングが使われます。下の例では、端の間隔は上の例から変わらず、サブプロットのあいだの間隔だけが変わっていることに注意してください。

@@16@@

列が3つ以上ある場合、*wspace*はそのあいだで分け合われます。ここではwspaceが2つに分けられ、それぞれの列のあいだの*wspace*は0.1になります。

@@17@@

GridSpecにも、省略可能なキーワード引数*hspace*と*wspace*があり、*constrained layout*で設定したパディングの代わりに使われます。

@@18@@

### カラーバーのある場合の間隔 {#spacing-with-colorbars}

カラーバーは、親から*pad*の距離だけ離れた場所に置かれます。*pad*は、親（複数の場合もあります）の幅に対する割合です。次のサブプロットまでの間隔は、*w/hspace*で決まります。

@@19@@

## rcParams {#rcparams}

スクリプトまたは`matplotlibrc`ファイルで設定できる[rcParams](ref:customizing-with-dynamic-rc-settings)が5つあります。どれも先頭に`figure.constrained_layout`が付きます。

- *use*：*constrained layout*を使うかどうか。デフォルトはFalseです
- *w_pad*、*h_pad*：Axesオブジェクトの周りのパディング。インチを表す浮動小数点数で、デフォルトは3./72.インチ（3ポイント）です
- *wspace*、*hspace*：サブプロットのグループのあいだの間隔。間隔を空けるサブプロットの幅に対する割合を表す浮動小数点数で、デフォルトは0.02です

@@20@@

## GridSpecとの併用 {#use-with-gridspec}

*constrained layout*は、[[~matplotlib.figure.Figure.subplots]]、[[~matplotlib.figure.Figure.subplot_mosaic]]、または[[~matplotlib.gridspec.GridSpec]]と[[~matplotlib.figure.Figure.add_subplot]]の組み合わせで使うことを想定しています。

以下の例では、`layout="constrained"`を指定していることに注意してください。

@@21@@

もっと複雑なgridspecのレイアウトもできます。ここでは、便利な関数[[~Figure.add_gridspec]]と[[~gridspec.SubplotSpec.subgridspec]]を使います。

@@22@@

上の例では、左の列と右の列で縦の範囲が揃っていないことに注意してください。2つのグリッドの上端と下端を揃えたい場合は、同じgridspecに入れる必要があります。また、Axesの高さがゼロにつぶれないように、図を大きくする必要もあります。

@@23@@

次の例では、2つのgridspecを使って、カラーバーが片方のpcolorの集まりだけに関係するようにしています。そのため、左の列が右の2つの列より広くなっていることに注意してください。もちろん、サブプロットを同じ大きさにしたいのであれば、必要なgridspecは1つだけです。同じ効果は、[[~Figure.subfigures]]を使っても得られます。

@@24@@

subgridspecを使う代わりに、Matplotlibは現在、[[~Figure.subfigures]]を提供しています。これも*constrained layout*で動作します。

@@25@@

## Axesの位置の手動での設定 {#manually-setting-axes-positions}

Axesの位置を手動で設定したほうがよい理由がある場合もあります。[[~axes.Axes.set_position]]を手動で呼び出すと、Axesの位置が設定され、*constrained layout*はそのAxesに影響しなくなります。（*constrained layout*は、移動したAxesのための場所を引き続き空けておくことに注意してください。）

@@26@@

## 縦横比を固定したAxesのグリッド：「compressed」レイアウト {#grids-of-fixed-aspect-ratio-axes-compressed-layout}

*constrained layout*は、Axesの「元の」位置のグリッドに対して働きます。しかし、Axesの縦横比が固定されている場合は、通常は片方の辺が短くなり、短くなった方向に大きな隙間が残ります。次の例では、Axesは正方形ですが、図がかなり横長なので、横方向に隙間があります。

@@27@@

これを直す分かりやすい方法の1つは、図の大きさをもっと正方形に近づけることです。ただし、隙間をちょうどなくすには試行錯誤が必要です。Axesの単純なグリッドでは、`layout="compressed"`を使えば、その作業を任せられます。

@@28@@

compressed layoutは、図の大きさや縦横比が変わっても、カラーバーの大きさを、縦横比を固定した親のAxesの大きさに合わせようとします。次の図では、カラーバーが親のAxesより高くなっています。

@@29@@

compressed layoutを使うと、カラーバーの高さが親のAxesの高さに一致し、見た目が揃います。

@@30@@

Axesがズームインまたはズームアウトされたり、図の大きさが変わったりすると、カラーバーの大きさは親のAxesに合わせて動的に変わります。この動作が望ましいかどうかは、用途によります。

@@31@@

## constrained layoutを手動で無効にする {#manually-turning-off-constrained-layout}

*constrained layout*は通常、図を描画するたびにAxesの位置を調整します。*constrained layout*による間隔は使いたいが、その後は更新したくない場合は、最初の描画を行ってから`fig.set_layout_engine('none')`を呼び出します。これは、目盛りラベルの長さが変わる可能性のあるアニメーションで役に立つかもしれません。

ツールバーを使うバックエンドでは、GUIイベントの`ZOOM`と`PAN`のあいだ、*constrained layout*が無効になることに注意してください。これにより、ズームやパンの最中にAxesの位置が変わるのを防ぎます。

## 制限 {#limitations}

### 互換性のない関数 {#incompatible-functions}

*constrained layout*は[[pyplot.subplot]]でも動作しますが、すべての呼び出しで行と列の数が同じ場合だけです。その理由は、配置の形が同じでない場合、[[pyplot.subplot]]を呼び出すたびに、新しい[[~gridspec.GridSpec]]インスタンスと*constrained layout*が作られるからです。したがって、次の例はうまく動作します。

@@32@@

しかし、次の例では、レイアウトがうまくいきません。

@@33@@

同様に、[[~matplotlib.pyplot.subplot2grid]]にも同じ制限があり、レイアウトをきれいにするには、nrowsとncolsを変えないようにする必要があります。

@@34@@

### そのほかの注意 {#other-caveats}

- *constrained layout*が考慮するのは、目盛りラベル、軸ラベル、タイトル、凡例だけです。そのため、ほかのArtistは切り取られたり、重なったりすることがあります。
- 目盛りラベル、軸ラベル、タイトルに必要な追加の場所は、Axesの元の位置に依存しないと仮定しています。これはたいてい正しいですが、まれにそうでない場合があります。
- バックエンドによってフォントの描画の仕方に小さな違いがあるため、結果はピクセル単位では一致しません。
- Axesの境界を越えるAxes座標を使ったArtistをAxesに追加すると、普通でないレイアウトになります。これは、[[~matplotlib.figure.Figure.add_artist]]を使って、Artistを[[~matplotlib.figure.Figure]]に直接追加すれば避けられます。例については[[~matplotlib.patches.ConnectionPatch]]を参照してください。

## デバッグ {#debugging}

*constrained layout*は、少し予想外の形で失敗することがあります。制約ソルバーを使っているため、数学的には正しくても、利用者の望むものとはまったく違う解が見つかることがあるのです。よくある失敗は、すべての大きさが、許される最小の値までつぶれてしまうことです。このようなことが起きる理由は、次の2つのどちらかです。

1. 描画を要求した要素のための場所が足りなかった。
2. バグがある。この場合は、https://github.com/matplotlib/matplotlib/issues でissueを作成してください。

バグがある場合は、外部のデータや（numpy以外の）依存関係を必要としない、それだけで完結した例を付けて報告してください。

## アルゴリズムについて {#notes-on-the-algorithm}

制約のアルゴリズムは比較的単純ですが、図のレイアウトの仕方が複雑なため、いくらか複雑な点があります。

Matplotlibのレイアウトは、[[~gridspec.GridSpec]]クラスによるgridspecを使って行われます。gridspecは、図を行と列に論理的に分割したもので、それらの行と列にあるAxesの相対的な幅を、*width_ratios*と*height_ratios*で設定します。

*constrained layout*では、それぞれのgridspecに*layoutgrid*が関連付けられます。*layoutgrid*には、列ごとに`left`と`right`の変数、行ごとに`bottom`と`top`の変数があり、さらに左、右、下、上のそれぞれに余白があります。それぞれの行では、その行のすべての装飾が収まるまで、上下の余白が広げられます。列と左右の余白も同様です。

### 単純な場合：Axesが1つ {#simple-case-one-axes}

Axesが1つの場合、レイアウトは単純です。図には、1列と1行からなる親のlayoutgridが1つあり、Axesを含むgridspecには、これも1行と1列からなる子のlayoutgridがあります。Axesのそれぞれの側に「装飾」のための場所が確保されます。コードでは、`do_constrained_layout()`の中の次のような処理で行われます。

@@35@@

ここで、`bbox`はAxesをちょうど囲む境界ボックスで、`pos`はその位置です。4つの余白がAxesの装飾を囲んでいることに注意してください。

@@36@@

### 単純な場合：Axesが2つ {#simple-case-two-axes}

複数のAxesがある場合、それらのレイアウトは単純な形で結び付けられます。この例では、左のAxesの装飾は右のものよりずっと大きいですが、下の余白は共有されており、大きいほうのxラベルが収まるだけの大きさになっています。共有されている上の余白も同様です。左と右の余白は共有されていないので、異なっていてもかまいません。

@@37@@

### 2つのAxesとカラーバー {#two-axes-and-colorbar}

カラーバーは、親のlayoutgridのセルの余白を広げる、もう1つの要素にすぎません。

@@38@@

### Gridspecに関連付けたカラーバー {#colorbar-associated-with-a-gridspec}

カラーバーがグリッドの複数のセルに属する場合は、それぞれのセルの余白を大きくします。

@@39@@

### 大きさの異なるAxes {#uneven-sized-axes}

GridspecのレイアウトでAxesの大きさを不揃いにする方法は2つあります。Gridspecの複数の行や列にまたがるように指定する方法と、幅と高さの比を指定する方法です。

ここでは、1つ目の方法を使います。中央の`top`と`bottom`の余白が、左の列の影響を受けないことに注意してください。これはアルゴリズムの意図的な判断で、右側の2つのAxesの高さは同じになりますが、左のAxesの高さの1/2にはなりません。これは、*constrained layout*を使わないときの`gridspec`の動作と一致しています。

@@40@@

工夫が必要な場合の1つは、余白の幅を制約するArtistがまったくない場合です。下の例では、列0の右の余白と列3の左の余白には、幅を決めるArtistがありません。そこで、Artistのある余白の幅のうち、最大のものを使います。これにより、すべてのAxesが同じ大きさになります。

@@41@@
