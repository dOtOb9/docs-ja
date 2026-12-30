# バックエンドの作成：pyplotインターフェイス

このページは、[バックエンド](ref:backends)のページの内容をおおむね理解していることを前提とし、サードパーティーのバックエンドを実装する人のためのリファレンスとして書かれています。扱うのはバックエンドと[[pyplot]]のやり取りだけで、描画の側は扱いません。描画の側については[[backends.backend_template|backend_template]]で説明しています。

バックエンドを定義するAPIは2つあります。新しい、キャンバスベースのAPI（Matplotlib 3.6で導入）と、古い、関数ベースのAPIです。新しいAPIは、多くのメソッドを「親のバックエンド」から継承できるので、より簡単に実装できます。Matplotlib 3.6より前のバージョンとの互換性を気にする必要がなければ、こちらをおすすめします。ただし、古いAPIも引き続きサポートされています。

基本的に、バックエンドのモジュールは、次のことができるように[[pyplot]]に情報を提供する必要があります。

1. [[pyplot.figure()]]が新しい[[~figure.Figure]]インスタンスを作り、バックエンドが提供するキャンバスクラスのインスタンスと関連付けられること。このキャンバスは、バックエンドが提供するマネージャークラスのインスタンスの中に置かれます。
2. [[pyplot.show()]]がすべての図を表示し、GUIのイベントループを（あれば）開始できること。

そのために、バックエンドのモジュールは、[[~backend_bases.FigureCanvasBase]]のサブクラス`backend_module.FigureCanvas`を定義しなければなりません。キャンバスベースのAPIでは、これがバックエンドのモジュールに対する唯一の厳密な要件です。関数ベースのAPIでは、さらにモジュールレベルの関数をいくつも定義する必要があります。

## キャンバスベースのAPI（Matplotlib 3.6以降） {#canvas-based-api-matplotlib-3-6}

1. 図の作成：[[pyplot.figure()]]は`figure = Figure(); FigureCanvas.new_manager(figure, num)`（`new_manager`はクラスメソッド）を呼び出して、キャンバスとマネージャーをインスタンス化し、`figure.canvas`属性と`figure.canvas.manager`属性を設定します。図のunpickleも同じ方法を使いますが、新しくインスタンス化した`Figure()`の代わりに、unpickleした図を使います。

   対話的なバックエンドは、`FigureCanvas.manager_class`属性に目的のマネージャークラスを設定し、さらに（wxバックエンドのように、マネージャーより前にキャンバスを作れない場合は）クラスメソッド`FigureManager.create_with_canvas`をオーバーライドして、`new_manager`の動作をカスタマイズしてください。（非対話的なバックエンドは、通常は単純な`FigureManagerBase`を使えるので、この手順を省けます。）

   新しい図が[[pyplot]]に登録されると（[[pyplot.figure()]]による場合も、unpickleによる場合も）、対話モードであれば、[[pyplot]]はそのキャンバスの`draw_idle()`メソッドを呼び出します。このメソッドは、必要に応じてオーバーライドできます。

2. 図の表示：[[pyplot.show()]]は、引数をすべて渡して`FigureCanvas.manager_class.pyplot_show()`（クラスメソッド）を呼び出し、メインのイベントループを開始します。

   デフォルトでは、`pyplot_show()`は[[pyplot]]に登録された`managers`があるかどうかを調べ（なければすぐに終了し）、それらのマネージャーすべてについて`manager.show()`を呼び出します。そのあと、`block=True`で呼び出された場合（または、デフォルトの`block=None`で、IPythonのpylabモードでも対話モードでもない場合）は、`FigureCanvas.manager_class.start_main_loop()`（クラスメソッド）を呼び出してメインのイベントループを開始します。そのため、対話的なバックエンドは、クラスメソッド`FigureCanvas.manager_class.start_main_loop`を適切にオーバーライドしてください（または、`FigureCanvas.manager_class.pyplot_show`を直接オーバーライドしてもかまいません）。

## 関数ベースのAPI {#function-based-api}

1. 図の作成：[[pyplot.figure()]]は`new_figure_manager(num, *args, **kwargs)`を呼び出します（これは、`Figure(*args, **kwargs)`として新しい図を作る処理も受け持ちます）。unpickleのときは`new_figure_manager_given_figure(num, figure)`を呼び出します。

   さらに、対話モードでは、モジュールレベルの`draw_if_interactive()`関数を用意すると、新しく登録した図の最初の描画をカスタマイズできます。（新しいキャンバスベースのAPIでは、この関数はもう考慮されません。）

2. 図の表示：[[pyplot.show()]]はモジュールレベルの`show()`関数を呼び出します。この関数は通常、`ShowBase`クラスとその`mainloop`メソッドを使って生成します。

## バックエンドの登録 {#registering-a-backend}

新しいバックエンドを`matplotlib.use()`やIPythonの`%matplotlib`マジックコマンドで使えるようにするには、[[~backends.registry.BackendRegistry]]がサポートする3つの方法のどれかに対応している必要があります。

### 組み込み {#built-in}

Matplotlibに組み込まれたバックエンドは、その名前と`FigureCanvas.required_interactive_framework`を、[[~backends.registry.BackendRegistry]]に直接書き込んでおかなければなりません。バックエンドのモジュールが`f"matplotlib.backends.backend_{backend_name.lower()}"`でない場合は、`BackendRegistry._name_to_module`にも項目が必要です。

### module://構文 {#module-syntax}

別のモジュールにある（Matplotlibに組み込まれていない）バックエンドは、`module://some.backend.module`の形でモジュールのパスを指定すれば使えます。たとえば、[mplcairo](https://github.com/matplotlib/mplcairo)では`module://mplcairo.qt`です。バックエンドの対話用フレームワークは、その`FigureCanvas.required_interactive_framework`から決まります。

### エントリーポイント {#entry-point}

外部のバックエンドのモジュールは、`pyproject.toml`の`entry point`を使って、自分自身をバックエンドとして登録できます。`matplotlib-inline`で使われているものは次のとおりです。

@@1@@

バックエンドの対話用フレームワークは、その`FigureCanvas.required_interactive_framework`から決まります。エントリーポイントはすべてまとめて読み込まれますが、それは最初に必要になったときだけです。たとえば、バックエンドの名前が組み込みのバックエンドとして認識されなかったときや、[[~backends.registry.BackendRegistry.list_all]]が最初に呼び出されたときです。
