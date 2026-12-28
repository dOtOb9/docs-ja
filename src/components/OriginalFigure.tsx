import type {ReactNode} from 'react';

/** このサイトに移していない、操作できる図の代わり */
export default function OriginalFigure({href}: {href: string}): ReactNode {
  return (
    <p className="originalFigure">
      ここには操作できる図があります。
      <a href={href} target="_blank" rel="noopener noreferrer">
        元のページで見る
      </a>
    </p>
  );
}
