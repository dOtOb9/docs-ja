# ndarrayをインデックス指定する方法

:::info[関連項目]
[ndarrayのインデックス指定](doc:user/basics.indexing.html)
:::

このページでは、よくある例を取り上げます。インデックス指定の詳しい解説は、[ndarrayのインデックス指定](doc:user/basics.indexing.html)を参照してください。

## 特定の行や任意の列へのアクセス {#access-specific-arbitrary-rows-and-columns}

[スライスとストライド](doc:user/basics.indexing.html#slicing-and-striding)のような[基本インデックス指定](doc:user/basics.indexing.html#basic-indexing)の機能と、[次元を扱うためのインデックス指定の道具](doc:user/basics.indexing.html#dimensional-indexing-tools)を使います。

@@1@@

インデックス指定の操作の出力は、元のオブジェクトと形状が異なることがあります。インデックス指定のあとも元の次元を保つには、[[newaxis]]を使えます。このようなほかの道具を使うには、[次元を扱うためのインデックス指定の道具](doc:user/basics.indexing.html#dimensional-indexing-tools)を参照してください。

@@2@@

変数もインデックスに使えます。

@@3@@

インデックスの変数で[slice](https://docs.python.org/ja/3/glossary.html#term-slice)と[Ellipsis](https://docs.python.org/ja/3/library/constants.html#Ellipsis)を使う方法は、[プログラムの中で可変個のインデックスを扱う](doc:user/basics.indexing.html#dealing-with-variable-indices)を参照してください。

### 列のインデックス指定 {#index-columns}

列をインデックス指定するには、最後の軸をインデックス指定する必要があります。目的の次元数を得るには、[次元を扱うためのインデックス指定の道具](doc:user/basics.indexing.html#dimensional-indexing-tools)を使います。

@@4@@

各列の特定の要素をインデックス指定するには、次のように[高度なインデックス指定](doc:user/basics.indexing.html#advanced-indexing)を利用します。

@@5@@

`row_indices`と`column_indices`を使って、高度なインデックス指定を行います。

@@6@@

### 特定の軸に沿ったインデックス指定 {#index-along-a-specific-axis}

[[take]]を使います。[[take_along_axis]]と[[put_along_axis]]も参照してください。

@@7@@

## 大きな行列の部分集合の作成 {#create-subsets-of-larger-matrices}

[スライスとストライド](doc:user/basics.indexing.html#slicing-and-striding)を使って、大きな配列のまとまった部分にアクセスします。

@@8@@

少し複雑になりますが、高度なインデックス指定でも同じことができます。[高度なインデックス指定はコピーを作成する](doc:user/basics.copies.html#indexing-operations)ことを覚えておいてください。

@@9@@

[[mgrid]]を使ってインデックスを生成することもできます。

@@10@@

## 値の絞り込み {#filter-values}

### ゼロでない要素 {#non-zero-elements}

[[nonzero]]を使うと、ゼロでない要素のインデックスの配列を、次元ごとに並べたタプルが得られます。

@@11@@

[[flatnonzero]]を使うと、ndarrayを平坦化したものの中でゼロでない要素のインデックスを取得できます。

@@12@@

### 任意の条件 {#arbitrary-conditions}

[[where]]を使って条件に基づくインデックスを生成し、[高度なインデックス指定](doc:user/basics.indexing.html#advanced-indexing)を使います。

@@13@@

または、[ブール配列によるインデックス指定](doc:user/basics.indexing.html#boolean-indexing)を使います。

@@14@@

### 絞り込んだあとの値の置き換え {#replace-values-after-filtering}

絞り込みと代入を組み合わせて、目的の値を置き換えます。

@@15@@

## 最大値と最小値のインデックスの取得 {#fetch-indices-of-max-min-values}

[[argmax]]と[[argmin]]を使います。

@@16@@

`axis`キーワードを使うと、特定の軸に沿った最大値と最小値のインデックスが得られます。

@@17@@

`keepdims`を`True`にすると、縮約された軸が、サイズ1の次元として結果に残ります。

@@18@@

N次元配列に含まれる(N-1)次元配列のそれぞれについて、最大値や最小値のインデックスを得るには、次のようにします。まず[[reshape]]で配列を2次元配列に変形し、`axis=1`に沿って[[argmax]]か[[argmin]]を適用します。次に[[unravel_index]]で、スライスごとの値のインデックスを復元します。

@@19@@

返された1つ目の配列は、元の配列の軸1に沿ったインデックスを、2つ目の配列は軸2に沿ったインデックスを含んでいます。したがって、`x[0]`の最大値は`x[0, 1, 2]`です。

## 同じndarrayを何度も効率よくインデックス指定する {#index-the-same-ndarray-multiple-times-efficiently}

基本インデックス指定は[ビュー](doc:glossary.html#term-view)を、高度なインデックス指定は[コピー](doc:glossary.html#term-copy)を作ることに注意が必要です。コピーのほうが計算の効率は下がります。そのため、可能なところでは、高度なインデックス指定ではなく基本インデックス指定を使うようにしてください。

## 参考資料 {#further-reading}

Nicolas Rougierの[100 NumPy exercises](https://github.com/rougier/numpy-100)は、インデックス指定をほかの操作と組み合わせる方法をよく示しています。次の練習問題は、特にインデックス指定に焦点を当てています：[6](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#6-create-a-null-vector-of-size-10-but-the-fifth-value-which-is-1-)、[8](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#8-reverse-a-vector-first-element-becomes-last-)、[10](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#10-find-indices-of-non-zero-elements-from-120040-)、[15](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#15-create-a-2d-array-with-1-on-the-border-and-0-inside-)、[16](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#16-how-to-add-a-border-filled-with-0s-around-an-existing-array-)、[19](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#19-create-a-8x8-matrix-and-fill-it-with-a-checkerboard-pattern-)、[20](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#20-consider-a-678-shape-array-what-is-the-index-xyz-of-the-100th-element-)、[45](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#45-create-random-vector-of-size-10-and-replace-the-maximum-value-by-0-)、[59](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#59-how-to-sort-an-array-by-the-nth-column-)、[64](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#64-consider-a-given-vector-how-to-add-1-to-each-element-indexed-by-a-second-vector-be-careful-with-repeated-indices-)、[65](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#65-how-to-accumulate-elements-of-a-vector-x-to-an-array-f-based-on-an-index-list-i-)、[70](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#70-consider-the-vector-1-2-3-4-5-how-to-build-a-new-vector-with-3-consecutive-zeros-interleaved-between-each-value-)、[71](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#71-consider-an-array-of-dimension-553-how-to-multiply-it-by-an-array-with-dimensions-55-)、[72](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#72-how-to-swap-two-rows-of-an-array-)、[76](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#76-consider-a-one-dimensional-array-z-build-a-two-dimensional-array-whose-first-row-is-z0z1z2-and-each-subsequent-row-is--shifted-by-1-last-row-should-be-z-3z-2z-1-)、[80](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#80-consider-an-arbitrary-array-write-a-function-that-extracts-a-subpart-with-a-fixed-shape-and-centered-on-a-given-element-pad-with-a-fill-value-when-necessary-)、[81](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#81-consider-an-array-z--1234567891011121314-how-to-generate-an-array-r--1234-2345-3456--11121314-)、[84](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#84-extract-all-the-contiguous-3x3-blocks-from-a-random-10x10-matrix-)、[87](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#87-consider-a-16x16-array-how-to-get-the-block-sum-block-size-is-4x4-)、[90](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#90-given-an-arbitrary-number-of-vectors-build-the-cartesian-product-every-combination-of-every-item-)、[93](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#93-consider-two-arrays-a-and-b-of-shape-83-and-22-how-to-find-rows-of-a-that-contain-at-least-one-element-of-each-row-of-b-regardless-of-the-order-of-the-elements-in-b)、[94](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises_with_solutions.md#94-considering-a-10x3-matrix-extract-rows-with-unequal-values-eg-223-)。
