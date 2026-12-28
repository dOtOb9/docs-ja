import type { ComponentProps } from 'react';
import CodeBlock from '@theme-original/CodeBlock';

const PROMPT = /\s*title="((In|Out) ?\[[^\]]*\])"/;

/** 題名が In [n] / Out[n] のコードは、ノートブックのセルとして番号を左に置く */
export default function CodeBlockWrapper(props: ComponentProps<typeof CodeBlock>) {
  const m = props.metastring?.match(PROMPT);
  if (!m) return <CodeBlock {...props} />;
  return (
    <div className={`cell cell${m[2]}`}>
      <span className="cellPrompt">{m[1]}</span>
      <CodeBlock {...props} metastring={props.metastring!.replace(PROMPT, '')} />
    </div>
  );
}
