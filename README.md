# 技術ドキュメント日本語訳

公式ドキュメントの非公式な日本語訳をまとめた[Docusaurus](https://docusaurus.io/)サイトです。

公開先：https://dotob9.github.io/docs-ja/

| ドキュメント | 場所 | 原文 | ライセンス |
| --- | --- | --- | --- |
| NumPyユーザーガイド（翻訳中） | `docs/numpy/` | [numpy/numpy](https://github.com/numpy/numpy)（v2.5.5） | [BSD 3-Clause](./licenses/numpy.txt) |
| pandasユーザーガイド（翻訳中） | `docs/pandas/` | [pandas-dev/pandas](https://github.com/pandas-dev/pandas)（v3.1.2） | [BSD 3-Clause](./licenses/pandas.txt) |
| Matplotlibユーザーガイド（翻訳中） | `docs/matplotlib/` | [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib)（v3.11.2） | [Matplotlib License](./licenses/matplotlib.txt) |
| GeoPandasユーザーガイド | `docs/geopandas/` | [geopandas/geopandas](https://github.com/geopandas/geopandas)（`1dc7ce1`） | [BSD 3-Clause](./licenses/geopandas.txt) |
| PostGISワークショップ | `docs/postgis/`、`docker/postgis/` | [postgis/postgis-workshops](https://github.com/postgis/postgis-workshops)（`41785c5`） | [CC BY-SA 3.0 US](https://creativecommons.org/licenses/by-sa/3.0/us/)（`docs/postgis/`） |
| WebGPU Fundamentals | `docs/webgpu/` | [webgpu/webgpufundamentals](https://github.com/webgpu/webgpufundamentals)（`f2c1c47`） | [BSD 3-Clause](./licenses/webgpufundamentals.txt) |

各プロジェクトの公式サイトではありません。

## 開発

Node.js 20以上が必要です。

```bash
npm ci
npm start       # 開発サーバー（検索は使えません）
npm run build   # build/ に静的ファイルを生成
npm run serve   # 生成結果を確認（検索も使えます）
```

`main`にpushすると、GitHub ActionsがビルドしてGitHub Pagesに公開します。

`static/geopandas/notebooks/`のノートブックは本文とは別管理です。本文を直したら、必要に応じてこちらも更新します。

NumPy、pandas、Matplotlibのページは`tools/pydocs/`の訳文から生成します。手順は[tools/pydocs/README.md](./tools/pydocs/README.md)を参照してください。
