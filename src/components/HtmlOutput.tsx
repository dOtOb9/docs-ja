import type {ReactNode} from 'react';

/** ノートブックのセルがHTMLで返した出力（Styler など） */
export default function HtmlOutput({title, html}: {title: string; html: string}): ReactNode {
  return (
    <div className="cell cellOut">
      <span className="cellPrompt">{title}</span>
      <div className="htmlOutput" dangerouslySetInnerHTML={{__html: html}} />
    </div>
  );
}
