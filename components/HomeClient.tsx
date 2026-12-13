'use client';
import Link from 'next/link';
import { motion } from 'motion/react';
import { useGame, rankOf } from '@/lib/store';
import { useHydrated } from '@/lib/useHydrated';
import { DOMAINS } from '@/content/domains';
import { priorityList, readiness, domainMastery, type IdxRow } from '@/lib/plan';
import ArchArt from './ArchArt';
import { sfx } from '@/lib/sfx';

export default function HomeClient({ idx, reviewIds }: { idx: IdxRow[]; reviewIds: string[] }) {
  const h = useHydrated();
  const g = useGame();
  const r = rankOf(g.xp);
  const plan = h ? priorityList(idx, g.progress) : [];
  const ready = h ? readiness(g.items) : { scaled: 0, acc: 0, covered: 0 };
  const dm = h ? domainMastery(idx, g.progress) : {};
  const due = h ? g.dueIds(reviewIds).length : 0;
  const daysLeft = h ? Math.max(0, Math.ceil((Date.parse(g.examDate) - Date.now()) / 86400000)) : 0;
  const next = plan[0];

  return (
    <div>
      <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="panel corners" style={{ padding: '26px 28px', overflow: 'hidden' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', gap: 20, flexWrap: 'wrap', alignItems: 'flex-start' }}>
          <div style={{ maxWidth: 560 }}>
            <div className="kicker">ARCHITECT STUDIO · 架构师工作室</div>
            <h1 style={{ fontSize: 40, margin: '8px 0 6px', lineHeight: 1.1 }}>Architect the production system.<br /><span className="cyan">Pass CCAR-P.</span></h1>
            <p className="dim" style={{ fontSize: 16, lineHeight: 1.7 }}>
              Every mission is one exam objective, taught from the ground up in plain language, inside ten production scenarios across industries (support, research, extraction, policy, CI/CD, gateways, finance, clinical, operations). Listen to the briefing, read the deep dive, recall, then fight real-difficulty scenarios.
            </p>
            <p className="zh" style={{ lineHeight: 1.7 }}>每个任务对应一个考试目标：从原理讲起，用大白话，全部放在十个跨行业的生产场景里。先听简报，再读深入讲解，然后回忆，最后做真实难度的场景题。</p>
          </div>
          <div style={{ display: 'grid', gap: 10, minWidth: 260 }}>
            <Stat label="Rank · 军衔" value={h ? r.name : '…'} sub={h ? `${g.xp} XP · ${r.next ? `${r.next.xp - g.xp} to ${r.next.name}` : 'max'}` : ''} />
            <Stat label="Exam in · 距考试" value={h ? `${daysLeft} days` : '…'} sub={
              h ? <input type="date" value={g.examDate} onChange={(e) => g.set({ examDate: e.target.value })} className="mono" style={{ background: 'transparent', color: 'var(--dim)', border: '1px solid var(--line-2)', borderRadius: 6, padding: '2px 6px' }} /> : ''} />
            <Stat label="Readiness estimate · 准备度估计" value={h && ready.covered ? `${ready.scaled}` : '—'} sub={h ? (ready.covered ? `${Math.round(ready.acc * 100)}% weighted · pass line 720 (rough)` : 'Answer items to start the estimate') : ''} color={ready.scaled >= 720 ? 'var(--green)' : 'var(--amber)'} />
          </div>
        </div>
        <ArchArt height={200} />
      </motion.div>

      <div className="grid g2" style={{ marginTop: 16 }}>
        <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} className="panel corners" style={{ borderColor: 'rgba(167,139,250,.5)' }}>
          <div className="kicker" style={{ color: '#c4b5fd' }}>HOW TO LEARN HERE · 学习路线</div>
          <p className="dim" style={{ fontSize: 14.5, lineHeight: 1.6, margin: '6px 0 10px' }}>Understand first, then speed. Every idea is a five-step chain: what you see, what is really happening, why it matters, the rule, and the trap. · 先理解，再求快。每个知识点都是五步推理链：看到什么、实际发生什么、为什么重要、规则、陷阱。</p>
          {[
            ['/web/', '1', 'Knowledge Web', '知识网络', 'See how the ideas connect. Start at the 5 solving steps in the center.', '看知识点如何相连，从中心的 5 个解题步骤开始。'],
            ['/concept/P1/', '2', 'Reasoning chains', '推理链', 'Listen to a chain, then rebuild it yourself. Analogies come from DoD FM and audit.', '听一条推理链，再自己重建它。类比来自国防财务与审计。'],
            ['/map/', '3', 'Missions', '任务', 'Deep dive per exam objective, then real-difficulty scenario combat.', '按考试目标深入讲解，再做真实难度的场景题。'],
            ['/detective/', '4', 'Evidence Detective', '证据侦探', 'Train your top miss: find the clue that explains the numbers.', '练你最常错的一点：找出能解释数字的线索。'],
            ['/arcade/', '5', 'Triage Arcade', '分诊街机', 'Classify under time pressure until it is automatic.', '在时间压力下分类，直到变成本能。'],
            ['/mock/', '6', 'Mock exam', '模拟考', '63 items, 120 minutes, blueprint weights.', '63 题、120 分钟、按大纲权重。'],
          ].map(([href, n, en, zh, d, dz]) => (
            <Link key={href} href={href} className="linkrow" style={{ marginTop: 6 }} onClick={() => sfx.select()}>
              <span className="mono cyan" style={{ fontSize: 18, width: 22 }}>{n}</span>
              <span style={{ flex: 1 }}><b>{en}</b> <span className="zh" style={{ fontSize: 13 }}>{zh}</span><br /><span className="dim" style={{ fontSize: 13.5 }}>{d}</span> <span className="zh" style={{ fontSize: 12.5 }}>{dz}</span></span>
              <span className="cyan">→</span>
            </Link>
          ))}
        </motion.div>
        <motion.div initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.08 }} className="panel corners" style={{ borderColor: 'rgba(255,181,71,.5)' }}>
          <div className="kicker amber">FIVE ELIMINATION FILTERS · 五个排除过滤器</div>
          <p className="dim" style={{ fontSize: 14.5, lineHeight: 1.6, margin: '6px 0 10px' }}>Most wrong options fail one of these. Name the filter when you cross an option out. · 大多数错误选项都会在这五个过滤器之一上失败，排除时说出是哪一个。</p>
          {[
            ['/dex/', 'F1', 'Wrong risk: it fixes a real problem, but not the one the stem names.', '风险不对：解决了真实问题，但不是题干点名的那个。', 'Dex'],
            ['/dex/', 'F2', 'Instruction instead of structure: a prompt line where enforcement is needed.', '用指令代替结构：需要强制执行时却写 prompt。', 'Dex'],
            ['/dex/', 'F3', 'Detective instead of preventive: logging when a gate is available.', '检测而非预防：能设关卡时却选日志。', 'Dex'],
            ['/dex/', 'F4', 'Heavier than needed: bigger model, agent, MCP or multi-agent with no driving need.', '方案过重：没有需求驱动却用更大的模型、agent 或 MCP。', 'Dex'],
            ['/dex/', 'F5', 'Convenience over governance: speed or habit beating compliance or approval.', '便利压过治理：速度或习惯压过合规或审批。', 'Dex'],
          ].map(([href, id, en, zh, cta]) => (
            <Link key={id} href={href} className="linkrow" style={{ marginTop: 6 }} onClick={() => sfx.select()}>
              <span className="chip weak" style={{ minWidth: 40, justifyContent: 'center' }}>{id}</span>
              <span style={{ flex: 1, fontSize: 14.5 }}>{en}<br /><span className="zh" style={{ fontSize: 13 }}>{zh}</span></span>
              <span className="amber mono" style={{ fontSize: 12 }}>{cta} →</span>
            </Link>
          ))}
        </motion.div>
      </div>

      <div className="grid g3" style={{ marginTop: 16 }}>
        <motion.div whileHover={{ y: -3 }} className="panel" style={{ borderColor: 'var(--cyan)' }}>
          <div className="kicker">NEXT MISSION · 下一个任务 (weight × gap)</div>
          {next ? (
            <>
              <h3 style={{ margin: '8px 0 4px' }}><span className="cyan mono">{next.id}</span> {next.title}</h3>
              <div className="zh">{next.zh}</div>
              <div className="dim mono" style={{ fontSize: 12, margin: '8px 0 14px' }}>{DOMAINS.find((d) => d.id === next.domain)?.zone} · mastery {next.mastery}% · {next.level}</div>
              <Link href={`/mission/${next.id}/`} className="btn primary" onClick={() => sfx.select()}>Launch mission →</Link>
            </>
          ) : <p className="dim">Loading…</p>}
        </motion.div>
        <motion.div whileHover={{ y: -3 }} className="panel">
          <div className="kicker">DAILY ORDERS · 今日复习</div>
          <div style={{ fontSize: 44, fontWeight: 900, margin: '6px 0' }} className={due ? 'amber' : 'green'}>{due}</div>
          <p className="dim" style={{ marginTop: 0 }}>items and cards due by the spaced-repetition scheduler (FSRS). Clearing them keeps your streak.</p>
          <Link href="/review/" className="btn" onClick={() => sfx.select()}>{due ? 'Clear orders →' : 'Open review →'}</Link>
        </motion.div>
        <motion.div whileHover={{ y: -3 }} className="panel">
          <div className="kicker">INCIDENT COMMANDER · 事故指挥</div>
          <p className="dim">Live drills. Traces, metrics, and logs arrive in stages. You triage, mitigate, roll back. Redesigning mid-incident costs points.</p>
          <Link href="/incident/" className="btn warn" onClick={() => sfx.alarm()}>Take the pager →</Link>
        </motion.div>
      </div>

      <div className="panel" style={{ marginTop: 16 }}>
        <div className="kicker" style={{ marginBottom: 12 }}>BATTLE PLAN · 学习计划 (ranked by weight × gap)</div>
        <div className="grid g2" style={{ gap: 10 }}>
          {plan.slice(0, 8).map((o, i) => (
            <Link key={o.id} href={`/mission/${o.id}/`} onClick={() => sfx.click()}
              style={{ display: 'flex', gap: 12, alignItems: 'center', padding: '10px 12px', borderRadius: 12, border: '1px solid var(--line)', background: 'rgba(3,11,24,.45)', color: 'inherit' }}>
              <span className="mono" style={{ width: 22, color: i < 3 ? 'var(--amber)' : 'var(--dimmer)' }}>{i + 1}</span>
              <span className="mono cyan" style={{ width: 44 }}>{o.id}</span>
              <span style={{ flex: 1 }}>{o.title}<div className="zh" style={{ fontSize: 13 }}>{o.zh}</div></span>
              <span className={`chip ${o.level}`}>{o.level}</span>
              <span style={{ width: 70 }}><div className="bar"><i style={{ width: `${o.mastery}%` }} /></div></span>
            </Link>
          ))}
        </div>
      </div>

      <div className="panel" style={{ marginTop: 16 }}>
        <div className="kicker" style={{ marginBottom: 12 }}>DOMAIN MASTERY · 领域掌握度</div>
        <div className="grid g4">
          {DOMAINS.map((d) => (
            <Link key={d.id} href={`/map/#${d.id}`} style={{ color: 'inherit' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}><b>{d.id}</b><span className="mono dim">{d.weight}%</span></div>
              <div className="dim" style={{ fontSize: 13, minHeight: 36 }}>{d.title}</div>
              <div className={`bar ${(dm[d.id] ?? 0) >= 70 ? 'green' : 'amber'}`}><i style={{ width: `${dm[d.id] ?? 0}%` }} /></div>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}

function Stat({ label, value, sub, color }: { label: string; value: React.ReactNode; sub?: React.ReactNode; color?: string }) {
  return (
    <div style={{ padding: '10px 14px', borderRadius: 12, border: '1px solid var(--line-2)', background: 'rgba(3,11,24,.55)' }}>
      <div className="mono dimmer" style={{ fontSize: 11 }}>{label}</div>
      <div style={{ fontSize: 22, fontWeight: 800, color }}>{value}</div>
      {sub && <div className="mono dim" style={{ fontSize: 11.5 }}>{sub}</div>}
    </div>
  );
}
