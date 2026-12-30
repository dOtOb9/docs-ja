# 対話的な図と非同期プログラミング

Matplotlibは、図をGUIのウィンドウに埋め込むことで、高機能な対話的な図をサポートしています。データを調べるためにAxesの中でパンやズームをする基本的な操作は、最初から使えます。これを支えているのは、マウスとキーボードのイベントを処理する完全なシステムで、これを使って高度な対話的グラフを作れます。

このガイドは、MatplotlibとGUIのイベントループの統合がどのように動作するかについて、低レベルの詳細を紹介するものです。MatplotlibのイベントAPIのより実践的な紹介については、[イベント処理システム](ref:event-handling)、[Interactive Tutorial](https://github.com/matplotlib/interactive_tutorial)、[Interactive Applications using Matplotlib](http://www.amazon.com/Interactive-Applications-using-Matplotlib-Benjamin/dp/1783988843)を参照してください。

## GUIイベント {#gui-events}

すべてのGUIフレームワーク（Qt、Wx、Gtk、Tk、macOS、ウェブ）には、利用者の操作を捉えてアプリケーションに渡す何らかの方法があります。ただし、具体的な詳細はツールキットによって異なります（たとえば、Tkではコールバック、Qtでは`Signal` / `Slot`のフレームワークです）。Matplotlibの[バックエンド](ref:what-is-a-backend)は、GUIフレームワークの詳細を隠蔽し、Matplotlibの[イベント処理システム](ref:event-handling)を通じて、フレームワークに依存しないGUIイベントのインターフェイスを提供します。イベント処理システムに関数を接続すると（[[~backend_bases.FigureCanvasBase.mpl_connect]]を参照）、GUIツールキットに依存しない方法で、利用者の操作に対話的に反応できます。

## イベントループ {#event-loops}

基本的に、利用者との対話（とネットワーク通信）はすべて、（OSを経由する）利用者からのイベントを待ち、それに対して何かをする無限ループとして実装されています。たとえば、最小限のREPL（Read Evaluate Print Loop）は次のようになります。

@@1@@

これには、あると便利な機能の多くが欠けています（たとえば、最初の例外で終了してしまいます！）。しかし、すべての端末、GUI、サーバーの土台にあるイベントループをよく表しています[^f1]。一般に、*Read*の段階は、利用者の入力であれネットワークであれ、何らかのI/Oを待っています。*Evaluate*と*Print*は、入力を解釈し、それに対して何かを**する**役割を担います。

実際には、I/Oループを直接実装するのではなく、特定のイベントに反応して実行するコールバックを登録する仕組みを備えたフレームワークを使います[^f2]。たとえば、「利用者がこのボタンをクリックしたら、この関数を実行してください」や「利用者が「z」キーを押したら、この別の関数を実行してください」のように登録します。これにより利用者は、I/Oの細かい詳細[^f3]に立ち入ることなく、反応的でイベント駆動のプログラムを書けます。中心となるイベントループは「メインループ」と呼ばれることもあり、通常は、ライブラリによって`exec`、`run`、`start`のような名前のメソッドで開始します。

## コマンドプロンプトとの統合 {#command-prompt-integration}

ここまでは順調です。コードを対話的にインタープリターへ送り、結果を受け取れるREPL（IPythonの端末など）があります。また、利用者の入力を待つイベントループを実行し、入力があったときに実行する関数を登録できるGUIツールキットもあります。しかし、両方を使いたい場合には問題があります。プロンプトもGUIのイベントループも無限ループなので、並列には実行できません。プロンプトとGUIのウィンドウの両方が反応するようにするには、2つのループが時間を分け合う方法が必要です。

1. **プロンプトのブロック**：対話的なウィンドウが必要なときに、GUIのメインループがPythonのプロセスをブロックするようにします
2. **入力フックの統合**：CLIのメインループがPythonのプロセスをブロックし、断続的にGUIのループを実行するようにします
3. **完全な埋め込み**：PythonをGUIに完全に埋め込みます（ただし、これは実質的に完全なアプリケーションを書くことです）

### プロンプトのブロック {#blocking-the-prompt}

| 関数 | 説明 |
| --- | --- |
| [[pyplot.show]] | 開いているすべての図を表示する |
| [[pyplot.pause]] | GUIのイベントループを*interval*秒間実行する |
| [[backend_bases.FigureCanvasBase.start_event_loop]] | ブロックするイベントループを開始する |
| [[backend_bases.FigureCanvasBase.stop_event_loop]] | ブロックしている現在のイベントループを停止する |

最も単純な解決策は、GUIのイベントループを開始し、それだけを実行させることです。その結果、図のウィンドウは操作に反応します。しかし、CLIのイベントループは実行されないので、新しいコマンドは入力できません。これを「ブロック」モードと呼びます。（入力した文字が端末に表示されることはありますが、PythonのインタープリターはGUIのイベントループの実行で手が離せないため、CLIのイベントループではまだ処理されません。）

GUIのイベントループを停止して、CLIのイベントループに制御を戻すこともできます。すると、プロンプトをまた使えるようになりますが、まだ開いている図のウィンドウは反応しません。GUIのイベントループをもう一度開始すると、これらの図はまた反応するようになります（溜まっていた利用者の操作も処理されます）。

すべての図を表示し、すべての図が閉じられるまでGUIのイベントループだけを実行する代表的なコマンドは、次のとおりです。

@@2@@

[[pyplot.pause]]を使って、GUIのイベントループを決まった時間だけ実行することもできます。

[[pyplot]]を使っていない場合は、[[backend_bases.FigureCanvasBase.start_event_loop|FigureCanvasBase.start_event_loop]]と[[backend_bases.FigureCanvasBase.stop_event_loop|FigureCanvasBase.stop_event_loop]]でイベントループの開始と停止ができます。ただし、[[pyplot]]を使わない状況のほとんどは、大きなGUIアプリケーションにMatplotlibを埋め込んでいる場合で、アプリケーションのためのGUIのイベントループがすでに実行されているはずです。

プロンプト以外では、この手法は、利用者の操作を待って一時停止するスクリプトや、追加のデータをポーリングする合間に図を表示するスクリプトを書きたいときにとても便利です。詳しくは[スクリプトと関数](#scripts-and-functions)を参照してください。

### 入力フックの統合 {#input-hook-integration}

GUIのイベントループをブロックモードで実行したり、UIイベントを明示的に処理したりする方法は便利ですが、もっと良い方法があります！　本当に欲しいのは、使えるプロンプト**と**対話的な図のウィンドウの両方です。

これは、対話的なプロンプトの「入力フック」機能を使って実現できます。このフックは、プロンプトが利用者の入力を待っているあいだに、プロンプトから呼び出されます（入力の速い人でも、プロンプトは、人が考えて指を動かすのをほとんどの時間待っています）。詳細はプロンプトによって異なりますが、おおよその手順は次のとおりです。

1. キーボードの入力を待ち始める
2. GUIのイベントループを開始する
3. 利用者がキーを押したらすぐに、GUIのイベントループを抜けてキーを処理する
4. 繰り返す

これにより、対話的なGUIのウィンドウと対話的なプロンプトを同時に使っているように見えます。ほとんどの時間はGUIのイベントループが実行されていますが、利用者が入力を始めると、すぐにプロンプトが制御を取り戻します。

この時間を分け合う手法でイベントループを実行できるのは、Pythonがほかに何もせず、利用者の入力を待っているあいだだけです。長時間実行されるコードのあいだもGUIを反応させたい場合は、[イベントループを明示的に回す](#explicitly-spinning-the-event-loop)で説明するように、GUIのイベントキューを定期的に処理する必要があります。この場合、プロセスをブロックしているのはREPLではなく自分のコードなので、時間の分け合いは自分で扱わなければなりません。逆に、図の描画がとても遅いと、描画が終わるまでプロンプトがブロックされます。

## 完全な埋め込み {#full-embedding}

反対の方向に進んで、図（と[Pythonのインタープリター](https://docs.python.org/ja/3/extending/embedding.html)）を高機能なネイティブアプリケーションに完全に埋め込むこともできます。Matplotlibは、GUIアプリケーションに直接埋め込めるクラスをツールキットごとに提供しています（組み込みのウィンドウもこの方法で実装されています！）。詳しくは[グラフィカルユーザーインターフェイスへのMatplotlibの埋め込み](ref:user_interfaces)を参照してください。

## スクリプトと関数 {#scripts-and-functions}

| 関数 | 説明 |
| --- | --- |
| [[backend_bases.FigureCanvasBase.flush_events]] | 図のGUIイベントを処理する |
| [[backend_bases.FigureCanvasBase.draw_idle]] | 制御がGUIのイベントループに戻ったときに、ウィジェットを再描画するよう要求する |
| [[figure.Figure.ginput]] | 図と対話するための、ブロックする呼び出し |
| [[pyplot.ginput]] | 図と対話するための、ブロックする呼び出し |
| [[pyplot.show]] | 開いているすべての図を表示する |
| [[pyplot.pause]] | GUIのイベントループを*interval*秒間実行する |

スクリプトで対話的な図を使う用途はいくつかあります。

- 利用者の入力を捉えて、スクリプトの動作を決める
- 長時間実行されるスクリプトの進行に合わせて、進捗を更新する
- データの供給元からの更新を連続して反映する

### ブロックする関数 {#blocking-functions}

Axesの中の点を集めるだけでよければ、[[Figure.ginput]]を使えます。しかし、独自のイベント処理を書いた場合や、[[widgets]]を使っている場合は、[上](#blocking-the-prompt)で説明したメソッドを使って、GUIのイベントループを自分で実行する必要があります。

[プロンプトのブロック](#blocking-the-prompt)で説明した方法を使って、処理を中断し、GUIのイベントループを実行することもできます。ループが終わると、コードが再開します。一般に、`time.sleep`を使うところではどこでも、代わりに[[pyplot.pause]]を使え、図が対話的になるという利点も得られます。

たとえば、データをポーリングしたい場合は、次のようなコードを使えます。

@@3@@

これは、新しいデータをポーリングし、図を1Hzで更新します。

### イベントループを明示的に回す {#explicitly-spinning-the-event-loop}

| 関数 | 説明 |
| --- | --- |
| [[backend_bases.FigureCanvasBase.flush_events]] | 図のGUIイベントを処理する |
| [[backend_bases.FigureCanvasBase.draw_idle]] | 制御がGUIのイベントループに戻ったときに、ウィジェットを再描画するよう要求する |

開いているウィンドウに未処理のUIイベント（マウスのクリック、ボタンの押下、描画）がある場合は、[[backend_bases.FigureCanvasBase.flush_events|FigureCanvasBase.flush_events]]を呼び出して、それらのイベントを明示的に処理できます。これは、現在待っているUIイベントがすべて処理されるまで、GUIのイベントループを実行します。正確な動作はバックエンドによって異なりますが、通常は、すべての図のイベントが処理されます。また、処理されるのは処理を待っていたイベントだけで、処理中に追加されたイベントは含まれません。

例：

@@4@@

これは少し遅く感じられますが（「反応が良い」と感じられるのは20〜30msごとの処理なのに対し、利用者の入力を100msごとにしか処理しないため）、反応はします。

プロットに変更を加えて描画し直したい場合は、[[~backend_bases.FigureCanvasBase.draw_idle]]を呼び出して、キャンバスの再描画を要求する必要があります。このメソッドは、[asyncio.loop.call_soon](https://docs.python.org/ja/3/library/asyncio-eventloop.html#asyncio.loop.call_soon)にならって、*draw_soon*（もうすぐ描画する）と考えられます。

上の例にこれを追加すると、次のようになります。

@@5@@

[[backend_bases.FigureCanvasBase.flush_events|FigureCanvasBase.flush_events]]を頻繁に呼び出すほど、図の反応は良く感じられますが、その代わり、可視化に使う資源が増え、計算に使う資源が減ります。

## 古くなったArtist {#stale-artists}

（Matplotlib 1.5以降の）Artistには**stale**属性があり、最後に描画されたときからArtistの内部状態が変わっていると`True`になります。デフォルトでは、古くなった状態は描画ツリーのArtistの親に伝わります。たとえば、[[~lines.Line2D]]インスタンスの色が変わると、それを含む[[~axes.Axes]]と[[~figure.Figure]]にも「stale」の印が付きます。したがって、`fig.stale`を見れば、図の中のどれかのArtistが変更され、画面に表示されているものと合わなくなっているかどうかが分かります。これは、`draw_idle`を呼び出して図の再描画を予約すべきかどうかを判断するために使うことを意図しています。

それぞれのArtistには`Artist.stale_callback`属性があり、次のシグネチャを持つコールバックを保持しています。

@@6@@

デフォルトでは、古くなった状態をArtistの親に伝える関数が設定されています。あるArtistが状態を伝えないようにしたい場合は、この属性をNoneに設定します。

[[~figure.Figure]]インスタンスには、それを含むArtistがなく、デフォルトのコールバックは`None`です。[[pyplot.ion]]を呼び出していて、`IPython`の中でない場合は、[[~figure.Figure]]が古くなるたびに[[~backend_bases.FigureCanvasBase.draw_idle]]を呼び出すコールバックを導入します。`IPython`では、`'post_execute'`フックを使い、利用者の入力を実行したあと、プロンプトを利用者に返す前に、古くなった図に対して[[~backend_bases.FigureCanvasBase.draw_idle]]を呼び出します。[[pyplot]]を使っていない場合は、コールバックの属性`Figure.stale_callback`を使って、図が古くなったときに通知を受け取れます。

## アイドル時の描画 {#idle-draw}

| 関数 | 説明 |
| --- | --- |
| [[backend_bases.FigureCanvasBase.draw]] | 図を描画する |
| [[backend_bases.FigureCanvasBase.draw_idle]] | 制御がGUIのイベントループに戻ったときに、ウィジェットを再描画するよう要求する |
| [[backend_bases.FigureCanvasBase.flush_events]] | 図のGUIイベントを処理する |

ほとんどすべての場合、[[backend_bases.FigureCanvasBase.draw]]よりも[[backend_bases.FigureCanvasBase.draw_idle]]を使うことをおすすめします。`draw`は図の描画を強制しますが、`draw_idle`は、GUIのウィンドウが次に画面を描き直すときの描画を予約します。これにより、画面に表示されるピクセルだけを描画するので、性能が向上します。画面ができるだけ早く更新されるようにしたい場合は、次のようにします。

@@7@@

## スレッド {#threading}

ほとんどのGUIフレームワークでは、画面の更新はすべてメインスレッドで実行しなければならず、したがってメインのイベントループもメインスレッドで実行する必要があります。そのため、プロットの定期的な更新をバックグラウンドのスレッドに任せることはできません。逆のように思えますが、通常は、計算をバックグラウンドのスレッドに任せ、メインスレッドで図を定期的に更新するほうが簡単です。

一般に、Matplotlibはスレッドセーフではありません。あるスレッドで[[~artist.Artist]]オブジェクトを更新し、別のスレッドで描画する場合は、クリティカルセクションで必ずロックをかけてください。

## イベントループの統合の仕組み {#event-loop-integration-mechanism}

### CPythonとreadline {#cpython-readline}

PythonのC APIには、実行する関数を登録するための[PyOS_InputHook](https://docs.python.org/ja/3/c-api/veryhigh.html#c.PyOS_InputHook)というフックがあります（「この関数は、Pythonのインタープリターのプロンプトがアイドル状態になり、端末からの利用者の入力を待とうとするときに呼び出されます」）。このフックを使うと、2つ目のイベントループ（GUIのイベントループ）を、Pythonの入力プロンプトのループに統合できます。フックの関数は通常、GUIのイベントキューにある未処理のイベントをすべて処理するか、メインループを短い決まった時間だけ実行するか、標準入力でキーが押されるまでイベントループを実行します。

適切な[PyOS_InputHook](https://docs.python.org/ja/3/c-api/veryhigh.html#c.PyOS_InputHook)が登録されていないと、Matplotlibが「対話モード」であっても、対話的な図がREPLで動作しないことがあります。この管理は、ネイティブのmacOS以外のすべてのツールキットで、上流のライブラリか、下流のコード（利用者の明示的なコードかシェルの初期化）に任されています。入力フックと、それを導入するための補助関数は、通常、GUIツールキットのPythonバインディングに含まれており、インポート時に登録されることもあります。macOSのネイティブのツールキットについては、ツールキットをPythonに公開するコードをMatplotlibが持っているため、GUIアプリケーションの初期化時に[PyOS_InputHook](https://docs.python.org/ja/3/c-api/veryhigh.html#c.PyOS_InputHook)を登録します。

IPythonにも、MatplotlibがサポートするすべてのGUIフレームワーク用の入力フック関数が付属しており、`%matplotlib`で導入できます。Matplotlibとプロンプトを統合する方法としては、これをおすすめします。

### IPythonとprompt_toolkit {#ipython-prompt-toolkit}

IPython 5.0以降では、CPythonのreadlineベースのプロンプトから、`prompt_toolkit`ベースのプロンプトに変わりました。`prompt_toolkit`にも考え方の同じ入力フックがあり、`IPython.terminal.interactiveshell.TerminalInteractiveShell.inputhook`メソッドを通じて`prompt_toolkit`に渡されます。`prompt_toolkit`の入力フックのソースは、`IPython.terminal.pt_inputhooks`にあります。

[^f1]: この設計の制約は、1つの入力しか待てないことです。複数の入力元を同時に扱う必要がある場合、ループは次のようになります。

    @@8@@

[^f2]: どうしても必要なら、[自分で書く](https://www.youtube.com/watch?v=ZzfHjytDceU)こともできます。

[^f3]: これらの例では、キーボード割り込み、タイムアウト、不正な入力、資源の割り当てと後始末など、現実の世界で扱わなければならない複雑さの多くを思い切って省いています。
