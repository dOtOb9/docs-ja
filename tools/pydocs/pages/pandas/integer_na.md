# NULL許容整数データ型

[[arrays.IntegerArray]]は、欠損値として[[NA]]を使います。

[欠損データの扱い](doc:user_guide/missing_data.html#missing-data)で見たように、pandasは主に`NaN`を使って欠損データを表します。`NaN`は浮動小数点数なので、欠損値が1つでもある整数の配列は、浮動小数点数にならざるをえません。あまり問題にならない場合もあるでしょう。しかし、整数の列がたとえば識別子の場合、浮動小数点数への変換は問題になることがあります。整数の中には、浮動小数点数では表せないものさえあります。

## 作成 {#construction}

pandasは、[[arrays.IntegerArray]]を使って、欠損値があるかもしれない整数データを表せます。これは、pandasの中に実装された[拡張型](doc:development/extending.html#extending-extension-types)です。

@@1@@

文字列の別名`"Int64"`も使えます（NumPyの`'int64'` dtypeと区別するために、大文字の`"I"`であることに注意してください）。

@@2@@

NAのような値は、すべて[[NA]]に置き換えられます。

@@3@@

この配列は、NumPy配列と同じように、[[DataFrame]]や[[Series]]に保存できます。

@@4@@

リストのようなオブジェクトをdtypeと一緒に[[Series]]のコンストラクターに渡すこともできます。

:::warning

現在、[[array()|pandas.array()]]と[[Series|pandas.Series()]]では、dtypeの推測の規則が異なります。[[array()|pandas.array()]]はNULL許容整数のdtypeを推測します。

@@5@@

後方互換性のため、[[Series]]はこれらを整数か浮動小数点数のdtypeと推測します。

@@6@@

混乱を避けるために、dtypeを明示的に渡すことをおすすめします。

@@7@@

将来、[[Series]]がNULL許容整数のdtypeを推測するオプションを用意するかもしれません。

:::

（たとえば後で値を埋めるために）`df['new_col'] = pd.NA`で`NA`の値の列を作ると、新しい列の`dtype`は`object`に設定されます。この列の性能は、適切な型の場合より悪くなります。`df['new_col'] = pd.Series(pd.NA, dtype="Int64")`（または、`NA`に対応したほかの`dtype`）を使うほうがよいです。

@@8@@

## 操作 {#operations}

整数の配列を含む操作は、NumPy配列と同じように動作します。欠損値は伝わり、必要に応じてデータは別のdtypeに変換されます。

@@9@@

これらのdtypeは、`DataFrame`の一部としても使えます。

@@10@@

これらのdtypeは、マージ、形状の変更、変換ができます。

@@11@@

[[DataFrame.sum()|sum()]]のような集約とgroupbyの操作も使えます。

@@12@@

## スカラーのNAの値 {#scalar-na-value}

[[arrays.IntegerArray]]は、スカラーの欠損値として[[NA]]を使います。欠けている要素を1つスライスすると、[[NA]]が返ります。

@@13@@
