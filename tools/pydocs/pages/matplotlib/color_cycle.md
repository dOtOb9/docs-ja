# cyclerによるスタイル設定

複数の線があるプロットで、色やそのほかのスタイルのプロパティを制御する、独自のプロパティサイクルの設定を紹介します。

:::note

`cycler` APIのより完全なドキュメントは[こちら](https://matplotlib.org/cycler/)にあります。

:::

この例では、2つの異なるAPIを紹介します。

1. デフォルトのプロパティサイクルを指定するrcパラメータを設定する。これは、以降のすべてのAxesに影響します（すでに作成されたAxesには影響しません）。
2. 1組のAxesのプロパティサイクルを設定する。

@@1@@

まず、サンプルデータを生成します。ここでは、位相をずらした4つの正弦曲線です。

@@2@@

`yy`の形状は次のとおりです。

@@3@@

したがって、`yy[:, i]`は、`i`番目のずらした正弦曲線になります。[[matplotlib.pyplot.rc]]を使って、デフォルトの`prop_cycle`を設定しましょう。2つの`cycler`を足し合わせて（`+`）、色のcyclerと線のスタイルのcyclerを組み合わせます。異なるcyclerの組み合わせについて詳しくは、このチュートリアルの最後を参照してください。

@@4@@

次に、上下に並んだ2つのAxesを持つ図を生成します。最初のAxesでは、デフォルトのcyclerを使ってプロットします。2つ目のAxesでは、[[matplotlib.axes.Axes.set_prop_cycle]]を使って`prop_cycle`を設定します。これは、この[[matplotlib.axes.Axes]]インスタンスの`prop_cycle`だけを設定します。ここでは、色のcyclerと線の幅のcyclerを組み合わせた、2つ目の`cycler`を使います。

@@5@@

## `matplotlibrc`ファイルやスタイルファイルで`prop_cycle`を設定する {#setting-prop-cycle-in-the-matplotlibrc-file-or-style-files}

独自のcyclerは、`matplotlibrc`ファイルやスタイルファイル（`style.mplstyle`）の`axes.prop_cycle`でも設定できます。例：

@@6@@

色については、[名前の付いたカラーシーケンス](doc:gallery/color/color_sequences.html)のどれかを、1つの文字列で指定できます。

@@7@@

それぞれの色に1文字の名前がある場合は、次のようにもできます。

@@8@@

## 複数のプロパティを循環させる {#cycling-through-multiple-properties}

cyclerは足し合わせられます。

@@9@@

結果は次のとおりです。

@@10@@

cyclerは掛け合わせることもできます。

@@11@@

結果は次のとおりです。

@@12@@
