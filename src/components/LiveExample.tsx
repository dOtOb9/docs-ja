import type {ReactNode} from 'react';

type Props = {src: string; href: string; caption?: string};

/**
 * 元のサイトのサンプル（href）を埋め込む。
 * エディタ（src）は別ドメインのページに埋め込むと window.parent.location を読めずに止まるので、リンクにする
 */
export default function LiveExample({src, href, caption}: Props): ReactNode {
  const label = caption || '別のウィンドウでサンプルを開く';
  return (
    <figure className="liveExample">
      <iframe src={href} title={caption || 'WebGPUのサンプル'} loading="lazy" allowFullScreen />
      <figcaption>
        <a href={href} target="_blank" rel="noopener noreferrer">
          {label}
        </a>
        {" ／ "}
        <a href={src} target="_blank" rel="noopener noreferrer">
          コードを見る・書き換える
        </a>
      </figcaption>
    </figure>
  );
}
