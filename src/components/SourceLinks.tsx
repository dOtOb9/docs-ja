import type {ReactNode} from 'react';

type Props = {source: string; ja?: string};

export default function SourceLinks({source, ja}: Props): ReactNode {
  return (
    <div className="pageLinks">
      <a href={source} target="_blank" rel="noopener noreferrer">
        原文（英語）
      </a>
      {ja && (
        <a href={ja} target="_blank" rel="noopener noreferrer">
          公式日本語訳
        </a>
      )}
    </div>
  );
}
