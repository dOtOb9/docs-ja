# Tight layoutガイド

tight-layoutを使って、プロットを図の中にきれいに収める方法を説明します。

:::tip[ヒント]

*tight_layout*は、Matplotlibの最初のレイアウトエンジンでした。通常は、より新しく高機能な[constrained layout](ref:constrainedlayout_guide)を代わりに使ってください。

:::

*tight_layout*は、サブプロットが図の領域に収まるように、サブプロットのパラメータを自動的に調整します。これは実験的な機能で、うまくいかない場合もあります。調べるのは、目盛りラベル、軸ラベル、タイトルの範囲だけです。

## 簡単な例 {#simple-example}

Axesのデフォルトの配置では、Axesのタイトル、軸ラベル、目盛りラベルが図の領域からはみ出して、切り取られることがあります。

@@1@@

これを防ぐには、Axesの位置を調整する必要があります。サブプロットの場合は、[[Figure.subplots_adjust]]を使ってサブプロットのパラメータを手動で調整できます。[[Figure.tight_layout]]は、これを自動的に行います。

@@2@@

[[matplotlib.pyplot.tight_layout]]がサブプロットのパラメータを調整するのは、呼び出されたときだけであることに注意してください。図が描き直されるたびにこの調整を行うには、`fig.set_tight_layout(True)`を呼び出すか、同じことですが、[[rc:figure.autolayout]]を`True`に設定します。

複数のサブプロットがあるときは、異なるAxesのラベルが重なることがよくあります。

@@3@@

[[~matplotlib.pyplot.tight_layout]]は、重なりが最小になるように、サブプロットのあいだの間隔も調整します。

@@4@@

[[~matplotlib.pyplot.tight_layout]]は、キーワード引数*pad*、*w_pad*、*h_pad*を受け取れます。これらは、図の縁の周りとサブプロットのあいだに加えるパディングを制御します。パディングは、フォントサイズに対する割合で指定します。

@@5@@

サブプロットの大きさが異なっていても、グリッドの指定に互換性がある限り、[[~matplotlib.pyplot.tight_layout]]は動作します。下の例では、*ax1*と*ax2*は2x2のグリッドのサブプロットで、*ax3*は1x2のグリッドのサブプロットです。

@@6@@

[[~matplotlib.pyplot.subplot2grid]]で作ったサブプロットでも動作します。一般に、gridspecから作ったサブプロット（[Figureの中の複数のAxesの配置](ref:arranging_axes)）では動作します。

@@7@@

十分にテストしたわけではありませんが、aspectが「auto」でないサブプロット（画像のあるAxesなど）でも動作するようです。

@@8@@

## 注意点 {#caveats}

- [[~matplotlib.pyplot.tight_layout]]は、デフォルトではAxesのすべてのArtistを考慮します。レイアウトの計算からArtistを除くには、[[artist.Artist.set_in_layout|Artist.set_in_layout]]を呼び出します。
- `tight_layout`は、Artistに必要な追加の場所が、Axesの元の位置に依存しないと仮定しています。これはたいてい正しいですが、まれにそうでない場合があります。
- `pad=0`にすると、一部のテキストが数ピクセル切り取られることがあります。これはバグか現在のアルゴリズムの制限かもしれませんが、なぜ起きるのかははっきりしていません。当面は、0.3より大きいpadを使うことをおすすめします。
- `tight_layout`のアルゴリズムは、必ずしも収束しません。つまり、`tight_layout`を何度も呼び出すと、呼び出すたびにレイアウトがわずかに変わることがあります。

## GridSpecとの併用 {#use-with-gridspec}

GridSpecには独自の[[gridspec.GridSpec.tight_layout|GridSpec.tight_layout]]メソッドがあります（pyplotのAPIである[[pyplot.tight_layout]]も使えます）。

@@9@@

省略可能なパラメータ*rect*を指定することもできます。これは、サブプロットを収める境界ボックスを指定します。座標は正規化された図の座標で、デフォルトは(0, 0, 1, 1)（図全体）です。

@@10@@

ただし、図の左側に1つ、右側に1つのGridSpecを置くような、もっと複雑なレイアウトを手動で組み立てるために使うことはおすすめしません。そのような用途では、代わりに[入れ子のGridspec](doc:gallery/subplots_axes_and_figures/gridspec_nested.html)や[サブ図](doc:gallery/subplots_axes_and_figures/subfigures.html)を使ってください。

## 凡例と注釈 {#legends-and-annotations}

Matplotlib 2.2より前は、レイアウトを決める境界ボックスの計算に、凡例と注釈は含まれていませんでした。その後、これらのArtistも計算に加えられましたが、含めないほうがよいこともあります。たとえば次の例では、凡例のための場所を空けるために、Axesが少し縮むのは良いことかもしれません。

@@11@@

しかし、これが望ましくないこともあります（`fig.savefig('outname.png', bbox_inches='tight')`を使うときによくあります）。境界ボックスの計算から凡例を除くには、`leg.set_in_layout(False)`と設定するだけで、凡例は無視されます。

@@12@@

## AxesGrid1との併用 {#use-with-axesgrid1}

[[mpl_toolkits.axes_grid1]]は、限定的にサポートされています。

@@13@@

## カラーバー {#colorbar}

[[Figure.colorbar]]でカラーバーを作ると、親のAxesもサブプロットである限り、作成したカラーバーはサブプロットに描かれるので、[[Figure.tight_layout]]が動作します。

@@14@@

もう1つの方法は、AxesGrid1ツールキットを使って、カラーバー用のAxesを明示的に作ることです。

@@15@@
