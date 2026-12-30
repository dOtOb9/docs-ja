# 軸のスケール

デフォルトでは、Matplotlibは線形のスケールを使って軸にデータを表示します。Matplotlibは[対数スケール](https://en.wikipedia.org/wiki/Logarithmic_scale)や、そのほかのあまり一般的でないスケールもサポートしています。通常は、[[~axes.Axes.set_xscale]]または[[~axes.Axes.set_yscale]]メソッドを使って直接設定できます。

@@1@@

## loglogとsemilogx/y {#loglog-and-semilogx-y}

対数軸はとてもよく使われるので、同じことをする補助関数[[~axes.Axes.semilogy]]、[[~axes.Axes.semilogx]]、[[~axes.Axes.loglog]]が用意されています。

@@2@@

## そのほかの組み込みのスケール {#other-built-in-scales}

ほかにも使えるスケールがあります。登録されているスケールの一覧は、[[scale.get_scale_names]]で取得できます。

@@3@@

@@4@@

## スケールの省略可能な引数 {#optional-arguments-for-scales}

デフォルトのスケールの中には、省略可能な引数を持つものがあります。これらは、[[~matplotlib.scale]]のAPIリファレンスで、それぞれのスケールの項目に説明があります。プロットする対数の底（下の例では2）や、`'symlog'`の線形にするしきい値の範囲を変えられます。

@@5@@

## 任意の関数によるスケール {#arbitrary-function-scales}

利用者は、スケールのクラスを丸ごと定義して、それを[[~axes.Axes.set_xscale]]や[[~axes.Axes.set_yscale]]に渡せます（[独自のスケール](ref:custom_scale)を参照）。その近道として、「function」スケールを使い、追加の引数として`forward`関数と`inverse`関数を渡せます。次の例では、y軸に[メルカトル変換](https://en.wikipedia.org/wiki/Mercator_projection)を適用します。

@@6@@

## 「スケール」とは {#what-is-a-scale}

スケールは、軸に付けるオブジェクトです。クラスのドキュメントは[[~matplotlib.scale]]にあります。[[~axes.Axes.set_xscale]]と[[~axes.Axes.set_yscale]]は、対応するAxisオブジェクトにスケールを設定します。軸のスケールは、[[~axis.Axis.get_scale]]で調べられます。

@@7@@

スケールを設定すると、3つのことが行われます。1つ目は、データの値を軸に沿った位置に対応付ける変換を、軸に定義することです。この変換には、`get_transform`でアクセスできます。

@@8@@

軸の変換は比較的低レベルの概念ですが、`set_scale`が果たす重要な役割の1つです。

スケールを設定すると、そのスケールに適したデフォルトの目盛りロケーター（[[~ticker]]）と目盛りフォーマッターも設定されます。「log」スケールの軸には、10倍ごとに目盛りを選ぶ[[~ticker.LogLocator]]と、その目盛りに科学的表記を使う[[~ticker.LogFormatter]]が設定されます。

@@9@@
