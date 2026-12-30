# バックエンド

## バックエンドとは {#what-is-a-backend}

バックエンドは、Matplotlibの図（[Figure入門](ref:figure-intro)を参照）を画面に表示したり、ファイルに書き出したりするために使います。ウェブサイトのドキュメントやメーリングリストには「バックエンド」という言葉がよく出てきますが、新しい利用者の多くはこの用語に戸惑います。Matplotlibは、さまざまな用途と出力形式に対応しています。Pythonのシェルから対話的にMatplotlibを使い、コマンドを入力するとプロットのウィンドウが現れるようにしている人もいます。[Jupyter](https://jupyter.org)ノートブックを実行して、すばやいデータ分析のためにインラインのプロットを描く人もいます。PyQtやPyGObjectなどのグラフィカルユーザーインターフェイスにMatplotlibを埋め込んで、高機能なアプリケーションを作る人もいます。バッチスクリプトでMatplotlibを使って数値シミュレーションからPostScript画像を生成する人や、ウェブアプリケーションサーバーを動かしてグラフを動的に配信する人もいます。

こうした用途のすべてに対応するため、Matplotlibはさまざまな出力を対象にできます。この機能の1つ1つをバックエンドと呼びます。「フロントエンド」は、利用者が触れるコード、つまり描画のコードです。それに対して「バックエンド」は、図を作るための大変な仕事をすべて裏側で行います。バックエンドには2つの種類があります。ユーザーインターフェイスのバックエンド（PyQt/PySide、PyGObject、Tkinter、wxPython、macOS/Cocoaで使うもの。「対話的なバックエンド」とも呼びます）と、画像ファイル（PNG、SVG、PDF、PS）を作るハードコピーのバックエンド（「非対話的なバックエンド」とも呼びます）です。

## バックエンドの選択 {#selecting-a-backend}

バックエンドを設定する方法は3つあります。

- `matplotlibrc`ファイルの[[rc:backend]]パラメータ
- 環境変数[MPLBACKEND](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-MPLBACKEND)
- [[matplotlib.use]]関数

それぞれの詳しい説明は下にあります。

複数の設定がある場合は、上の一覧で最後にあるものが優先されます。たとえば、[[matplotlib.use()]]を呼び出すと、`matplotlibrc`の設定を上書きします。

バックエンドが明示的に設定されていない場合、Matplotlibは、システムで使えるものと、GUIのイベントループがすでに動いているかどうかに基づいて、使えるバックエンドを自動的に検出します。MacOSX、QtAgg、GTK4Agg、Gtk3Agg、TkAgg、WxAgg、Aggの順で、最初に使えるものが選ばれます。最後のAggは非対話的なバックエンドで、ファイルへの書き出ししかできません。Linuxで、XディスプレイにもWaylandディスプレイにも接続できない場合に使われます。

それぞれの設定方法を詳しく説明します。

1. `matplotlibrc`ファイルで[[rc:backend]]を設定する。

   @@1@@

   [スタイルシートとrcParamsによるMatplotlibのカスタマイズ](ref:customizing)も参照してください。

2. 環境変数[MPLBACKEND](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-MPLBACKEND)を設定する。

   環境変数は、現在のシェルに対しても、1つのスクリプトに対しても設定できます。

   Unixでは次のようにします。

   @@2@@

   Windowsでは、前者だけが可能です。

   @@3@@

   この環境変数を設定すると、現在の作業ディレクトリに`matplotlibrc`がある場合でも、*どの*`matplotlibrc`の`backend`パラメータも上書きします。そのため、`.bashrc`や`.profile`などで`MPLBACKEND`をグローバルに設定することは、直感に反する動作につながるおそれがあり、おすすめしません。

3. スクリプトが特定のバックエンドに依存している場合は、[[matplotlib.use]]関数を使えます。

   @@4@@

   これは、図を作る前に行ってください。そうしないと、Matplotlibがバックエンドの切り替えに失敗し、ImportErrorを送出することがあります。

   [[~matplotlib.use]]を使うと、利用者が別のバックエンドを使いたいときに、コードの変更が必要になります。そのため、どうしても必要な場合を除いて、[[~matplotlib.use]]を明示的に呼び出すことは避けてください。

## 組み込みのバックエンド {#the-builtin-backends}

デフォルトでは、Matplotlibが、対話的な作業もスクリプトからの描画もでき、画面とファイルのどちらにも出力できるデフォルトのバックエンドを自動的に選ぶはずです。そのため、少なくとも最初のうちは、バックエンドを気にする必要はありません。最もよくある例外は、Pythonのディストリビューションに[tkinter](https://docs.python.org/ja/3/library/tkinter.html)が含まれておらず、ほかのGUIツールキットもインストールされていない場合です。これは一部のLinuxディストリビューションで起こります。その場合は、`python-tk`（または似た名前）のLinuxパッケージをインストールする必要があります。

しかし、グラフィカルユーザーインターフェイスやウェブアプリケーションサーバー（[ウェブアプリケーションサーバーへの埋め込み（Flask）](doc:gallery/user_interfaces/web_application_server_sgskip.html)）を書きたい場合や、何が起きているかをもっとよく理解したい場合は、続きを読んでください。グラフィカルユーザーインターフェイスで簡単にカスタマイズできるように、Matplotlibは、レンダラー（実際に描画するもの）の概念を、キャンバス（描画する場所）から分けています。ユーザーインターフェイス用の標準的なレンダラーは`Agg`です。[Anti-Grain Geometry](http://agg.sourceforge.net/antigrain.com/)というC++ライブラリを使って、図のラスター（ピクセル）画像を作ります。`Agg`は、`QtAgg`、`GTK4Agg`、`GTK3Agg`、`wxAgg`、`TkAgg`、`macosx`のバックエンドで使われています。もう1つのレンダラーはCairoライブラリに基づくもので、`QtCairo`などで使われています。

描画エンジンは、[ベクター](https://en.wikipedia.org/wiki/Vector_graphics)レンダラーと[ラスター](https://en.wikipedia.org/wiki/Raster_graphics)レンダラーに分けることもできます。ベクターグラフィックスの言語は、「この点からこの点まで線を引く」のような描画コマンドを発行するので、スケールに依存しません。ラスターのバックエンドは、線をピクセルで表現したものを生成し、その正確さはDPIの設定によって変わります。

### 静的なバックエンド {#static-backends}

Matplotlibのレンダラーの一覧を次に示します（それぞれに同じ名前のバックエンドがあります。これらは*非対話的なバックエンド*で、ファイルに書き出せます）。

| レンダラー | ファイル形式 | 説明 |
| --- | --- | --- |
| AGG | png | [ラスター](https://en.wikipedia.org/wiki/Raster_graphics)グラフィックス。[Anti-Grain Geometry](http://agg.sourceforge.net/antigrain.com/)エンジンを使った高品質な画像。 |
| PDF | pdf | [ベクター](https://en.wikipedia.org/wiki/Vector_graphics)グラフィックス。[PDF（Portable Document Format）](https://en.wikipedia.org/wiki/Portable_Document_Format)の出力。 |
| PS | ps, eps | [ベクター](https://en.wikipedia.org/wiki/Vector_graphics)グラフィックス。[PostScript](https://en.wikipedia.org/wiki/PostScript)の出力。 |
| SVG | svg | [ベクター](https://en.wikipedia.org/wiki/Vector_graphics)グラフィックス。[SVG（Scalable Vector Graphics）](https://en.wikipedia.org/wiki/Scalable_Vector_Graphics)の出力。 |
| PGF | pgf, pdf | [ベクター](https://en.wikipedia.org/wiki/Vector_graphics)グラフィックス。[pgf](https://ctan.org/pkg/pgf)パッケージを使用。 |
| Cairo | png, ps, pdf, svg | [ラスター](https://en.wikipedia.org/wiki/Raster_graphics)または[ベクター](https://en.wikipedia.org/wiki/Vector_graphics)グラフィックス。[Cairo](https://www.cairographics.org)ライブラリを使用（[pycairo](https://www.cairographics.org/pycairo/)または[cairocffi](https://doc.courtbouillon.org/cairocffi/stable/)が必要）。 |

非対話的なバックエンドを使ってプロットを保存するには、`matplotlib.pyplot.savefig('filename')`メソッドを使います。

### 対話的なバックエンド {#interactive-backends}

サポートされているユーザーインターフェイスとレンダラーの組み合わせは次のとおりです。これらは*対話的なバックエンド*で、画面に表示でき、上の表にある適切なレンダラーを使ってファイルに書き出すこともできます。

| バックエンド | 説明 |
| --- | --- |
| QtAgg | [Qt](https://qt.io/)のキャンバスへのAggによる描画（[PyQt](https://riverbankcomputing.com/software/pyqt/intro)または[Qt for Python](https://doc.qt.io/qtforpython/)、別名PySideが必要）。IPythonでは`%matplotlib qt`で有効にできます。Qtバインディングは環境変数[QT_API](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-QT_API)で選べます。詳しくは[Qtのバインディング](ref:QT_bindings)を参照してください。 |
| ipympl | Jupyterウィジェットに埋め込んだAggによる描画（[ipympl](https://www.matplotlib.org/ipympl)が必要）。Jupyter Notebookでは`%matplotlib ipympl`または`%matplotlib widget`で有効にできます。Jupyterの`lab`と`notebook>=7`で動作します。 |
| GTK3Agg | [GTK](https://www.gtk.org/) 3.xのキャンバスへのAggによる描画（[PyGObject](https://pygobject.gnome.org/)と[pycairo](https://www.cairographics.org/pycairo/)が必要）。IPythonでは`%matplotlib gtk3`で有効にできます。 |
| GTK4Agg | [GTK](https://www.gtk.org/) 4.xのキャンバスへのAggによる描画（[PyGObject](https://pygobject.gnome.org/)と[pycairo](https://www.cairographics.org/pycairo/)が必要）。IPythonでは`%matplotlib gtk4`で有効にできます。 |
| macosx | macOSのCocoaキャンバスへのAggによる描画。IPythonでは`%matplotlib osx`で有効にできます。 |
| TkAgg | [Tk](https://www.tcl.tk/)のキャンバスへのAggによる描画（[TkInter](https://docs.python.org/ja/3/library/tk.html)が必要）。IPythonでは`%matplotlib tk`で有効にできます。 |
| nbAgg | 従来のJupyter Notebookに対話的な図を埋め込みます。Jupyter Notebookでは`%matplotlib notebook`または`%matplotlib nbagg`で有効にできます。Jupyterの`notebook<7`と`nbclassic`で動作します。 |
| WebAgg | `show()`を呼び出すと、対話的な図のあるtornadoサーバーを起動します。 |
| GTK3Cairo | [GTK](https://www.gtk.org/) 3.xのキャンバスへのCairoによる描画（[PyGObject](https://pygobject.gnome.org/)と[pycairo](https://www.cairographics.org/pycairo/)が必要）。 |
| GTK4Cairo | [GTK](https://www.gtk.org/) 4.xのキャンバスへのCairoによる描画（[PyGObject](https://pygobject.gnome.org/)と[pycairo](https://www.cairographics.org/pycairo/)が必要）。 |
| wxAgg | [wxWidgets](https://www.wxwidgets.org/)のキャンバスへのAggによる描画（[wxPython](https://www.wxpython.org/) 4が必要）。IPythonでは`%matplotlib wx`で有効にできます。 |

:::note

組み込みのバックエンドの名前では、大文字と小文字は区別されません。たとえば、「QtAgg」と「qtagg」は同じです。

:::

### ipympl {#ipympl}

ipymplバックエンドは別のパッケージになっているので、使いたい場合は明示的にインストールする必要があります。例：

@@5@@

または

@@6@@

詳しくは[ipymplのインストール](https://matplotlib.org/ipympl/installing.html)を参照してください。

## 組み込みでないバックエンドを使う {#using-non-builtin-backends}

より一般的には、上のどの方法でも、インポートできる任意のバックエンドを選べます。`name.of.the.backend`がバックエンドを含むモジュールであれば、バックエンドの名前として`module://name.of.the.backend`を使います。たとえば、`matplotlib.use('module://name.of.the.backend')`とします。

バックエンドを実装する人のための情報は、[バックエンドの作成：pyplotインターフェイス](ref:writing_backend_interface)にあります。

## バックエンドAPIのバージョン {#backend-api-versions}

Matplotlibは、バックエンドの後方互換性を保つことを目指しています。それでも、新しい機能に対応するためにバックエンドAPIを発展させられるようにしたいと考えています。バックエンドAPIのバージョンを定めることは、MatplotlibのあるバージョンがどのAPIをサポートするかを伝えるのに役立ちます。

バックエンドAPIには、次のバージョンがあります。

| APIのバージョン | サポートの開始 | 説明 |
| --- | --- | --- |
| 1.0 | Matplotlib 3.10 | バックエンドのバージョンを体系的に定める出発点。APIのほとんどはかなり古いバージョンでも動作しますが、過去の変更をさかのぼって明らかにすることに利点はありません。 |
| 1.1 | Matplotlib 3.11 | [[~backend_bases.RendererBase.draw_path_collection]]に、省略可能な新しいパラメータ*hatchcolor*が追加されました。このパラメータの有無はイントロスペクションで推定するので、Matplotlib 3.11以降は、APIバージョン1.0を実装したバックエンドでも引き続き動作します。 |

現在のところ、古いAPIバージョンのサポートを削除する予定はありません。

## 図のウィンドウが表示されないときのデバッグ {#debugging-the-figure-windows-not-showing}

ときには、期待どおりに動かないことがあります。たいていはインストールのときです。

ノートブックや統合開発環境を使っている場合（[ノートブックとIDE](ref:notebooks-and-ides)を参照）、その環境で図が表示されないときのデバッグについては、それぞれのドキュメントを参照してください。

Matplotlibのグラフィックスのバックエンドを使っている場合（[単独のスクリプトと対話的な使用](ref:standalone-scripts-and-interactive-use)を参照）は、どれが使われているかを必ず確かめてください。

@@7@@

単純なプロットを試して、GUIが開くかどうかを確かめます。

@@8@@

開かない場合は、インストールに問題があるのかもしれません。この時点では、Matplotlibをテストから外して、GUIツールキットが正しくインストールされていることを確かめるとよいでしょう。ほとんどすべてのGUIツールキットには、基本的な機能を試すための小さなテストプログラムがあります。このテストに失敗したら、再インストールを試してください。

### QtAgg、QtCairo、Qt5Agg、Qt5Cairo {#qtagg-qtcairo-qt5agg-and-qt5cairo}

`PyQt6`をテストします（`PyQt6`ではなく`PyQt5`、`PySide2`、`PySide6`のどれかをインストールしている場合は、インポートをそれに合わせて変えてください）。

@@9@@

### TkAggとTkCairo {#tkagg-and-tkcairo}

`tkinter`をテストします。

@@10@@

### GTK3Agg、GTK4Agg、GTK3Cairo、GTK4Cairo {#gtk3agg-gtk4agg-gtk3cairo-gtk4cairo}

`Gtk`をテストします。

@@11@@

### wxAggとwxCairo {#wxagg-and-wxcairo}

`wx`をテストします。

@@12@@

使いたいバックエンドのテストが成功しても、Matplotlibで図を表示できない場合は、私たちに連絡してください（[サポートを受ける](ref:get-help)を参照）。
