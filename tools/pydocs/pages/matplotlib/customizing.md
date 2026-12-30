# スタイルシートとrcParamsを使ったMatplotlibのカスタマイズ

Matplotlibの動作とデフォルトのスタイルの多くは、rc（実行時設定、runtime configuration）の設定を使ってカスタマイズできます。現在の値は[[~matplotlib.rcParams]]に格納されています。

Matplotlibをカスタマイズする方法は3つあり、どれも実質的には[[~matplotlib.rcParams]]を変更します。

1. [実行時にrcParamsを設定する](ref:customizing-with-dynamic-rc-settings)。
2. [スタイルシートを使う](ref:customizing-with-style-sheets)。
3. [matplotlibrcファイルを変更する](ref:customizing-with-matplotlibrc-files)。

実行時のrcParamsの設定はスタイルシートより優先され、スタイルシートは`matplotlibrc`ファイルより優先されます。

## 実行時のrcの設定 {#runtime-rc-settings}

デフォルトのrc（実行時設定）の設定は、Pythonスクリプトの中で、またはPythonのシェルから対話的に、動的に変更できます。rcの設定はすべて、[[matplotlib.rcParams]]という辞書のような変数に格納されており、これはmatplotlibパッケージ全体に適用されます。設定できるrcParamsの完全な一覧は、[[matplotlib.rcParams]]を参照してください。rcParamsは、次の例のように直接変更できます。

@@1@@

[[~Axes.plot]]の通常の色を変えるには、*axes*の*prop_cycle*プロパティを変更しなければならないことに注意してください。

@@2@@

Matplotlibには、rcの設定を変更する便利な関数もいくつかあります。[[matplotlib.rc]]では、キーワード引数を使って、1つのグループの複数の設定をまとめて変更できます。

@@3@@

### 一時的なrcの設定 {#temporary-rc-settings}

[[matplotlib.rcParams]]オブジェクトは、[[matplotlib.rc_context]]コンテキストマネージャーを使って、一時的に変更することもできます。

@@4@@

[[matplotlib.rc_context]]は、関数の中のデフォルトを変更するデコレーターとしても使えます。

@@5@@

[[matplotlib.rcdefaults]]は、Matplotlibの標準のデフォルト設定を復元します。

rcParamsの値を設定するときには、ある程度の検証が行われます。詳しくは[[matplotlib.rcsetup]]を参照してください。

## スタイルシートの使用 {#using-style-sheets}

プロットの見た目を変えるもう1つの方法は、いわゆるスタイルシートでrcParamsを設定し、そのスタイルシートを[[matplotlib.style.use]]で読み込むことです。この方法では、読み込むスタイルシートを変えるだけで、異なるスタイルを簡単に切り替えられます。スタイルシートの形式は[matplotlibrc](ref:matplotlibrc-sample)ファイルと同じですが、スタイルシートで設定できるのは、プロットの実際のスタイルに関係するrcParamsだけです。*backend*などのほかのrcParamsは無視されます。`matplotlibrc`ファイルは、すべてのrcParamsをサポートします。このようになっているのは、別のマシンにインストールされているかどうか分からない依存関係を気にせずに、スタイルシートをマシンのあいだで持ち運べるようにするためです。rcParamsの完全な一覧は、[[matplotlib.rcParams]]を参照してください。スタイルシートで無視されるrcParamsの一覧は、[[matplotlib.style.use]]を参照してください。

