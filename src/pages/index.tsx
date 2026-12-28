import type {ReactNode} from 'react';
import Link from '@docusaurus/Link';
import Heading from '@theme/Heading';
import Layout from '@theme/Layout';

const GUIDES = [
  {
    to: '/numpy',
    title: 'NumPyユーザーガイド',
    body: '翻訳中。初心者向けの基礎、クイックスタート、配列の作成、インデックス指定、ブロードキャスト、コピーとビューを公開。',
  },
  {
    to: '/pandas',
    title: 'pandasユーザーガイド',
    body: '翻訳中。10分間入門を公開。選択、集約、結合、時系列、ファイルの読み書きまで。',
  },
  {
    to: '/matplotlib',
    title: 'Matplotlibユーザーガイド',
    body: '翻訳中。クイックスタートガイドを公開。FigureとAxes、スタイル、軸、カラーマップまで。',
  },
  {
    to: '/geopandas',
    title: 'GeoPandasユーザーガイド',
    body: '全21ページ。データ構造、地図作成、投影法、空間結合など。練習問題とノートブック版つき。',
  },
  {
    to: '/postgis',
    title: 'PostGISワークショップ',
    body: '全43章。ニューヨーク市のデータで学ぶ空間SQLの入門。すぐに始められるDocker環境つき。',
  },
  {
    to: '/webgpu',
    title: 'WebGPUを基本から学ぶ',
    body: '全58章。三角形の描画から、テクスチャ、3Dの数学、コンピュートシェーダまで。',
  },
];

export default function Home(): ReactNode {
  return (
    <Layout description="技術ドキュメントの非公式日本語訳">
      <main className="container home">
        <Heading as="h1">技術ドキュメント日本語訳</Heading>
        <p>公式ドキュメントの非公式な日本語訳をまとめています。</p>
        <ul>
          {GUIDES.map((g) => (
            <li key={g.to}>
              <Link to={g.to}>{g.title}</Link>
              <p>{g.body}</p>
            </li>
          ))}
        </ul>
      </main>
    </Layout>
  );
}
