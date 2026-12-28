import {themes as prismThemes} from 'prism-react-renderer';
import rehypeKatex from 'rehype-katex';
import remarkMath from 'remark-math';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

const repo = 'https://github.com/dOtOb9/docs-ja';

const config: Config = {
  title: '技術ドキュメント日本語訳',
  tagline: '公式ドキュメントの非公式日本語訳',
  favicon: 'img/favicon.svg',
  future: {v4: true},

  url: 'https://dotob9.github.io',
  baseUrl: '/docs-ja/',
  organizationName: 'dOtOb9',
  projectName: 'docs-ja',
  trailingSlash: false,

  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  markdown: {hooks: {onBrokenMarkdownLinks: 'throw', onBrokenMarkdownImages: 'throw'}},

  i18n: {defaultLocale: 'ja', locales: ['ja']},

  presets: [
    [
      'classic',
      {
        docs: {
          routeBasePath: '/',
          numberPrefixParser: false, // 01_table_oriented などの番号をそのままURLに使う
          sidebarPath: './sidebars.ts',
          remarkPlugins: [[remarkMath, {singleDollarTextMath: false}]], // $$…$$ だけを数式にする（シェルの $ を壊さない）
          rehypePlugins: [rehypeKatex],
          editUrl: `${repo}/edit/main/`,
        },
        blog: false,
        theme: {customCss: ['./src/css/custom.css', './node_modules/katex/dist/katex.min.css']},
      } satisfies Preset.Options,
    ],
  ],

  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        language: ['en', 'ja'],
        indexBlog: false,
        docsRouteBasePath: '/',
      },
    ],
  ],

  themeConfig: {
    colorMode: {respectPrefersColorScheme: true},
    navbar: {
      title: '技術ドキュメント日本語訳',
      items: [
        {type: 'docSidebar', sidebarId: 'numpy', label: 'NumPy', position: 'left'},
        {type: 'docSidebar', sidebarId: 'pandas', label: 'pandas', position: 'left'},
        {type: 'docSidebar', sidebarId: 'matplotlib', label: 'Matplotlib', position: 'left'},
        {type: 'docSidebar', sidebarId: 'geopandas', label: 'GeoPandas', position: 'left'},
        {type: 'docSidebar', sidebarId: 'postgis', label: 'PostGIS', position: 'left'},
        {type: 'docSidebar', sidebarId: 'webgpu', label: 'WebGPU', position: 'left'},
        {href: repo, label: 'GitHub', position: 'right'},
      ],
    },
    footer: {
      style: 'light',
      copyright: `各プロジェクトの公式サイトではなく、承認や推奨を受けたものでもない、非公式の日本語訳です。原文の著作権とライセンスは、各ドキュメントの「はじめに」にあります。`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
      additionalLanguages: ['bash', 'wgsl', 'glsl'],
      magicComments: [
        {className: 'theme-code-block-highlighted-line', line: 'highlight-next-line', block: {start: 'highlight-start', end: 'highlight-end'}},
        {className: 'code-removed', line: 'removed-next-line'},
      ],
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
