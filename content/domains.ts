import type { Domain, Misconception } from '@/lib/types';

// Blueprint weights from the CCAR-P Exam Guide v1.0, Section 6. 38 objectives across 7 domains.
export const DOMAINS: Domain[] = [
  {
    id: 'D1', title: 'Solution Design & Architecture', zh: '方案设计与架构',
    weight: 17, priority: 'High', zone: 'Design Studio 1 · Draft Table',
    blurb: 'Turn a business problem into an architecture: decompose, pick the lightest pattern, orchestrate, tie it to value.',
    objectives: ['D1.1', 'D1.2', 'D1.3', 'D1.4', 'D1.5', 'D1.6'], pos: { x: 130, y: 300 },
  },
  {
    id: 'D2', title: 'Claude Models, Prompting & Context Engineering', zh: 'Claude 模型、提示词与上下文工程',
    weight: 13, priority: 'Medium', zone: 'Prompt Lab 2 · Context Bench',
    blurb: 'Pick the smallest model that clears the bar, write prompts that hold, and spend tokens on purpose.',
    objectives: ['D2.1', 'D2.2', 'D2.3', 'D2.4', 'D2.5'], pos: { x: 290, y: 150 },
  },
  {
    id: 'D3', title: 'Integration', zh: '集成',
    weight: 19, priority: 'High', zone: 'Integration Hub 3 · Patch Panel',
    blurb: 'Tools, identity, retrieval, protocols, observability: connect Claude to the enterprise without opening a hole.',
    objectives: ['D3.1', 'D3.2', 'D3.3', 'D3.4', 'D3.5', 'D3.6', 'D3.7', 'D3.8'], pos: { x: 500, y: 300 },
  },
  {
    id: 'D4', title: 'Evaluation, Testing & Optimization', zh: '评测、测试与优化',
    weight: 16, priority: 'High', zone: 'Test Range 4 · Proving Ground',
    blurb: 'Define metrics, build eval sets, run A/B, diagnose by elimination, and model cost at production volume.',
    objectives: ['D4.1', 'D4.2', 'D4.3', 'D4.4', 'D4.5', 'D4.6'], pos: { x: 700, y: 150 },
  },
  {
    id: 'D5', title: 'Governance, Safety & Risk Management', zh: '治理、安全与风险管理',
    weight: 14, priority: 'High', zone: 'Governance Tower 5 · Control Room',
    blurb: 'Put guardrails where the harm happens, route humans by stakes, and turn every obligation into evidence.',
    objectives: ['D5.1', 'D5.2', 'D5.3', 'D5.4', 'D5.5'], pos: { x: 860, y: 300 },
  },
  {
    id: 'D6', title: 'Stakeholder Communication & Lifecycle Management', zh: '干系人沟通与生命周期管理',
    weight: 14, priority: 'Medium', zone: 'Client Room 6 · Briefing Table',
    blurb: 'Discover before you design, state the trade-off and its reversal cost, document for the reader, sustain after launch.',
    objectives: ['D6.1', 'D6.2', 'D6.3', 'D6.4', 'D6.5'], pos: { x: 640, y: 470 },
  },
  {
    id: 'D7', title: 'Developer Productivity & Operational Enablement', zh: '开发者效率与运营赋能',
    weight: 7, priority: 'Medium', zone: 'Team Workshop 7 · Handoff Bay',
    blurb: 'Configure shared tooling for teams, improve developer workflow, and debug operations by reading the givens.',
    objectives: ['D7.1', 'D7.2', 'D7.3'], pos: { x: 330, y: 470 },
  },
];

export const DOMAIN_ORDER: string[] = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7'];

// 63 items, blueprint-weighted: 17, 13, 19, 16, 14, 14, 7 percent.
export const MOCK_BLUEPRINT: Record<string, number> = { D1: 11, D2: 8, D3: 12, D4: 10, D5: 9, D6: 9, D7: 4 };

// The traps exam distractors are built from. F1-F5 are the five elimination filters of the decision-chain drill.
// M6-M12 are patterns from the drill's answer sheet. Each is a "monster" in the Dex.
export const MISCONCEPTIONS: Misconception[] = [
  { id: 'M1', name: 'Wrong Risk', zh: '风险不对', lure: 'It fixes a real problem, so it must be the answer.', truth: 'Underline the exact risk the stem names. An option that fixes a different real problem is still wrong.', seen: ['D1.1', 'D3.1', 'D4.4'] },
  { id: 'M2', name: 'Instruction, Not Structure', zh: '用指令代替结构', lure: 'Add a prompt line, a CLAUDE.md rule or a Skill.', truth: 'Where enforcement is needed, build structure: tool-layer scope, a gate, a validator. Text is a request, not a control.', seen: ['D2.2', 'D3.2', 'D5.1'] },
  { id: 'M3', name: 'Detective, Not Preventive', zh: '检测而非预防', lure: 'Add logging, monitoring or a trace ID.', truth: 'When a gate is available, prevent. Logs tell you later; a gate stops the wrong output now.', seen: ['D1.4', 'D3.4', 'D5.1'] },
  { id: 'M4', name: 'Heavier Than Needed', zh: '方案过重', lure: 'A bigger model, an agent, MCP, multi-agent or chain-of-thought.', truth: 'Pick the lightest option that removes the root cause. Heavier needs a driving requirement.', seen: ['D1.3', 'D2.1', 'D3.7'] },
  { id: 'M5', name: 'Convenience Over Governance', zh: '便利压过治理', lure: 'We already have the licenses, the habit, the speed.', truth: 'Governance eliminates before convenience. The route is a prerequisite; the control, owner and evidence are the proof.', seen: ['D5.4', 'D6.2'] },
  { id: 'M6', name: 'Propose Before Discovery', zh: '没调研就提方案', lure: 'The sponsor is engaged, so propose the architecture now.', truth: 'When requirements are not finished, keep asking the right discovery bucket. Do not record a casual remark as a confirmed requirement.', seen: ['D6.1', 'D1.1'] },
  { id: 'M7', name: 'Claude Does Every Step', zh: '所有步骤都交给 Claude', lure: 'Claude can attempt every step, so assign them all.', truth: 'Ask of each step: is it a rule or a fact, what are the stakes, is it language? Rules go to a rules engine, authority to a human.', seen: ['D1.5'] },
  { id: 'M8', name: 'Flexibility Over Audit', zh: '灵活性压过审计', lure: 'An autonomous agent is more flexible.', truth: 'Known paths plus an audit requirement means a workflow, whatever anyone says about flexibility.', seen: ['D1.3'] },
  { id: 'M9', name: 'Fix the Index', zh: '去修索引', lure: 'Refresh the index faster or upgrade the embeddings.', truth: 'Status, inventory, balance or queue data fails in retrieval by design. Use a tool call to the system of record.', seen: ['D3.5', 'D3.6'] },
  { id: 'M10', name: 'The Average', zh: '用平均值', lure: 'Multiply the average cost by the volume.', truth: 'Average in a cost or latency stem is almost always the trap. Model the token distribution, cache writes and reads, and the tail.', seen: ['D4.5', 'D1.6'] },
  { id: 'M11', name: 'Overall Better', zh: '总体更好', lure: 'The variant is better overall, so ship it.', truth: 'Overall better with a worse segment means do not ship that segment. Preventive beats monitor-after.', seen: ['D4.3'] },
  { id: 'M12', name: 'Confidence Sets the Route', zh: '用置信度决定路由', lure: 'Route to humans by model confidence.', truth: 'Stakes come from reversibility and cost; confidence only sets how many. Check both before routing.', seen: ['D5.3', 'D4.2'] },
];
