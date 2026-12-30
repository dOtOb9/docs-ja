# イベント処理とピッキング

Matplotlibは、いくつものユーザーインターフェイスツールキット（wxpython、tkinter、qt、gtk、macOS）で動作します。図の対話的なパンやズームのような機能をサポートするには、キーの押下やマウスの動きで図と対話するための「GUIに中立な」APIがあると、開発者にとって便利です。異なるユーザーインターフェイスのあいだで、多くのコードを繰り返さずに済むからです。イベント処理のAPIはGUIに中立ですが、Matplotlibが最初にサポートしたユーザーインターフェイスであるGTKのモデルに基づいています。発生するイベントは、どの[[~axes.Axes]]で起きたかなどの情報を含んでおり、Matplotlibに関しては標準的なGUIのイベントよりも少し豊富です。また、イベントはMatplotlibの座標系を理解しており、イベントの位置をピクセル座標とデータ座標の両方で報告します。

## イベントの接続 {#event-connections}

イベントを受け取るには、コールバック関数を書き、その関数をイベントマネージャーに接続する必要があります。イベントマネージャーは[[~backend_bases.FigureCanvasBase]]の一部です。次は、マウスのクリックの位置と、どのボタンが押されたかを表示する簡単な例です。

@@1@@

[[backend_bases.FigureCanvasBase.mpl_connect|FigureCanvasBase.mpl_connect]]メソッドは接続ID（整数）を返します。これを使うと、次のようにコールバックの接続を解除できます。

@@2@@

:::note

キャンバスは、コールバックとして使われるインスタンスメソッドへの弱い参照だけを保持します。そのため、そのようなメソッドを持つインスタンスへの参照を、自分で保持しておく必要があります。そうしないと、インスタンスがガベージコレクションされ、コールバックが消えてしまいます。

コールバックとして使う通常の関数には、この影響はありません。

:::

接続できるイベント、イベントが起きたときに渡されるクラスのインスタンス、イベントの説明は次のとおりです。

| イベント名 | クラス | 説明 |
| --- | --- | --- |
| 'button_press_event' | [[~backend_bases.MouseEvent]] | マウスのボタンが押された |
| 'button_release_event' | [[~backend_bases.MouseEvent]] | マウスのボタンが離された |
| 'close_event' | [[~backend_bases.CloseEvent]] | 図が閉じられた |
| 'draw_event' | [[~backend_bases.DrawEvent]] | キャンバスが描画された（ただし、画面のウィジェットはまだ更新されていない） |
| 'key_press_event' | [[~backend_bases.KeyEvent]] | キーが押された |
| 'key_release_event' | [[~backend_bases.KeyEvent]] | キーが離された |
| 'motion_notify_event' | [[~backend_bases.MouseEvent]] | マウスが動いた |
| 'pick_event' | [[~backend_bases.PickEvent]] | キャンバスのArtistが選択された |
| 'resize_event' | [[~backend_bases.ResizeEvent]] | 図のキャンバスの大きさが変わった |
| 'scroll_event' | [[~backend_bases.MouseEvent]] | マウスのスクロールホイールが回された |
| 'figure_enter_event' | [[~backend_bases.LocationEvent]] | マウスが新しい図に入った |
| 'figure_leave_event' | [[~backend_bases.LocationEvent]] | マウスが図から出た |
| 'axes_enter_event' | [[~backend_bases.LocationEvent]] | マウスが新しいAxesに入った |
| 'axes_leave_event' | [[~backend_bases.LocationEvent]] | マウスがAxesから出た |

:::note

'key_press_event'と'key_release_event'に接続すると、Matplotlibが動作するユーザーインターフェイスツールキットのあいだで、動作が一致しないことがあります。これは、ユーザーインターフェイスツールキットの不一致や制約によるものです。次の表は、それぞれのユーザーインターフェイスツールキットからどのようなキーを受け取ることになるか、基本的な例をいくつか示しています（QWERTY配列のキーボードを使った場合。コンマは異なるキーの区切りです）。