[Matplotlibが提供する](doc:gallery/style_sheets/style_sheets_reference.html)定義済みのスタイルが多数あります。たとえば、「ggplot」という定義済みのスタイルは、（[R](https://www.r-project.org/)の人気のある描画パッケージである）[ggplot](https://ggplot2.tidyverse.org/)の見た目をまねたものです。このスタイルを使うには、次の行を追加します。

@@6@@

使えるスタイルをすべて一覧にするには、次のようにします。

@@7@@

### 独自のスタイルの定義 {#defining-your-own-style}

独自のスタイルを作り、スタイルシートのパスまたはURLを指定して[[style.use]]を呼び出すと、そのスタイルを使えます。

たとえば、次の内容で`./images/presentation.mplstyle`を作るとします。

@@8@@

論文用に設計したプロットを、プレゼンテーションで見栄えのするものに変えたいときは、次の行を追加するだけです。

@@9@@

### スタイルの配布 {#distributing-styles}

スタイルシートは、インポートできる標準的なPythonパッケージ（たとえば、PyPIで配布できるもの）に含められます。パッケージが`import mypackage`としてインポートでき、`mypackage/__init__.py`モジュールがある場合、`mypackage/presentation.mplstyle`スタイルシートを追加すると、`plt.style.use("mypackage.presentation")`として使えます。サブパッケージ（たとえば`dotted.package.name`）もサポートしています。

または、`<style-name>.mplstyle`ファイルを`mpl_configdir/stylelib`に置いて、Matplotlibにスタイルを認識させることもできます。その場合は、`style.use(<style-name>)`を呼び出して独自のスタイルシートを読み込めます。デフォルトの`mpl_configdir`は`~/.config/matplotlib`のはずですが、[[matplotlib.get_configdir()]]で確認できます。このディレクトリは、作成する必要があるかもしれません。環境変数[MPLCONFIGDIR](https://matplotlib.org/stable/install/environment_variables_faq.html#envvar-MPLCONFIGDIR)を設定して、Matplotlibがstylelib/フォルダを探すディレクトリを変えることもできます。詳しくは、[Matplotlibの設定ディレクトリの場所](ref:locating-matplotlib-config-dir)を参照してください。

`mpl_configdir/stylelib`にある独自のスタイルシートは、Matplotlibが定義するスタイルシートと名前が同じ場合、それを上書きすることに注意してください。

`<style-name>.mplstyle`ファイルを適切な`mpl_configdir`に置いたら、次のようにしてスタイルを指定できます。

@@10@@

### スタイルの組み合わせ {#composing-styles}

スタイルシートは、組み合わせて使えるように設計されています。そのため、色をカスタマイズするスタイルシートと、プレゼンテーション用に要素の大きさを変えるスタイルシートを、別々に用意できます。これらのスタイルは、スタイルのリストを渡すことで簡単に組み合わせられます。

@@11@@

右側にあるスタイルは、左側のスタイルですでに定義されている値を上書きすることに注意してください。

### 一時的なスタイルの設定 {#temporary-styling}

特定のコードブロックにだけスタイルを使い、全体のスタイルは変えたくない場合のために、styleパッケージには、変更を特定のスコープに限定するコンテキストマネージャーがあります。スタイルの変更をほかから切り離すには、次のように書きます。

@@12@@

## `matplotlibrc`ファイル {#the-matplotlibrc-file}

Matplotlibは、`matplotlibrc`設定ファイルを使って、あらゆる種類のプロパティをカスタマイズします。これらを「rc設定」または「rcパラメータ」と呼びます。図の大きさとDPI、線の幅、色とスタイル、Axes、軸とグリッドのプロパティ、テキストとフォントのプロパティなど、Matplotlibのほとんどすべてのプロパティのデフォルトを制御できます。`matplotlibrc`は、Matplotlibを設定するために起動時に読み込まれます。Matplotlibは、次の順に4つの場所で`matplotlibrc`を探します。

1. 現在の作業ディレクトリの`matplotlibrc`。通常、ほかの場所には適用したくない特定のカスタマイズに使う。

2. `$MATPLOTLIBRC`がファイルならそのファイル、そうでなければ`$MATPLOTLIBRC/matplotlibrc`。

3. 次に、プラットフォームに応じて、利用者固有の場所を探す。

   - LinuxとFreeBSDでは、`.config/matplotlib/matplotlibrc`（環境をカスタマイズしている場合は`$XDG_CONFIG_HOME/matplotlib/matplotlibrc`）を探す。

   - ほかのプラットフォームでは、`.matplotlib/matplotlibrc`を探す。

   [Matplotlibの設定ディレクトリの場所](ref:locating-matplotlib-config-dir)を参照。

4. `INSTALL/matplotlib/mpl-data/matplotlibrc`。`INSTALL`は、Linuxでは`/usr/lib/python3.10/site-packages`のような場所、Windowsでは`C:\Python310\Lib\site-packages`のような場所。matplotlibをインストールするたびにこのファイルは上書きされるので、カスタマイズを残したい場合は、このファイルを利用者固有のmatplotlibディレクトリに移すこと。

`matplotlibrc`ファイルが見つかると、ほかのパスは検索し*ません*。`style.use('<path>/<style-name>.mplstyle')`で[スタイルシート](ref:customizing-with-style-sheets)を指定した場合、スタイルシートで指定した設定は、`matplotlibrc`ファイルの設定より優先されます。

現在有効な`matplotlibrc`ファイルがどこから読み込まれたかを表示するには、次のようにします。

@@13@@

[matplotlibrcファイル](ref:matplotlibrc-sample)の例は下を、設定できるrcParamsの完全な一覧は[[matplotlib.rcParams]]を参照してください。

### デフォルトの`matplotlibrc`ファイル {#the-default-matplotlibrc-file}

@@include:lib/matplotlib/mpl-data/matplotlibrc@@
