'use client';
import { motion } from 'motion/react';

// Generic reference-architecture line drawing: entry, route, model, tools, store, eval gate, human gate.
export default function ArchArt({ width = '100%', height = 220 }: { width?: string | number; height?: number }) {
  const s = { fill: 'none', stroke: '#5ee7ff', strokeWidth: 1.4, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const, initial: { pathLength: 0, opacity: 0 }, animate: { pathLength: 1, opacity: 0.9 } };
  const draw = (d: number) => ({ transition: { duration: 1.1, delay: d, ease: 'easeOut' as const } });
  const boxes: [number, number, string][] = [[40, 70, 'ENTRY'], [200, 70, 'ROUTE'], [360, 70, 'MODEL'], [520, 40, 'TOOLS / MCP'], [520, 110, 'RAG STORE'], [690, 70, 'EVAL GATE'], [810, 70, 'HUMAN']];
  return (
    <svg viewBox="0 0 900 240" width={width} height={height} aria-label="Reference architecture blueprint">
      {boxes.map(([x, y, t], i) => (
        <g key={t}>
          <motion.rect {...s} {...draw(0.1 + i * 0.15)} x={x} y={y} width={t === 'HUMAN' ? 60 : 110} height={44} rx={6} />
          <text x={x + (t === 'HUMAN' ? 30 : 55)} y={y + 27} textAnchor="middle" fontFamily="var(--mono)" fontSize="11" fill="rgba(207,233,255,.85)">{t}</text>
        </g>
      ))}
      {[[150, 92, 200, 92], [310, 92, 360, 92], [470, 92, 520, 62], [470, 92, 520, 132], [630, 62, 690, 92], [630, 132, 690, 92], [800, 92, 810, 92]].map(([a, b, c, d], i) => (
        <motion.path key={i} {...s} {...draw(0.9 + i * 0.12)} d={`M${a} ${b} L${c} ${d}`} opacity={0.7} />
      ))}
      <motion.path {...s} {...draw(2.0)} d="M745 114 C745 190 120 190 95 114" strokeDasharray="4 5" opacity={0.5} />
      <g fontFamily="var(--mono)" fontSize="10" fill="rgba(207,233,255,.55)">
        <text x="40" y="228">CCAR-P · SEVEN DOMAINS · TEN PRODUCTION SCENARIOS · INPUT → PROCESSING → OUTPUT → FEEDBACK</text>
        <text x="420" y="30">63 ITEMS · 120 MIN · 720 TO PASS</text>
        <text x="330" y="176">FEEDBACK LOOP</text>
      </g>
    </svg>
  );
}
