# NULL許容ブールデータ型

## NAの値によるインデックス指定 {#indexing-with-na-values}

pandasでは、`NA`の値を含むブール配列でインデックス指定できます。`NA`は`False`として扱われます。

@@1@@

`NA`の値に対応する要素を残したい場合は、`fillna(True)`を使って手作業で埋められます。

@@2@@

（たとえば後で値を埋めるために）`df['new_col'] = pd.NA`で`NA`の値の列を作ると、新しい列の`dtype`は`object`に設定されます。この列の性能は、適切な型の場合より悪くなります。`df['new_col'] = pd.Series(pd.NA, dtype="boolean")`（または、`NA`に対応したほかの`dtype`）を使うほうがよいです。

@@3@@

## クリーネの論理演算 {#kleene-logical-operations}

[[arrays.BooleanArray]]は、`&`（論理積）、`|`（論理和）、`^`（排他的論理和）のような論理演算に、[クリーネの論理](https://en.wikipedia.org/wiki/Three-valued_logic#Kleene_and_Priest_logics)（3値論理と呼ばれることもあります）を実装しています。

次の表は、すべての組み合わせの結果を示します。これらの演算は対称なので、左辺と右辺を入れ替えても結果は変わりません。

| 式 | 結果 |
| --- | --- |
| `True & True` | `True` |
| `True & False` | `False` |
| `True & NA` | `NA` |
| `False & False` | `False` |
| `False & NA` | `False` |
| `NA & NA` | `NA` |
| `True \| True` | `True` |
| `True \| False` | `True` |
| `True \| NA` | `True` |
| `False \| False` | `False` |
| `False \| NA` | `NA` |
| `NA \| NA` | `NA` |
| `True ^ True` | `False` |
| `True ^ False` | `True` |
| `True ^ NA` | `NA` |
| `False ^ False` | `False` |
| `False ^ NA` | `NA` |
| `NA ^ NA` | `NA` |

演算に`NA`が含まれる場合、出力の値が`NA`になるのは、もう一方の入力だけでは結果を決められないときに限られます。たとえば、`True | NA`は`True`です。`True | True`も`True | False`も`True`だからです。この場合、`NA`の値を考える必要はありません。

一方、`True & NA`は`NA`です。`True & True`は`True`ですが、`True & False`は`False`なので、結果は`NA`が本当は`True`なのか`False`なのかによって決まり、出力を決められないからです。

これは、論理演算での`np.nan`の動作とは異なります。pandasは、`np.nan`を*出力では必ずfalse*として扱います。

論理和の場合は次のとおりです。

@@4@@

論理積の場合は次のとおりです。

@@5@@
