import type {ReactNode} from 'react';

type Props = {src: string; width?: number; height?: number; caption?: string};

/** 元のサイトにある操作できる図を埋め込む */
export default function LiveDiagram({src, width, height = 400, caption}: Props): ReactNode {
  return (
    <figure className="liveDiagram">
      <iframe src={src} title={caption || '操作できる図'} loading="lazy" style={{maxWidth: width, height}} />
      {caption && <figcaption>{caption}</figcaption>}
    </figure>
  );
}
