# マルチコアCPUで高性能なNumPyコードを書く

## はじめに {#introduction}

NumPyは、ベクトル化された演算を活用して、Pythonで高性能な数値計算を行うために設計されています。しかし、ベクトル化だけでは、マルチコアプロセッサの能力を十分に活用できるとは限りません。並列性を活かすには、追加の方策が必要です。

この節では、次の内容を扱います。

- [Pythonでマルチコアプロセッサを使うための一般的な概念](#general-concepts-for-multi-core-processors-in-python)
- [Pythonの標準ライブラリでマルチコアプロセッサを使う](#using-multi-core-processors-with-python-standard-libraries)
- [マルチコア処理のためのサードパーティのライブラリ](#third-party-libraries-for-multi-core-processing)

## Pythonでマルチコアプロセッサを使うための一般的な概念 {#general-concepts-for-multi-core-processors-in-python}

### マルチプロセス {#multiprocessing}

マルチプロセスは、それぞれが独自のPythonインタープリターとメモリ空間を持つ複数のプロセスを、同時に実行できるようにする技術です。Pythonは、マルチプロセスを簡単に使うための高レベルのAPIとして、[concurrent.futures.ProcessPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.ProcessPoolExecutor)クラスを提供しています。

まず、マルチプロセスの長所と短所を簡単に紹介します。

#### 長所 {#pros}

- グローバルインタープリターロック（GIL）を回避し、本当の並列実行ができる
- メモリ空間が分かれているため、意図しないデータの共有を避けられる

#### 短所 {#cons}

- プロセスごとにメモリ空間が分かれているため、メモリの使用量が増える
- プロセス間でのデータの共有が難しく、オブジェクトのシリアライズ（pickle化）が必要になる

#### 一般的なヒント {#general-tips}

マルチプロセスを利用するための一般的なヒントを次に示します。一部は、[マルチプロセスの例](#multiprocessing-example)でも使っています。

##### 作成のオーバーヘッドを減らす {#reduce-creation-overhead}

プロセスを作成するには、新しいPythonインタープリターとメモリ空間を初期化する必要があるため、スレッドの作成に比べてオーバーヘッドが大きくなります。このオーバーヘッドを減らすには、次の方策を検討してください。

- プロセスプールを使い、タスクごとに新しいプロセスを作成する代わりに、既存のプロセスを再利用します。この機能は、[concurrent.futures.ProcessPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.ProcessPoolExecutor)が提供しています。
- 適切な開始方式を選びます。アプリケーションで安全だとわかっている場合を除き、`fork`を明示的に選ぶことは避けてください。マルチスレッドのプロセスのforkには問題があり、デッドロックやクラッシュにつながる可能性があります。Python 3.14では、マルチスレッドのプロセスでよく起こる非互換を避けるため、POSIXプラットフォームのデフォルトの開始方式が`fork`から`forkserver`に変わりました。詳細は、[multiprocessingのドキュメント](https://docs.python.org/ja/3/library/multiprocessing.html#contexts-and-start-methods)を参照してください。

##### 通信のオーバーヘッドを減らす {#reduce-communication-overhead}

プロセス間通信（IPC）では、データのシリアライズとプロセス間の転送のために、大きなオーバーヘッドが生じることがあります。Pythonでプロセス間で渡せるのは、pickle化できるオブジェクトだけです。この制限のため、マルチプロセスは、プロセス間でデータを頻繁にシリアライズする必要があるプログラムには適していません。

通信のオーバーヘッドを減らすには、次の方策を検討してください。

- プロセス間で転送するデータの量を最小限にします。
- 複数のプロセスからアクセスする必要がある大きなデータには、[multiprocessing.shared_memory](https://docs.python.org/ja/3/library/multiprocessing.shared_memory.html#module-multiprocessing.shared_memory)、[multiprocessing.Array](https://docs.python.org/ja/3/library/multiprocessing.html#multiprocessing.Array)、[multiprocessing.Value](https://docs.python.org/ja/3/library/multiprocessing.html#multiprocessing.Value)のような共有メモリの仕組みを使います。
- [処理の負荷を分散](#balance-processing-load)して、すべてのプロセスを効率よく使い、待機時間を避けます。

##### pickle化に関する注意点 {#pickling-considerations}

マルチプロセスを使う場合、ワーカー関数とその引数は、pickle化できなければなりません。複雑なデータ構造や動的に定義した関数を扱う場合、この要件が制限になることがあります。

pickle化に関する問題が起きたら、次の方策を検討してください。

- より単純なデータ構造や関数を使うように、コードをリファクタリングします。例えば、ワーカー関数をモジュールのトップレベルで定義し、ラムダや入れ子の関数を避けます。
- [joblib](https://github.com/joblib/joblib)のようなサードパーティのライブラリを検討します。`joblib`のデフォルトのバックエンドである`loky`は、シリアライズに[cloudpickle](https://github.com/cloudpipe/cloudpickle)を利用しており、標準の`pickle`モジュールよりも幅広いPythonオブジェクトを扱えます。詳細は、`joblib`のドキュメントの[Serialization of un-picklable objects](https://joblib.readthedocs.io/en/latest/auto_examples/serialization_and_wrappers.html)を参照してください。

### マルチスレッド {#multithreading}

マルチスレッドでは、同じプロセスの中で、同じメモリ空間を共有する複数のスレッドを実行できます。

フリースレッドPythonは、Python 3.13で実験的に導入され、Python 3.14で正式にサポートされる（実験的でない）機能になりました。スレッドセーフになるように明示的に設計されたライブラリと組み合わせると、スレッドで本当の並列実行が可能になります。フリースレッドのPythonビルドの詳細は、[Python Free-Threading Guide](https://py-free-threading.github.io/)を参照してください。

Pythonは、スレッドによる並列処理のための高レベルのAPIとして、[concurrent.futures.ThreadPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.ThreadPoolExecutor)クラスを提供しています。Pythonには、[concurrent.futures.InterpreterPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.InterpreterPoolExecutor)もあります。これは、別々のスレッドで動作する複数のインタープリターを使い、インタープリター間でPythonオブジェクトを共有しないようにするものです。ただし、NumPyではまだ使えません（詳細は[gh-24755](https://github.com/numpy/numpy/issues/24755)を参照してください）。

マルチスレッドの主な長所と短所は次のとおりです。

#### 長所 {#multithreading-pros}

- スレッドが同じメモリ空間を共有するため、メモリの使用量が少ない
- スレッド間の通信が簡単

#### 短所 {#multithreading-cons}

- ほかのスレッドが読み取っているときに共有データを変更すると、競合状態が起こる可能性がある
- スレッドセーフでないPythonライブラリや、フリースレッドのPythonビルドへの対応が限られているPythonライブラリを使う場合、性能の向上が限られる

#### 一般的なヒント {#multithreading-general-tips}

マルチスレッドを利用するための一般的なヒントを次に示します。Pythonのフリースレッドビルドで、組み込み型のスレッドセーフ性がどこまで保証されるかについては、Pythonのドキュメントの[Thread Safety Guarantees](https://docs.python.org/3.15/library/threadsafety.html#thread-safety-guarantees)を参照してください。一部のヒントは、[マルチスレッドの例](#multithreading-example)でも使っています。

##### 競合状態を避ける {#avoid-race-conditions}

競合状態は、複数のスレッドが共有データを同時に更新したときに起こり、結果が予測できなくなります。競合状態を避けるには、次の方策を検討してください。

- スレッドローカルストレージを使うか、スレッドにデータを明示的に渡すようにプログラムを設計し、スレッド間で共有するデータの量を最小限にします。
- 可能であれば、イミュータブルなNumPyの配列や、読み取り専用のアクセスを優先します。明示的な同期の必要が減るためです。
- スレッドセーフなデータ構造や、ロック、セマフォ、条件変数などの同期プリミティブを使って、共有データへのアクセスを管理します。これらの同期の仕組みは、使い方を誤るとデッドロックを引き起こすことがあるため、注意して使ってください。

##### CPUのオーバーサブスクリプションを避ける {#avoid-cpu-oversubscription}

行列の乗算や線形代数の関数（[線形代数](doc:reference/routines.linalg.html#routines-linalg)を参照）など、NumPyの一部の演算は、内部で使うBLASライブラリ（OpenBLAS、MKLなど）が提供する複数のスレッドを使うことがあります。

利用できるすべてのCPUコアをすでに使っている別のスレッドプールからこれらの演算を実行すると、CPUのオーバーサブスクリプションが起こることがあります。この状況では、外側のスレッドプールとBLASのスレッドが同じCPUの資源を奪い合い、性能が低下することがあります。

CPUのオーバーサブスクリプションを避けるには、次の方策を検討してください。

- 例えば[threadpoolctl](https://github.com/joblib/threadpoolctl)を使って、BLASのスレッド数を1に制限します。

### マルチプロセスとマルチスレッドに共通のヒント {#common-tips-for-both-multiprocessing-and-multithreading}

#### 処理の負荷を分散する {#balance-processing-load}

処理の負荷がワーカーに均等に分配されていないと、一部のワーカーが早くタスクを終え、ほかのワーカーがまだ作業している間、待機し続けることがあります。その結果、資源を効率よく使えず、全体の実行時間が長くなります。

負荷をうまく分散するには、次の方策を検討してください。

- タスクをあらかじめ割り当てるのではなく、ワーカーの手が空いたときに割り当てる、動的なタスクの割り当てを使います。
- `chunksize`パラメーターを確認し、タスクが小さすぎず（過大なオーバーヘッドの原因になります）、大きすぎない（負荷の偏りの原因になります）ようにします。

#### 正しいCPU数を調べる {#determine-the-correct-number-of-cpus}

Pythonには、システムのCPU数を得る[os.cpu_count](https://docs.python.org/ja/3/library/os.html#os.cpu_count)関数と、現在のプロセスのCPU数を得る[os.process_cpu_count](https://docs.python.org/ja/3/library/os.html#os.process_cpu_count)関数があります。しかし、一部の環境（DockerコンテナやHPCクラスターなど）では、プロセスが実際に使えるCPU数と一致しないことがあります。

利用できるCPUの数をより正確に得るには、次の方策を検討してください。

- [joblib.cpu_count()](https://joblib.readthedocs.io/en/latest/generated/joblib.cpu_count.html)を使います。CPUアフィニティの設定やLinuxのCFSスケジューラーの割り当て制限などの制約が考慮されます（joblibの詳細は[joblib](#joblib)の節を参照）。

## Pythonの標準ライブラリでマルチコアプロセッサを使う {#using-multi-core-processors-with-python-standard-libraries}

この節では、Pythonの標準ライブラリを使って、NumPyでマルチコアプロセッサを活用する方法を示します。

例として、[マンデルブロ集合](https://ja.wikipedia.org/wiki/マンデルブロ集合)の生成を使います。マンデルブロ集合は、次の反復関数で定義される数列が無限大に発散しない複素数`c`の集合として定義されます。

$$
z_{n+1} = z_n^2 + c, \quad z_0 = 0
$$

決まった回数の反復のあとで、$$z_n$$の絶対値が有界のまま（つまり、ある閾値、通常は`2`を超えない）であれば、`c`はマンデルブロ集合に含まれるとみなされます。

この定義に従うと、複素平面上の各点を独立に計算できるため、並列計算に適しています。

次の画像の暖色は、複素平面上の各点で、数列が発散するまでにかかった反復の回数を表しています。

![マンデルブロ集合](./img/np_mandelbrot.png)

### マルチプロセスの例 {#multiprocessing-example}

次のコードは、[concurrent.futures.ProcessPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.ProcessPoolExecutor)を使って、マンデルブロ集合の生成を複数のプロセスで並列化する方法を示しています。

この例は、効率よりもわかりやすさを優先しています。実際には、プロセス間で大きなNumPyの配列を転送すると、コストが高くなることがあります。共有メモリの配列を定義するか、各プロセスの中で配列を作成するほうが、効率の良い実装になることがあります。

@@1@@

### マルチスレッドの例 {#multithreading-example}

マルチプロセスの例と同じように、[concurrent.futures.ThreadPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.ThreadPoolExecutor)を使って、マンデルブロ集合の生成を複数のスレッドで並列化する方法を示します。より詳しい説明とほかの例は、[Examples Demonstrating Free-Threaded Python](https://py-free-threading.github.io/examples/)を参照してください。

#### 準備 {#setup}

##### フリースレッドビルドのPythonをインストールする {#install-a-free-threaded-build-python}

マルチスレッドの例を実行する前に、Python 3.13以降のフリースレッドビルドがあることを確認してください。フリースレッドビルドのPythonをインストールする方法は、[Installing Free-Threaded Python](https://py-free-threading.github.io/installing-cpython/)を参照してください。

[Pythonのドキュメント](https://docs.python.org/ja/3/howto/free-threading-python.html)によると、Pythonのビルドがフリースレッドかどうかを確かめる方法はいくつかあります。

- ターミナルで`python -VV`を実行し、`free-threading build`と表示されることを確認します。
- Pythonシェルで`sys._is_gil_enabled()`の値を調べます。`False`が返されるはずです。

#### コードの例 {#code-example}

次のコードは、[concurrent.futures.ThreadPoolExecutor](https://docs.python.org/ja/3/library/concurrent.futures.html#concurrent.futures.ThreadPoolExecutor)を使って、マンデルブロ集合の生成を複数のスレッドで並列化する方法を示しています。

この実装では、いくつかの配列をスレッド間で共有しています。例えば、`SHARED_readonly_arr`は、評価する複素数を保持する読み取り専用の配列です。`SHARED_updating_steps`は、各点の反復の回数を保持する配列です。

@@2@@

## マルチコア処理のためのサードパーティのライブラリ {#third-party-libraries-for-multi-core-processing}

実際の多くの場面では、Pythonの標準ライブラリを使うよりも、サードパーティのライブラリのほうが便利で効率の良い解決策になることがあります。

### Dask {#dask}

Daskは、1台のマシンだけでなくマシンのクラスターでも使える、並列計算の機能を提供するオープンソースのライブラリです。NumPyの`ndarray`に似たAPIを持つ`DaskArray`も提供しています。NumPyに慣れていれば、`DaskArray`を簡単に使い始められます。

- Daskのドキュメント：https://docs.dask.org/en/stable/
- DaskのGitHubリポジトリ：https://github.com/dask/dask

### joblib {#joblib}

`joblib`は、タスクの並列化を簡単にする補助関数を提供するライブラリです。

例えば、次のような機能があります。

- `joblib`のデフォルトのバックエンドである`loky`は、シリアライズに[cloudpickle](https://github.com/cloudpipe/cloudpickle)を利用しており、標準の`pickle`モジュールよりも幅広いPythonオブジェクト（ラムダ関数など）を扱えます。
- [joblib.cpu_count()](https://joblib.readthedocs.io/en/latest/generated/joblib.cpu_count.html)は、CPUアフィニティの設定やLinuxのCFSスケジューラーの割り当て制限などの制約を考慮して、現在のプロセスが使えるCPU数を返します。Dockerコンテナなどの資源が制限された環境では、[os.cpu_count](https://docs.python.org/ja/3/library/os.html#os.cpu_count)関数や[os.process_cpu_count](https://docs.python.org/ja/3/library/os.html#os.process_cpu_count)関数よりも正確な値が得られることがあります。

`joblib`の詳細は、次の資料を参照してください。

- joblibのドキュメント：https://joblib.readthedocs.io/en/latest/
- joblibのGitHubリポジトリ：https://github.com/joblib/joblib

### threadpoolctl {#threadpoolctl}

`threadpoolctl`は、BLASやOpenMPなどのライブラリが使うスレッドプールを含め、Pythonのスレッドプールの動作を制御するユーティリティを提供するライブラリです。スレッドを使うライブラリを複数使うときに、CPUのオーバーサブスクリプションを避けられます。

`threadpoolctl`の詳細は、次の資料を参照してください。

- threadpoolctlのGitHubリポジトリ：https://github.com/joblib/threadpoolctl