| 押したキー | Tkinter | Qt | macosx | WebAgg | GTK | WxPython |
| --- | --- | --- | --- | --- | --- | --- |
| Shift+2 | shift, @ | shift, @ | shift, @ | shift, @ | shift, @ | shift, shift+2 |
| Shift+F1 | shift, shift+f1 | shift, shift+f1 | shift, shift+f1 | shift, shift+f1 | shift, shift+f1 | shift, shift+f1 |
| Shift | shift | shift | shift | shift | shift | shift |
| Control | control | control | control | control | control | control |
| Alt | alt | alt | alt | alt | alt | alt |
| AltGr | iso_level3_shift | *なし* | | alt | iso_level3_shift | *なし* |
| CapsLock | caps_lock | caps_lock | caps_lock | caps_lock | caps_lock | caps_lock |
| CapsLock+a | caps_lock, A | caps_lock, a | caps_lock, a | caps_lock, A | caps_lock, A | caps_lock, a |
| a | a | a | a | a | a | a |
| Shift+a | shift, A | shift, A | shift, A | shift, A | shift, A | shift, A |
| CapsLock+Shift+a | caps_lock, shift, a | caps_lock, shift, A | caps_lock, shift, A | caps_lock, shift, a | caps_lock, shift, a | caps_lock, shift, A |
| Ctrl+Shift+Alt | control, ctrl+shift, ctrl+meta | control, ctrl+shift, ctrl+meta | control, ctrl+shift, ctrl+alt+shift | control, ctrl+shift, ctrl+meta | control, ctrl+shift, ctrl+meta | control, ctrl+shift, ctrl+alt |
| Ctrl+Shift+a | control, ctrl+shift, ctrl+a | control, ctrl+shift, ctrl+A | control, ctrl+shift, ctrl+A | control, ctrl+shift, ctrl+A | control, ctrl+shift, ctrl+A | control, ctrl+shift, ctrl+A |
| F1 | f1 | f1 | f1 | f1 | f1 | f1 |
| Ctrl+F1 | control, ctrl+f1 | control, ctrl+f1 | control, *なし* | control, ctrl+f1 | control, ctrl+f1 | control, ctrl+f1 |

:::

Matplotlibは、対話的に操作できるように、デフォルトでキー押下のコールバックをいくつか接続しています。これらは[ナビゲーションのキーボードショートカット](ref:key-event-handling)の節で説明しています。

## イベントの属性 {#event-attributes}

Matplotlibのすべてのイベントは、基底クラス[[matplotlib.backend_bases.Event]]を継承しており、次の属性を持ちます。

- `name`：イベントの名前
- `canvas`：イベントを生成したFigureCanvasインスタンス
- `guiEvent`：Matplotlibのイベントを発生させたGUIイベント

イベント処理の基本となる最もよく使うイベントは、キーを押したり離したりするイベントと、マウスのボタンの押下、解放、移動のイベントです。これらのイベントを扱う[[~backend_bases.KeyEvent]]クラスと[[~backend_bases.MouseEvent]]クラスは、どちらもLocationEventから派生しており、次の属性を持ちます。

- `x`、`y`：キャンバスの左端と下端からの、マウスのxとyの位置（ピクセル単位）
- `inaxes`：マウスが上にある[[~axes.Axes]]インスタンス。なければNone
- `xdata`、`ydata`：マウスがAxesの上にある場合は、データ座標でのマウスのxとyの位置

マウスが押されるたびに単純な線分が作られるキャンバスの、簡単な例を見てみましょう。

@@3@@

いま使った[[~backend_bases.MouseEvent]]は[[~backend_bases.LocationEvent]]なので、`(event.x, event.y)`と`(event.xdata, event.ydata)`でピクセル座標とデータ座標にアクセスできます。`LocationEvent`の属性に加えて、次の属性もあります。

- `button`：押されたボタン。None、[[~backend_bases.MouseButton]]、'up'、'down'のどれか（upとdownはスクロールのイベントに使われます）
- `key`：押されたキー。None、任意の文字、'shift'、'win'、'control'のどれか

### 練習問題：ドラッグできる長方形 {#draggable-rectangle-exercise}

[[~patches.Rectangle]]インスタンスで初期化し、ドラッグすると`xy`の位置が動く、ドラッグ可能な長方形のクラスを書いてください。

