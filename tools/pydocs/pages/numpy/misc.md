# そのほか

## IEEE 754の浮動小数点の特別な値 {#ieee-754-floating-point-special-values}

numpyで定義されている特別な値：[nan](doc:reference/constants.html#numpy.nan)、[inf](doc:reference/constants.html#numpy.inf)

NaNは、（元の値が何だったかを気にしないなら）簡易的なマスクとして使えます。

注：NaNかどうかを等価性で調べることはできません。次に例を示します。

@@1@@

@@2@@

@@3@@

@@4@@

特別な値に関係するほかの関数は次のとおりです。

- [[isnan]]：値がnanならTrue
- [[isinf]]：値がinfならTrue
- [[isfinite]]：nanでもinfでもなければTrue
- [[nan_to_num]]：nanを0に、infを浮動小数点数の最大値に、-infを浮動小数点数の最小値に対応付ける

次の関数は通常の関数に対応していますが、nanを結果から除外します。

- [[nansum]]
- [[nanmax]]
- [[nanmin]]
- [[nanargmax]]
- [[nanargmin]]

@@5@@
