import type {ReactNode} from 'react';
import useBrokenLinks from '@docusaurus/useBrokenLinks';

/** 見出し以外のリンク先。リンク切れ検査にも登録する */
export default function Anchor({id, children}: {id: string; children?: ReactNode}): ReactNode {
  useBrokenLinks().collectAnchor(id);
  return <span id={id}>{children}</span>;
}
