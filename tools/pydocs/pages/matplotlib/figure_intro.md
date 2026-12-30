# Figure入門

@@1@@

Matplotlibの可視化を見るとき、目にしているのはほとんどの場合、[[~figure.Figure]]の上に置かれたArtistです。上の例では、青い領域が図で、[[Figure.add_subplot|add_subplot]]が[[~figure.Figure]]に[[~axes.Axes]]のArtistを追加しています（[図の構成要素](ref:figure_parts)を参照）。もっと複雑な可視化では、複数のAxes、カラーバー、凡例、注釈をFigureに追加できます。Axes自体にも複数のArtistを追加できます（例：`ax.plot`や`ax.imshow`）。

## Figureの表示 {#viewing-figures}

Figureの作り方は下で詳しく説明しますが、まずFigureの表示方法を理解しておくと役に立ちます。表示方法は、Matplotlibをどのように使っているかと、どの[バックエンド](ref:what-is-a-backend)を使っているかによって異なります。

### ノートブックとIDE {#notebooks-and-ides}

![inlineバックエンドを使ってJupyter Notebookで生成した図の画像](./img/FigureInline.png)

*[Jupyter Notebook](https://jupyter.org)のスクリーンショット。図は、デフォルトの[inline](https://github.com/ipython/matplotlib-inline)バックエンドで生成しています。*

ノートブック（[Jupyter](https://jupyter.org)など）や、ノートブックを描画するIDE（PyCharm、VSCodeなど）を使っている場合、コードセルを実行したときにMatplotlibのFigureを描画するバックエンドがあります。Jupyterのデフォルトのバックエンド（`%matplotlib inline`）は、静的なプロットを作ります。このとき、図の大きさは、デフォルトではFigureに追加したArtistをぴったり囲むように切り詰めまたは拡張されます（下の[Figureの保存](#saving-figures)を参照）。Jupyterで対話的なプロットを使うには、IPythonの「マジック」が必要です。`jupyter lab`または`notebook>=7`では、[ipympl](https://matplotlib.org/ipympl/)バックエンド用の`%matplotlib widget`などを使います。`notebook<7`または`nbclassic`では、Matplotlibの[notebook](ref:jupyter_notebooks_jupyterlab)用の`%matplotlib notebook`を使います。

:::note

[ipympl](https://matplotlib.org/ipympl/)バックエンドは別のパッケージです。[ipymplのインストール](ref:ipympl_install)を参照してください。

:::

![notebookバックエンドを使ってJupyter Notebookで生成した、ツールバー付きの図の画像](./img/FigureNotebook.png)

*`%matplotlib notebook`マジックで生成した対話的な図のある、Jupyter Notebookのスクリーンショット。[JupyterLab](https://jupyterlab.readthedocs.io/en/stable/)を使っている場合は、似た機能の[widget](https://matplotlib.org/ipympl/)バックエンドも試してください。*

:::info[関連項目]

[対話的な図](ref:interactive_figures)

:::

### 単独のスクリプトと対話的な使用 {#standalone-scripts-and-interactive-use}

ウィンドウシステムのあるクライアントを使っている場合、Figureを画面に描画するために使える[バックエンド](ref:what-is-a-backend)がいくつもあります。通常は、PythonのQt、Tk、Wxツールキットか、ネイティブのMacOSバックエンドを使います。バックエンドは、利用者の[matplotlibrc](ref:customizing-with-matplotlibrc-files)で選ぶか、セッションやスクリプトの始めに`matplotlib.use('QtAgg')`などを呼び出して選ぶのが一般的です。

![QtAggバックエンドを使ってスクリプトから生成した図の画像](./img/FigureQtAgg.png)

*Pythonスクリプトで生成し、QtAggバックエンドを使って表示したFigureのスクリーンショット。*

スクリプトから実行した場合や、対話的に（たとえば[IPythonシェル](https://ipython.readthedocs.io/en/stable/)から）実行した場合、`plt.show()`を呼び出すまでFigureは表示されません。Figureは新しいGUIウィンドウに表示され、通常は、ズーム、パンなど、Figureを操作するためのツールバーが付いています。デフォルトでは、Figureのウィンドウを閉じるまで、`plt.show()`がスクリプトやシェルのそれ以降の操作をブロックします。ただし、目的によってはこれを無効にできます。詳しくは[対話モード](ref:controlling-interactive)を参照してください。

ウィンドウシステムを使えないクライアントでは、代わりに「Agg」バックエンドを使ってFigureが描かれることに注意してください。この場合、図を表示できませんが、[保存](#saving-figures)はできます。

:::info[関連項目]

[対話的な図](ref:interactive_figures)

:::

## Figureの作成 {#creating-figures}

図を作る最も一般的な方法は、[pyplot](ref:pyplot_tutorial)インターフェースを使うことです。[Matplotlibのアプリケーションインターフェース](ref:api_interfaces)で述べているように、pyplotインターフェースには2つの役割があります。1つは、バックエンドを起動し、GUIウィンドウを管理することです。もう1つは、AxesとArtistのグローバルな状態を持つことで、プロットのメソッドを短い形のAPIで使えるようにします。上の例では、1つ目の目的でpyplotを使い、Figureオブジェクト`fig`を作っています。副作用として、`fig`はpyplotのグローバルな状態にも追加され、[[~pyplot.gcf]]で参照できます。

Figureを作るときは、通常、AxesかAxesのグリッドも必要です。そのため、[[~pyplot.figure]]のほかに、FigureといくつかのAxesの両方を返す便利なメソッドがあります。単純なAxesのグリッドは、[[pyplot.subplots]]で作れます（これは[[Figure.subplots]]を包んだだけのものです）。

@@2@@

もっと複雑なグリッドは、[[pyplot.subplot_mosaic]]で作れます（これは[[Figure.subplot_mosaic]]を包んだものです）。

@@3@@

Figureの中に入れ子のレイアウトを作り、同じサブプロットのグリッドを共有しない、2つ以上のAxesの集まりを置きたいこともあります。[[~Figure.add_subfigure]]か[[~Figure.subfigures]]を使うと、親のFigureの中に仮想的な図を作れます。詳しくは[Figure subfigures](doc:gallery/subplots_axes_and_figures/subfigures.html)を参照してください。

@@4@@

pyplotインターフェースを使わずに、[[~figure.Figure]]のインスタンスを直接作ることもできます。通常、これが必要になるのは、pyplotのグローバルな状態を持たせたくない、独自のGUIアプリケーションやサービスを作る場合だけです。その方法の例は、[GUIへの埋め込み](ref:user_interfaces)の例を参照してください。

### Figureのオプション {#figure-options}

図を作るときに使えるオプションがいくつかあります。画面上のFigureの大きさは、*figsize*と*dpi*で設定します。*figsize*は、インチ単位（または、72タイポグラフィポイントの単位）のFigureの`(幅, 高さ)`です。*dpi*は、図を1インチあたり何ピクセルで描画するかです。Figureを、指定した物理的な大きさで画面に表示するには、*dpi*をグラフィックスシステムの*dpi*と同じ値に設定します。現在の多くのグラフィックスシステムでは「dpi比」を使って、1つのグラフィックスピクセルを何個の画面ピクセルで表すかを指定します。Matplotlibは、図に渡された*dpi*にdpi比を適用して解像度を高くするので、図には小さいほうの値を渡してください。

*facecolor*、*edgecolor*、*linewidth*、*frameon*オプションは、どれも名前から予想されるとおりに図の見た目を変えます。*frameon*を*False*に設定すると、図が透明になります。

最後に、*layout*引数で図のレイアウトエンジンを指定できます。現在、Matplotlibには[「constrained」](ref:constrainedlayout_guide)、[「compressed」](ref:compressed_layout)、[「tight」](ref:tight_layout_guide)のレイアウトエンジンがあります。これらは、目盛りラベルが重ならないようにFigureの中の軸の大きさを変え、軸をそろえようとします。多くのよくある場合に、図のArtistを手動で調整する手間を大幅に減らせます。

### Artistの追加 {#adding-artists}

[[~figure.Figure]]クラスには、[[~figure.Figure]]または[[~figure.SubFigure]]にArtistを追加するためのメソッドがいくつもあります。最もよく使うのは、さまざまな構成のAxesを追加するもの（[[~Figure.add_axes]]、[[~Figure.add_subplot]]、[[~Figure.subplots]]、[[~Figure.subplot_mosaic]]）と、サブ図を追加するもの（[[~Figure.subfigures]]）です。カラーバーは、Figureのレベルで、AxesまたはAxesのグループに追加します（[[~Figure.colorbar]]）。Figureのレベルの凡例も作れます（[[~Figure.legend]]）。そのほかのArtistには、図全体のラベル（[[~Figure.suptitle]]、[[~Figure.supxlabel]]、[[~Figure.supylabel]]）とテキスト（[[~Figure.text]]）があります。さらに、低レベルのArtistは、[[~Figure.add_artist]]を使って直接追加できます。通常は、適切な変換を使うように注意します。よく使う変換には、各方向に0から1の範囲で、現在のFigureの大きさに対する比率を表す`Figure.transFigure`と、Figureの左下隅からのインチの物理単位になる`Figure.dpi_scale_trans`があります（詳しくは[変換チュートリアル](ref:transforms_tutorial)を参照）。

## Figureの保存 {#saving-figures}

最後に、Figureは[[~Figure.savefig]]メソッドを使ってディスクに保存できます。`fig.savefig('MyFigure.png', dpi=200)`は、PNG形式の図を、解像度200ドット/インチで、ディスク上の現在のディレクトリのファイル`MyFigure.png`に保存します。ファイル名には、ファイルシステム上の任意の場所への相対パスか絶対パスを含められます。

PNG、GIF、JPEG、TIFFのようなラスター形式や、PDF、EPS、SVGのようなベクター形式を含む、多くの種類の出力に対応しています。

デフォルトでは、保存されるFigureの大きさは、Figureの大きさ（インチ単位）と、ラスター形式の場合は*dpi*によって決まります。*dpi*を設定しなければ、Figureの*dpi*が使われます。Figureに、[ラスタライズ](doc:gallery/misc/rasterization_demo.html)されたArtistが含まれている場合は、PDFのようなベクター形式でも*dpi*に意味があることに注意してください。指定した*dpi*が、ラスタライズされたオブジェクトの解像度になります。

savefigの*bbox_inches*引数を使うと、Figureの大きさを変えられます。これは手動で、やはりインチ単位で指定できます。しかし、最もよく使うのは`bbox_inches='tight'`です。このオプションは、図の中のすべてのArtistをぴったり囲むように、必要に応じて図の大きさを切り詰めたり広げたりします。周りにはわずかな余白が付き、その大きさは*pad_inches*で指定できます。デフォルトは0.1インチです。次のプロットの破線の枠は、savefigで`bbox_inches='tight'`を使った場合に保存される、図の範囲を示しています。

@@5@@
