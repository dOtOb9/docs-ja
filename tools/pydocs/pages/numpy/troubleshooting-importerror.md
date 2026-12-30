# トラブルシューティング

:::note

この情報は定期的に更新されることがあるため、[最新のバージョン](https://numpy.org/devdocs/user/troubleshooting-importerror.html)を見ていることを確認してください。

:::

## ImportError {#importerror}

インストールの失敗やセットアップの問題が原因で、次のエラーメッセージが表示されることがあります。

@@1@@

このエラーには、トラブルシューティングに役立つ追加の情報も含まれています。

- Pythonのバージョン
- NumPyのバージョン

この両方を注意深く調べて、期待どおりのものかどうかを確認してください。環境変数`PATH`または`PYTHONPATH`を確認する必要があるかもしれません（下の[環境変数の確認](#check-environment-variables)を参照）。

以降の節では、よく報告される問題をセットアップごとに一覧にしています。載せるべきだと思う問題や解決策があれば、追加できるように、NumPyのIssueを作成してください。

システムやセットアップによって、よく報告される問題がいくつかあります。次の助言のどれも役に立たない場合は、さらに調査したりサポートを求めたりするときに、必ず次のことを書いてください。

- Pythonをどのようにインストールしたか
- NumPyをどのようにインストールしたか
- オペレーティングシステム
- 複数のバージョンのPythonがインストールされているかどうか
- ソースからビルドした場合は、コンパイラのバージョンと、できればビルドログ

### `conda`（Anaconda）のPythonを使っている場合 {#using-python-from-conda-anaconda}

condaの環境を有効化していることを確認してください。[condaのユーザーガイド](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html#activating-an-environment)も参照してください。外部のエディターや開発環境を使っている場合は、正しくセットアップする必要があります。よくあるセットアップの解決策は、下を参照してください。

### PyCharmをAnacondaのPythonと使っている場合 {#using-pycharm-with-anaconda-python}

PyCharmをAnacondaと一緒に使うときには、よくある問題がいくつかあります。[PyCharmのサポート](https://www.jetbrains.com/help/pycharm/conda-support-creating-conda-virtual-environment.html)を参照してください。

### VS CodeをAnacondaのPython（または環境）と使っている場合 {#using-vs-code-with-anaconda-python-or-environments}

よく報告される問題は、VSCodeの中での環境の有効化に関するものです。VSCodeを仮想環境やcondaと一緒に使うための正しいセットアップ方法については、[VSCodeのサポート](https://code.visualstudio.com/docs/python/environments)を参照してください。

### Eclipse/PyDevをAnacondaのPython（または環境）と使っている場合 {#using-eclipse-pydev-with-anaconda-python-or-environments}

特定のconda環境でAnacondaのPythonを使うようにEclipse/PyDevを適切に設定する方法は、[Anacondaのドキュメント](https://docs.anaconda.com/working-with-conda/ide-tutorials/eclipse-pydev/)を参照してください。

### Windowsでのデバッグビルド {#debug-build-on-windows}

Windowsでは、プロジェクトを`DEBUG`モードでビルドする代わりに、デバッグシンボルを付け、最適化をせずに、`RELEASE`モードでビルドしてみてください。Windowsで完全な`DEBUG`モードにすると、Pythonが探すDLLの名前が変わります。そのため、本当に`DEBUG`モードで作業したい場合は、NumPyを含めて、使っているPythonモジュールのスタック全体を再コンパイルする必要があります。

### すべてのセットアップ {#all-setups}

NumPyのインストールが古い、または不正であることによる、単純な問題が起こることもあります。この場合は、NumPyをアンインストールして再インストールしてみるだけでよいかもしれません。アンインストールしたあとに、NumPyが見つからないことを確認してください。

### 開発用のセットアップ {#development-setup}

開発用のセットアップを使っている場合は、`git clean -xdf`を実行して、バージョン管理下にないファイルをすべて削除してください（`site.cfg`など、自分で行った変更を失わないように注意してください）。多くの場合、古いビルドのファイルが、正しくないビルドの原因になることがあります。

### 環境変数の確認 {#check-environment-variables}

一般に、環境変数の設定と確認の方法は、システムによって異なります。正しいPythonシェルを開ける場合は、Pythonで次のコードを実行することもできます。

@@2@@

これは主に、期待しているバージョンのPythonやNumPyが実行されていない場合に役立ちます。

## 下流のImportError、AttributeError、C-API/ABIの非互換性 {#downstream-importerror-attributeerror-or-c-api-abi-incompatibility}

次のようなメッセージが、

@@3@@

`ImportError`として、または次のエラーとともに表示される場合や、

@@4@@

次のようなほかのエラーが表示される場合、

@@5@@

またはCythonで実装されたパッケージで次のエラーが表示される場合は、

@@6@@

NumPyに依存するパッケージが、見つかったNumPyのバージョンと互換性のない方法でビルドされています。このエラーが最近のNumPy 2へのアップグレードによるものなら、最も簡単な解決策は、NumPyを`'numpy<2'`にダウングレードすることかもしれません。

原因を理解するには、トレースバックを（後ろから）調べて、NumPyの中ではない最初の行を探し、どのパッケージに互換性がないかを確認します。最適な解決策を見つけられるように、NumPyのバージョンと、互換性のないパッケージのバージョンを控えておいてください。

互換性がない理由には、さまざまなものがあります。

- 最近NumPyを（おそらくNumPy 2に）アップグレードし、ほかのモジュールもアップグレードする必要が生じた（NumPy 2は2024年6月にリリースされました）。

- バージョンの制約があり、`pip`が、互換性のないパッケージの組み合わせをインストールした可能性がある。

- ローカルでコンパイルしたか、コンパイル済みの拡張をほかの場所からコピーした（これは一般に良くない考えです）。

通常、最良の解決策は、失敗しているパッケージをアップグレードすることです。

- たとえば`pip`でインストールした場合は、`pip install package_name --upgrade`でアップグレードしてみてください。

- 自分のパッケージか、ローカルでビルドしたものの場合は、新しいNumPyのバージョン用に再コンパイルする必要があります（詳しくは[NumPyに依存するパッケージの作者向けの情報](doc:dev/depending_on_numpy.html#depending-on-numpy)を参照）。パッケージを再インストールするだけで直ることもあります。

これらの手順でうまくいかない場合は、パッケージのメンテナーに知らせてください。おそらく、互換性のある新しいリリースを作る必要があるからです。

ただし、互換性のあるバージョンがまだ存在しない、またはほかの理由でインストールできないため、アップグレードできないこともあります。その場合は、次のようにします。

- 互換性のあるNumPyのバージョンをインストールする。

  - `pip install 'numpy<2'`でNumPyのダウングレードを試す（NumPy 2は2024年6月にリリースされました）。
  - NumPyのバージョンが古い場合は、たとえば`pip install numpy --upgrade`でアップグレードを試す。

- `pip`がNumPyとパッケージの互換性のあるバージョンを解決できるように、失敗しているパッケージにバージョンの固定を追加する。

## セグメンテーション違反またはクラッシュ {#segfaults-or-crashes}

NumPyは、演算を高速化するために、CPUの高度な機能（SIMD）を使おうとします。「illegal instruction」エラーやセグメンテーション違反が起こる場合、1つの原因として、環境が、これらの機能のうち1つ以上をサポートしていると主張しながら、実際にはサポートしていないことが考えられます。これは、dockerイメージやVM（qemu、VMWareなど）の中で起こることがあります。

`np.show_runtime()`の出力を使うと、どのSIMD機能が検出されたかを確認できます。次に例を示します。

@@7@@

この場合、`found`の項目にAVX2とFMA3が表示されているので、Pythonを実行する前に環境で`NPY_DISABLE_CPU_FEATURES="AVX2,FMA3"`を設定すると、これらを無効にしてみることができます（Windowsのcmd.exeの場合）。

@@8@@

threadpoolctlをインストールすると、`np.show_runtime()`は追加の情報を表示します。

@@9@@

PyPIのwheelを使っている場合、それには、行列演算を高速化するためにOpenBLASプロジェクトのコードが含まれています。このコードもSIMD命令を使おうとすることがあります。どの命令を使うかを選ぶ仕組みは異なり、CPUのアーキテクチャに基づいています。このアーキテクチャは、`OPENBLAS_CORETYPE`を設定すると上書きできます。`x86_64`の最小の値は`OPENBLAS_CORETYPE=Haswell`です。これも、Pythonを実行する前に設定する必要があります（今度はposixの場合）。

@@10@@
