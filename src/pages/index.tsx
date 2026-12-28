import type {ReactNode} from 'react';
import Link from '@docusaurus/Link';
import Heading from '@theme/Heading';
import Layout from '@theme/Layout';

const GUIDES = [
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
    body: '全49章。三角形の描画から、テクスチャ、3Dの数学、コンピュートシェーダまで。',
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
