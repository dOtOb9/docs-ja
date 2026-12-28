import type {ReactNode} from 'react';

type Props = {src: string; href: string; caption?: string};

/** 元のサイトのエディタを埋め込み、コードと実行結果を表示する */
export default function LiveExample({src, href, caption}: Props): ReactNode {
  const label = caption || '別のウィンドウでサンプルを開く';
  return (
    <figure className="liveExample">
      <iframe src={src} title={caption || 'WebGPUのサンプル'} loading="lazy" allowFullScreen />
      <figcaption>
        <a href={href} target="_blank" rel="noopener noreferrer">
          {label}
        </a>
      </figcaption>
    </figure>
  );
}
