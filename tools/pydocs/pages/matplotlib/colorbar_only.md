# カラーバーのカスタマイズのチュートリアル

このチュートリアルでは、単独のカラーバー、つまりプロットに付いていないカラーバーを作り、カスタマイズする方法を紹介します。

[[~Figure.colorbar]]には[[matplotlib.colorizer.ColorizingArtist]]が必要です。これは、データを色に変換する流れ（ノルムとカラーマップ）を保持する[[matplotlib.colorizer.Colorizer]]を含みます。プロットに付いていないカラーバーを作るには、関連付けられたデータのない基底クラス[[~colorizer.ColorizingArtist]]を直接インスタンス化します。

@@1@@

## 基本的な連続カラーバー {#basic-continuous-colorbar}

ここでは、目盛りとラベルのある、基本的な連続カラーバーを作ります。

[[~Figure.colorbar]]の呼び出しの引数は、[[~colorizer.ColorizingArtist]]、カラーバーを描くAxes、カラーバーの向きです。[[~colorizer.ColorizingArtist]]を作るには、まず、目的の*norm*と*cmap*を保持する[[~colorizer.Colorizer]]を作らなければなりません。

詳しくは[[~matplotlib.colorbar]]のAPIを参照してください。

@@2@@

## 既存のAxesの隣に付けるカラーバー {#colorbar-attached-next-to-a-pre-existing-axes}

このチュートリアルの例は（これを除いて）すべて、それ自身の図に単独のカラーバーを表示します。しかし、colorbar()の呼び出しに`cax=ax`（「*ax*の上にカラーバーを描く」という意味）ではなく`ax=ax`（「*ax*の隣にカラーバーを描く」という意味）を渡すと、既存のAxesである*ax*の*隣*にカラーバーを表示できます。

@@3@@

## 連続的なカラースケールによる、離散的で拡張されたカラーバー {#discrete-and-extended-colorbar-with-continuous-colorscale}

次の例は、連続的なカラーマップに基づいて離散的なカラーバーを作る方法を示しています。[[matplotlib.colors.BoundaryNorm]]を使って区間の境界を表します（境界は増加する順でなければなりません）。さらに、*extend*引数を渡して、「over」と「under」の色（ノルムの範囲の外にあるデータに使われる色）も表示します。

@@4@@

## 任意の色のカラーバー {#colorbar-with-arbitrary-colors}

次の例でも、離散的な区間の境界を表すために[[~colors.BoundaryNorm]]を使いますが、今度は[[matplotlib.colors.ListedColormap]]を使って、それぞれの区間に任意の色を関連付けます（区間の数は、色の数と同じでなければなりません）。

[[~Figure.colorbar]]には、追加の引数も渡します。

- 範囲外の値をカラーバーに表示するために、colorbar()の呼び出しで*extend*引数を使います。（これは、前の例のように、[[~colors.BoundaryNorm]]のコンストラクターに*extend*引数を渡すのと同等です。）
- カラーバーのそれぞれの部分の長さを、対応する区間に比例させるために、colorbar()の呼び出しで*spacing*引数を使います。

@@5@@

## 拡張部分の長さをカスタマイズしたカラーバー {#colorbar-with-custom-extension-lengths}

離散的な区間のあるカラーバーでは、拡張部分の長さをカスタマイズできます。それぞれの拡張部分の長さを、内側の色の長さと同じにするには、`extendfrac='auto'`を使います。

@@6@@