ヒント：`rect.xy`に保存されている長方形の元の`xy`の位置を保存し、マウスの押下、移動、解放のイベントに接続する必要があります。マウスが押されたら、クリックが長方形の上で起きたかどうかを調べ（`Rectangle.contains`を参照）、そうであれば、長方形のxyとマウスをクリックした位置をデータ座標で保存します。移動のイベントのコールバックでは、マウスの移動量deltaxとdeltayを計算し、それを保存しておいた長方形の原点に加えてから、図を描き直します。ボタンの解放のイベントでは、保存しておいたボタン押下のデータをすべてNoneに戻すだけです。

解答は次のとおりです。

@@4@@

**追加問題**：ブリッティングを使って、アニメーションの描画をより速く滑らかにしてください。

追加問題の解答：

@@5@@

## マウスの出入り {#mouse-enter-and-leave}

マウスが図やAxesに入ったときや出たときに通知を受けたい場合は、図やAxesの出入りのイベントに接続できます。次は、マウスが上にあるAxesと図の背景の色を変える簡単な例です。

@@6@@

## オブジェクトのピッキング {#object-picking}

[[~artist.Artist]]（[[~lines.Line2D]]、[[~text.Text]]、[[~patches.Patch]]、[[~patches.Polygon]]、[[~image.AxesImage]]など）の`picker`プロパティを設定すると、ピッキングを有効にできます。

`picker`プロパティには、さまざまな型の値を設定できます。

- `None`：このArtistのピッキングを無効にします（デフォルト）。
- `boolean`：Trueの場合、ピッキングが有効になり、マウスイベントがArtistの上で起きると、Artistがピックイベントを発生させます。
- `callable`：pickerが呼び出し可能オブジェクトの場合、それは、マウスイベントがArtistに当たったかどうかを判定する、利用者が用意した関数です。当たり判定のシグネチャは`hit, props = picker(artist, mouseevent)`です。マウスイベントがArtistの上で起きた場合は、`hit = True`を返します。`props`はプロパティの辞書で、[[~backend_bases.PickEvent]]の追加の属性になります。

Artistの`pickradius`プロパティには、許容範囲をポイント単位（1インチは72ポイント）で追加で設定できます。これは、マウスがどれだけ離れていてもマウスイベントを発生させられるかを決めます。

`picker`プロパティを設定してArtistのピッキングを有効にしたら、マウスの押下イベントでピックのコールバックを受け取るために、図のキャンバスのpick_eventにハンドラーを接続する必要があります。ハンドラーは、たいてい次のようになります。

@@7@@

コールバックに渡される[[~backend_bases.PickEvent]]には、必ず次の属性があります。

- `mouseevent`：ピックイベントを発生させた[[~backend_bases.MouseEvent]]。マウスイベントの便利な属性の一覧は、[イベントの属性](#event-attributes)を参照してください。
- `artist`：ピックイベントを発生させた[[~artist.Artist]]。

さらに、[[~lines.Line2D]]や[[~collections.PatchCollection]]などの一部のArtistは、ピッカーの条件を満たすデータのインデックス（たとえば、指定した`pickradius`の許容範囲内にある、線のすべての点）のような、追加のメタデータを付けることがあります。

### 簡単なピッキングの例 {#simple-picking-example}

下の例では、線のピッキングを有効にし、ピックの半径の許容範囲をポイント単位で設定します。`onpick`コールバック関数は、ピックイベントが線から許容範囲の距離内で起きたときに呼び出され、許容範囲内にあるデータの頂点のインデックスを受け取ります。この`onpick`コールバック関数は、ピックした位置にあるデータを表示するだけです。MatplotlibのArtistは、種類によって異なるデータをPickEventに付けられます。たとえば、`Line2D`はindプロパティを付けます。これは、ピックした点にある線のデータのインデックスです。線の`PickEvent`のプロパティについて詳しくは、`Line2D.pick`を参照してください。

@@8@@

### ピッキングの練習問題 {#picking-exercise}

1000個のガウス乱数からなる配列を100個集めたデータセットを作り、それぞれの標本平均と標準偏差を計算し（ヒント：NumPy配列にはmeanメソッドとstdメソッドがあります）、100個の平均と100個の標準偏差のxyマーカープロットを作ってください。plotコマンドが作った線をピックイベントに接続し、クリックされた点を生成したデータの元の時系列をプロットしてください。クリックした点の許容範囲内に複数の点がある場合は、複数のサブプロットを使って、複数の時系列をプロットできます。

練習問題の解答：

@@9@@
