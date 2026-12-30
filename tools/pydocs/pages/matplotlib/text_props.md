# テキストのプロパティとレイアウト

Matplotlibでテキストのプロパティとレイアウトを制御する方法を説明します。

[[matplotlib.text.Text]]インスタンスにはさまざまなプロパティがあり、[[~Axes.set_title]]、[[~Axes.set_xlabel]]、[[~Axes.text]]などのキーワード引数で設定できます。

| プロパティ | 値の型 |
| --- | --- |
| alpha | [float](https://docs.python.org/ja/3/library/functions.html#float) |
| backgroundcolor | Matplotlibの任意の[色](ref:colors_def) |
| bbox | [[~matplotlib.patches.Rectangle]]のプロパティの辞書に、ポイント単位のパディングを表すキー`'pad'`を加えたもの |
| clip_box | matplotlib.transform.Bboxインスタンス |
| clip_on | bool |
| clip_path | [[~matplotlib.path.Path]]インスタンスと[[~matplotlib.transforms.Transform]]インスタンス、または[[~matplotlib.patches.Patch]] |
| color | Matplotlibの任意の[色](ref:colors_def) |
| family | \[ `'serif'` \| `'sans-serif'` \| `'cursive'` \| `'fantasy'` \| `'monospace'` \] |
| fontproperties | [[~matplotlib.font_manager.FontProperties]] |
| horizontalalignmentまたはha | \[ `'center'` \| `'right'` \| `'left'` \] |
| label | 任意の文字列 |
| linespacing | [float](https://docs.python.org/ja/3/library/functions.html#float) |
| multialignment | \[ `'left'` \| `'right'` \| `'center'` \] |
| nameまたはfontname | 文字列。例：\[ `'Sans'` \| `'Courier'` \| `'Helvetica'` ...\] |
| picker | \[None\|float\|bool\|callable\] |
| position | (x, y) |
| rotation | \[ 度単位の角度 \| `'vertical'` \| `'horizontal'` \] |
| sizeまたはfontsize | \[ ポイント単位の大きさ \| 相対的な大きさ。例：`'small'`、`'x-large'` \] |
| styleまたはfontstyle | \[ `'normal'` \| `'italic'` \| `'oblique'` \] |
| text | 文字列、または「%s」変換で出力できる任意のもの |
| transform | [[~matplotlib.transforms.Transform]]のサブクラス |
| variant | \[ `'normal'` \| `'small-caps'` \] |
| verticalalignmentまたはva | \[ `'center'` \| `'top'` \| `'bottom'` \| `'baseline'` \] |
| visible | bool |
| weightまたはfontweight | \[ `'normal'` \| `'bold'` \| `'heavy'` \| `'light'` \| `'ultrabold'` \| `'ultralight'` \] |
| x | [float](https://docs.python.org/ja/3/library/functions.html#float) |
| y | [float](https://docs.python.org/ja/3/library/functions.html#float) |
| zorder | 任意の数値 |

## テキストの配置 {#text-alignment}

テキストは、配置の引数`horizontalalignment`、`verticalalignment`、`multialignment`を使ってレイアウトできます。`horizontalalignment`は、テキストの位置引数xが、テキストのバウンディングボックスの左、中央、右のどれを示すかを制御します。`verticalalignment`は、テキストの位置引数yが、テキストのバウンディングボックスの下、中央、上のどれを示すかを制御します。`multialignment`は改行で区切った文字列だけに使い、各行を左揃え、中央揃え、右揃えのどれにするかを制御します。次の例は、[[~matplotlib.pyplot.text]]コマンドを使って、さまざまな配置の可能性を示したものです。コード全体で使っている`transform=ax.transAxes`は、座標がAxesのバウンディングボックスを基準に指定されていることを示します。(0, 0)がAxesの左下、(1, 1)が右上です。

@@1@@

## 相対的なフォントの大きさ {#relative-font-sizes}

フォントの大きさは、ポイント単位か、デフォルトのフォントの大きさに対する相対的な大きさを示す文字列で指定できます。相対的なフォントの大きさとして有効な値は次のとおりです。

| 相対的なフォントの大きさ | デフォルトのフォントの大きさに対する倍率 |
| --- | --- |
| xx-small | 0.579 |
| x-small | 0.694 |
| small | 0.833 |
| medium | 1.000 |
| large | 1.200 |
| x-large | 1.440 |
| xx-large | 1.728 |

## デフォルトのフォント {#default-font}

基本のデフォルトフォントは、一連のrcParamsで制御します。数式のフォントを設定するには、`mathtext`で始まるrcParamsを使います（[mathtext](ref:mathtext-fonts)を参照）。

| rcParam | 使い方 |
| --- | --- |
| `'font.family'` | （利用者のマシンにインストールされている）フォントファミリーのリスト、または`{'cursive', 'fantasy', 'monospace', 'sans', 'sans serif', 'sans-serif', 'serif'}`、あるいはその両方。 |
| `'font.style'` | デフォルトのスタイル。例：`'normal'`、`'italic'`。 |
| `'font.variant'` | デフォルトのバリアント。例：`'normal'`、`'small-caps'`（未テスト） |
| `'font.stretch'` | デフォルトの幅。例：`'normal'`、`'condensed'`（未完成） |
| `'font.weight'` | デフォルトの太さ。文字列または整数。 |
| `'font.size'` | ポイント単位のデフォルトのフォントの大きさ。相対的なフォントの大きさ（`'large'`、`'x-small'`）は、この大きさを基準に計算される。 |

Matplotlibは、Helvetica、Timesなど、利用者のコンピュータにインストールされているフォントファミリーを使えます。フォントファミリーは、総称ファミリーの別名（`{'cursive', 'fantasy', 'monospace', 'sans', 'sans serif', 'sans-serif', 'serif'}`）でも指定できます。

:::note
使えるフォントの完全な一覧を得るには、次のようにします。

@@2@@
:::

総称ファミリーの別名と実際のフォントファミリーの対応（[デフォルトのrcParams](ref:customizing)で触れています）は、次のrcParamsで制御します。

| CSSに基づく総称ファミリーの別名 | 対応を指定するrcParam |
| --- | --- |
| `'serif'` | `'font.serif'` |
| `'monospace'` | `'font.monospace'` |
| `'fantasy'` | `'font.fantasy'` |
| `'cursive'` | `'font.cursive'` |
| `{'sans', 'sans serif', 'sans-serif'}` | `'font.sans-serif'` |

総称ファミリー名が`'font.family'`に含まれている場合、その項目は、対応するrcParamのすべての項目に置き換えられます。次に例を示します。

@@3@@

## 非ラテン文字のグリフを含むテキスト {#text-with-non-latin-glyphs}

v2.0から、[デフォルトのフォント](ref:default_changes_font)であるDejaVuには、多くの西洋のアルファベットのグリフが入っています。しかし、中国語、韓国語、日本語などのほかの文字体系のグリフは入っていません。

必要なコードポイントをサポートするフォントをデフォルトのフォントに設定するには、フォント名を`'font.family'`の先頭に追加するか（推奨）、使いたい別名のリストの先頭に追加します。

@@4@@

総称ファミリーの別名のリストに入っているのは、Matplotlibに同梱されているフォント（したがって100%の確率で見つかる）か、ほとんどのシステムに存在する可能性がとても高いフォントです。

独自のフォントファミリーを設定するときは、最後の手段として、フォントファミリーのリストの末尾に総称ファミリーを追加しておくとよいでしょう。

`.matplotlibrc`ファイルで設定することもできます。

@@5@@

Artistごとに使うフォントを制御するには、[テキストのプロパティとレイアウト](ref:text_props)で説明しているキーワード引数*name*、*fontname*、*fontproperties*を使います。

Linuxでは、[fc-list](https://linux.die.net/man/1/fc-list)がフォント名を見つけるのに便利なツールです。たとえば、次のコマンドは、

@@6@@

中国語をサポートするフォントをすべて一覧にします。
