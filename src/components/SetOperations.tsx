import {useId, type ReactNode} from 'react';

// 2つの長方形 A（左上）と B（右下）で、overlay の how ごとに残る部分を示す
const A = {x: 10, y: 8, width: 62, height: 46};
const B = {x: 46, y: 30, width: 62, height: 46};

const OPS: {name: string; a?: boolean; b?: boolean; both?: boolean}[] = [
  {name: 'intersection', both: true},
  {name: 'union', a: true, b: true, both: true},
  {name: 'symmetric_difference', a: true, b: true},
  {name: 'difference', a: true},
  {name: 'identity', a: true, both: true},
];

function Operation({name, a, b, both}: (typeof OPS)[number]): ReactNode {
  const id = useId();
  return (
    <figure>
      <svg viewBox="0 0 120 84" role="img" aria-label={name}>
        <defs>
          <clipPath id={`${id}c`}>
            <rect {...A} />
          </clipPath>
          <mask id={`${id}a`}>
            <rect width="120" height="84" fill="#fff" />
            <rect {...B} fill="#000" />
          </mask>
          <mask id={`${id}b`}>
            <rect width="120" height="84" fill="#fff" />
            <rect {...A} fill="#000" />
          </mask>
        </defs>
        {a && <rect className="onlyA" {...A} mask={`url(#${id}a)`} />}
        {b && <rect className="onlyB" {...B} mask={`url(#${id}b)`} />}
        {both && <rect className="both" {...B} clipPath={`url(#${id}c)`} />}
        <rect className="outline" {...A} />
        <rect className="outline" {...B} />
      </svg>
      <figcaption>{name}</figcaption>
    </figure>
  );
}

export default function SetOperations(): ReactNode {
  return (
    <div className="setOperations">
      {OPS.map((op) => (
        <Operation key={op.name} {...op} />
      ))}
    </div>
  );
}
