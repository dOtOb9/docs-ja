import type {ReactNode} from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';

type Props = {notebook: string; source: string};

export default function PageLinks({notebook, source}: Props): ReactNode {
  const file = `${notebook}.ipynb`;
  return (
    <div className="pageLinks">
      <a href={useBaseUrl(`/geopandas/notebooks/${file}`)} download={file}>
        この章のノートブック（.ipynb）
      </a>
      <a href={useBaseUrl('/geopandas/notebooks/geopandas_ja.zip')} download>
        全章まとめて（.zip）
      </a>
      <a href={source} target="_blank" rel="noopener noreferrer">
        原文（英語）
      </a>
    </div>
  );
}
