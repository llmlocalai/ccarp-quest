import json, os
R = os.path.join(os.path.dirname(__file__), '..', '..')
def dump(p, d):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

G = [
 ('non-determinism', 'The same input can produce different outputs. Test it with an eval set, not one run.', '同样的输入可能得到不同的输出。用评测集检验，而不是只跑一次。'),
 ('knowledge boundary', 'Claude does not know your private or recent data. Retrieve it and supply it.', 'Claude 不了解你的私有或最新数据。需要检索并提供给它。'),
 ('working memory', 'The context window is the limited space the model reads from. Choose what goes in.', '上下文窗口是模型读取的有限空间。要选择放什么进去。'),
 ('steerability', 'Claude follows instructions well, but a confident answer is not a correct answer. Verify it.', 'Claude 很会遵循指令，但自信不等于正确，需要验证。'),
 ('least privilege', 'Give an agent only the tools and access its role needs. Remove the rest.', '只给 agent 其角色需要的工具和权限，其余移除。'),
 ('capability bloat', 'An agent configured with tools or powers its role never uses.', 'agent 配置了其角色用不到的工具或权力。'),
 ('RAG', 'Retrieval-augmented generation: fetch relevant data, then give it to the model with the question.', '检索增强生成：先取相关数据，再连同问题交给模型。'),
 ('chunking', 'Splitting documents into pieces for indexing. Chunk size and boundaries affect retrieval quality.', '把文档切成块来建索引。块的大小和边界影响检索质量。'),
 ('MCP', 'Model Context Protocol: a standard way to connect Claude to tools and data sources.', '模型上下文协议：把 Claude 连接到工具和数据源的标准方式。'),
 ('eval set', 'A fixed set of cases with expected outcomes, used to compare versions of a system.', '一组带预期结果的固定用例，用来比较系统的不同版本。'),
 ('A/B test', 'Run two versions on live traffic and compare outcomes on the agreed metric.', '在真实流量上运行两个版本，按约定指标比较结果。'),
 ('shadow mode', 'Run a new version on live traffic without showing its output to users.', '让新版本处理真实流量，但不把输出展示给用户。'),
 ('prompt caching', 'Reuse a stable prompt prefix across requests to cut cost and latency.', '跨请求复用稳定的 prompt 前缀，降低成本和延迟。'),
 ('cache-hit rate', 'The share of requests that reuse the cached prefix.', '复用缓存前缀的请求占比。'),
 ('p95 latency', 'The latency that 95 percent of requests beat. It shows tail behavior that the average hides.', '95% 请求快于它的延迟。它显示被平均值掩盖的长尾。'),
 ('guardrail', 'A control that limits what a system can do or say. Preventive guardrails beat detective ones.', '限制系统能做或能说什么的控制。预防性控制优于事后检测。'),
 ('preventive control', 'A control that stops a bad action before it happens, such as removing a tool.', '在坏事发生前阻止它的控制，例如移除工具。'),
 ('detective control', 'A control that finds a bad action after it happens, such as a log.', '在坏事发生后发现它的控制，例如日志。'),
 ('human in the loop', 'A person reviews or approves high-risk actions before they take effect.', '高风险动作生效前由人审核或批准。'),
 ('prompt injection', 'Untrusted content that tries to steer the model by hiding instructions in data.', '不可信内容把指令藏在数据里，试图操控模型。'),
 ('hallucination', 'A fluent answer that is not supported by the source or the facts.', '流畅但没有来源或事实支撑的回答。'),
 ('fairness', 'Checking that outcomes do not differ unjustly across groups.', '检查结果在不同群体间没有不公正的差异。'),
 ('transparency', 'Telling users when AI is involved and how a result was produced.', '告知用户何时涉及 AI 以及结果如何产生。'),
 ('SLA', 'Service level agreement: the agreed targets for availability, latency or quality.', '服务水平协议：对可用性、延迟或质量的约定目标。'),
 ('feedback loop', 'A path that carries user and reviewer signals back into improving the system.', '把用户和评审者的信号带回系统改进的通路。'),
 ('discovery', 'The early stage of finding the real business problem, constraints and success measure.', '早期阶段，找出真正的业务问题、约束和成功度量。'),
 ('acceptance criteria', 'The measurable bar a solution must clear before it ships.', '方案上线前必须达到的可度量标准。'),
 ('orchestrator', 'The component that plans and routes work across steps or subagents.', '在各步骤或子 agent 之间规划并分派工作的组件。'),
 ('subagent', 'A narrower agent that an orchestrator delegates a task to.', '编排器把任务委派给的更窄的 agent。'),
 ('progressive architecture', 'Start with the lightest pattern that works and add complexity only when evidence demands it.', '从可行的最轻模式开始，仅在证据要求时增加复杂度。'),
 ('model tier', 'The size class of model chosen for a request. Pick the smallest that clears the bar.', '为请求选择的模型规格。选能达标的最小规格。'),
 ('system prompt', 'Instructions in the system field that set role and rules. It is guidance, not enforcement.', '系统字段中设定角色和规则的指令。它是指导，不是强制。'),
 ('CLAUDE.md', 'A repo file with project guidance for Claude Code, inserted into messages. It is not enforced.', '仓库中给 Claude Code 的项目指引文件，插入到消息里，不强制。'),
 ('Skill', 'A packaged set of instructions Claude can load for a kind of task.', '可供 Claude 加载、针对某类任务的打包指令集。'),
 ('plugin', 'A distribution unit with group targeting and version-controlled updates.', '支持群组分发和版本化更新的分发单元。'),
 ('champion', 'A person in each department who migrates a real workflow first and supports peers.', '每个部门里率先迁移真实工作流并支持同事的人。'),
 ('runbook', 'A table of symptom, likely cause and first action for usual failures.', '常见故障的症状、可能原因和首要动作表。'),
 ('escalation path', 'Who owns what, and when a problem leaves the team.', '谁负责什么，以及问题何时交出团队。'),
 ('observability', 'Logging request, response, context and outcome with one trace ID.', '用同一追踪 ID 记录请求、响应、上下文和结果。'),
 ('data residency', 'Rules about where data may be stored and processed.', '关于数据可存放和处理位置的规则。'),
 ('audit trail', 'A record that shows who did what and when, kept for compliance.', '记录谁在何时做了什么，用于合规。'),
]
dump('content/glossary.json', [{'t': t, 'en': e, 'zh': z} for t, e, z in G])

def deck(i, title, zh, intro, introz, concepts, bins, cards):
    return {'id': i, 'title': title, 'zh': zh, 'intro': intro, 'introZh': introz, 'concepts': concepts,
            'bins': [{'id': b[0], 'label': b[1], 'zh': b[2]} for b in bins],
            'cards': [{'t': c[0], 'bin': c[1], 'why': c[2], 'whyZh': c[3]} for c in cards]}
arc = [
 deck('control-sorter', 'Control Sorter', '控制分类器', 'Each card is a control. Decide whether it prevents, detects, or is not a control at all.', '每张卡片是一项控制。判断它是预防、检测，还是根本不算控制。', ['D5.1.a', 'D3.1.a'],
  [('prevent', 'Preventive', '预防'), ('detect', 'Detective', '检测'), ('guidance', 'Guidance only', '仅指导')],
  [('Remove the refund tool from a support agent', 'prevent', 'The power no longer exists.', '这项能力已不存在。'),
   ('Log every refund call', 'detect', 'It finds misuse after the fact.', '它在事后发现滥用。'),
   ('A rule in CLAUDE.md saying never touch production', 'guidance', 'CLAUDE.md is not enforced.', 'CLAUDE.md 不强制。'),
   ('A system prompt line saying do not reveal secrets', 'guidance', 'The system prompt is guidance, not enforcement.', '系统提示是指导，不是强制。'),
   ('Scoped credentials that cannot write to billing', 'prevent', 'The access is not granted.', '权限没有授予。'),
   ('A weekly review of agent actions', 'detect', 'It finds problems after they happen.', '它在问题发生后发现。'),
   ('Human approval before payments above a limit', 'prevent', 'The action cannot proceed without approval.', '没有批准动作无法继续。'),
   ('An alert when error rate doubles', 'detect', 'It reports a problem that already exists.', '它报告已存在的问题。'),
   ('A permission setting that denies file deletes', 'prevent', 'The platform blocks the action.', '平台阻止该动作。'),
   ('A reminder email to follow the checklist', 'guidance', 'Nothing enforces it.', '没有任何机制强制。')]),
 deck('symptom-router', 'Symptom Router', '症状分流器', 'Each card is a production symptom. Send it to the first action in the runbook.', '每张卡片是一个生产症状。把它送到运行手册里的首要动作。', ['D7.3.a', 'D4.4.a'],
  [('eval', 'Rerun eval, check drift', '重跑评测，查漂移'), ('trace', 'Trace slowest link', '追踪最慢环节'), ('auth', 'Check auth and rate limits', '查授权与限流'), ('cost', 'Check tier and cache hits', '查档位与缓存命中')],
  [('Quality declining, no code change', 'eval', 'Check what changed in model, prompt or corpus.', '检查模型、prompt 或语料有何变化。'),
   ('Latency spiking this week', 'trace', 'Trace tokens, slowest tool and cache.', '追踪 token、最慢工具和缓存。'),
   ('A tool fails about one call in ten', 'auth', 'Check auth, rate limits, trace one call.', '查授权、限流，追踪一次调用。'),
   ('Cost doubled with flat volume', 'cost', 'Check per-request tier and cache-hit rate.', '查每请求档位和缓存命中率。'),
   ('Answers got worse after corpus grew', 'eval', 'Rerun the eval set and check retrieval drift.', '重跑评测集并查检索漂移。'),
   ('p95 latency doubled, average stable', 'trace', 'The tail needs a trace.', '长尾需要追踪。'),
   ('Cache-hit rate dropped after a template edit', 'cost', 'The stable prefix may be broken.', '稳定前缀可能被破坏。'),
   ('Intermittent 429 from one tool', 'auth', 'Rate limit is the first suspect.', '首先怀疑限流。')]),
 deck('rollout-sorter', 'Distribution Sorter', '分发分类器', 'Each card is a sharing need. Choose the Skill distribution method.', '每张卡片是一个共享需求。选择 Skill 分发方式。', ['D7.1.a'],
  [('api', 'API Skill', 'API Skill'), ('proj', 'Project Skill', '项目 Skill'), ('plug', 'Plugin', '插件'), ('org', 'Org Skill', '组织级 Skill')],
  [('A partner product calls it from a backend with a pinned version', 'api', 'A program is the caller.', '调用方是程序。'),
   ('A team coding convention inside its repos', 'proj', 'Repo asset; git gives rollback.', '仓库资产，git 提供回滚。'),
   ('Company-wide procedure that needs versions and fast rollback', 'plug', 'Versioning decides, not audience size.', '由版本需求决定，而非受众规模。'),
   ('Everyone needs it and no rollback is needed', 'org', 'Weakest rollback, so only when it is fine.', '回滚最弱，只在可接受时使用。'),
   ('Engineers need a test-writing convention in .claude/skills', 'proj', 'A coding asset in a repo.', '仓库里的编码资产。'),
   ('A department group needs install preference and version control', 'plug', 'Group targeting and versions.', '群组分发和版本控制。')]),
]
dump('content/arcade.json', arc)

def inc(i, title, dom, objs, brief, stages, debrief, reg, mon):
    return {'id': i, 'title': title, 'domain': dom, 'objectives': objs, 'brief': brief, 'stages': stages, 'debrief': debrief, 'regressionEvals': reg, 'monitors': mon}
def ch(t, tag, pts, fb): return {'t': t, 'tag': tag, 'pts': pts, 'fb': fb}
dump('content/incidents/INC-01.json', inc('INC-01', 'Costs doubled with flat volume', 'D4', ['D4.5', 'D4.6', 'D7.3'],
 'Illustrative scenario. You are the architect for a claims assistant (S8). Finance reports that monthly spend doubled. **Run the incident.**',
 [{'clock': 'T+00:00', 'reveal': [{'kind': 'metric', 'title': 'Spend', 'lines': ['monthly spend: 2.0x', 'request volume: flat', 'deployments: none']}], 'prompt': 'What do you check first?',
   'choices': [ch('Per-request model tier and cache-hit rate.', 'classify', 10, 'Flat volume and no deploy point to per-request cost.'), ch('Roll back the last deploy.', 'wrong', -5, 'Nothing was deployed.'), ch('Disable caching.', 'wrong', -5, 'It would raise cost.'), ch('Ask for a larger budget.', 'wrong', 0, 'It hides the cause.')]},
  {'clock': 'T+00:10', 'reveal': [{'kind': 'metric', 'title': 'Tier mix', 'lines': ['large tier share: 8% to 61%', 'cache-hit rate: 82% to 31%']}], 'prompt': 'What explains both numbers?',
   'choices': [ch('A routing default changed and a template edit broke the stable prefix.', 'classify', 10, 'Both effects raise cost.'), ch('Users asked harder questions.', 'wrong', -3, 'Not shown by the data.'), ch('The model got slower.', 'wrong', -3, 'Unrelated.'), ch('Traffic doubled.', 'wrong', -5, 'Volume is flat.')]},
  {'clock': 'T+00:25', 'reveal': [{'kind': 'log', 'title': 'Change log', 'lines': ['routing default edited 9 days ago', 'template timestamp moved to the top of the prompt']}], 'prompt': 'What is the fix?',
   'choices': [ch('Restore the tier routing and move the variable text after the stable prefix.', 'mitigate', 10, 'Fixes both causes.'), ch('Move everything to the smallest model.', 'redesign', -3, 'Quality is not measured.'), ch('Cap spend and drop requests.', 'wrong', -5, 'Hurts users.'), ch('Wait for the next invoice.', 'wrong', -5, 'No.')]},
  {'clock': 'T+00:40', 'reveal': [{'kind': 'page', 'title': 'Follow up', 'lines': ['Prevent a repeat.']}], 'prompt': 'What do you add?',
   'choices': [ch('A budget model alert on tier mix and cache-hit rate, plus a runbook row.', 'learn', 10, 'Detects and teaches the path.'), ch('A note in CLAUDE.md.', 'wrong', -3, 'Not enforced.'), ch('A monthly meeting.', 'wrong', 0, 'Too slow.'), ch('Nothing.', 'wrong', -5, 'It will recur.')]}],
 ['Cost with flat volume points to tier and cache.', 'Read givens as eliminations.', 'Add an alert and a runbook row.'], ['Cost per request stays within budget model', 'Cache-hit rate stays above target'], ['Tier mix', 'Cache-hit rate', 'Cost per request']))
dump('content/incidents/INC-02.json', inc('INC-02', 'Quiet quality decline', 'D4', ['D4.4', 'D4.6', 'D7.3'],
 'Illustrative scenario. A policy assistant (S4) shows green dashboards, but reviewers say answers are getting worse. **Run the incident.**',
 [{'clock': 'T+00:00', 'reveal': [{'kind': 'metric', 'title': 'Dashboards', 'lines': ['uptime 99.9%', 'latency normal', 'no deploys this quarter']}, {'kind': 'chat', 'title': 'Reviewers', 'lines': ['more wrong citations lately']}], 'prompt': 'What is the first action?',
   'choices': [ch('Rerun the eval set and check model, prompt and corpus changes.', 'classify', 10, 'No code change, so check drift.'), ch('Raise the model tier.', 'wrong', -5, 'Cause unknown.'), ch('Roll back.', 'wrong', -5, 'No deploy.'), ch('Add more dashboards.', 'wrong', 0, 'Dashboards are green already.')]},
  {'clock': 'T+00:20', 'reveal': [{'kind': 'metric', 'title': 'Eval', 'lines': ['retrieval hit rate: 91% to 68%', 'corpus size: 3x']}], 'prompt': 'What is the cause?',
   'choices': [ch('Retrieval drift after corpus growth outpaced the index.', 'classify', 10, 'The hit rate fell with corpus growth.'), ch('The model degraded.', 'wrong', -3, 'Eval isolates retrieval.'), ch('Users changed.', 'wrong', -3, 'Not supported.'), ch('Prompt too short.', 'wrong', -3, 'Not shown.')]},
  {'clock': 'T+00:40', 'reveal': [{'kind': 'log', 'title': 'Index', 'lines': ['chunk size unchanged', 'index not rebuilt since launch']}], 'prompt': 'What is the fix?',
   'choices': [ch('Rebuild and tune the index, then rerun the eval to confirm.', 'mitigate', 10, 'Fix the cause and measure.'), ch('Switch to a larger model.', 'redesign', -3, 'Does not fix retrieval.'), ch('Add a disclaimer.', 'wrong', -3, 'Does not fix quality.'), ch('Disable retrieval.', 'wrong', -5, 'Loses grounding.')]},
  {'clock': 'T+01:00', 'reveal': [{'kind': 'page', 'title': 'Follow up', 'lines': ['Runbook has no row for this symptom.']}], 'prompt': 'What do you add?',
   'choices': [ch('A runbook row and a scheduled eval with retrieval hit-rate alert.', 'learn', 10, 'Teaches and detects.'), ch('A weekly email.', 'wrong', 0, 'Weak.'), ch('Nothing.', 'wrong', -5, 'Recurs.'), ch('A bigger index only.', 'wrong', -3, 'No detection.')]}],
 ['No code change means check model, prompt and corpus.', 'Green dashboards do not measure quality.', 'Add a scheduled eval.'], ['Retrieval hit rate on the eval set'], ['Retrieval hit rate', 'Reviewer flags']))
dump('content/incidents/INC-03.json', inc('INC-03', 'The unexplained merge', 'D7', ['D7.2', 'D5.1', 'D4.2'],
 'Illustrative scenario. A developer generated a contract-review orchestrator (S5). Tests are green and review is approved. **Decide on the merge.**',
 [{'clock': 'T+00:00', 'reveal': [{'kind': 'chat', 'title': 'PR thread', 'lines': ['Reviewer: what happens with an empty clause list?', 'Author: not sure, Claude wrote it.']}], 'prompt': 'What do you do?',
   'choices': [ch('Pause the merge until the author can explain it, and add a test.', 'mitigate', 10, 'Human understanding is a checklist dimension.'), ch('Merge since tests passed.', 'wrong', -5, 'Green is not understanding.'), ch('Add a linter.', 'wrong', -3, 'Not the missing control.'), ch('Switch model.', 'wrong', -3, 'Not a model problem.')]},
  {'clock': 'T+00:30', 'reveal': [{'kind': 'trace', 'title': 'Test', 'lines': ['empty list: returns approved with no checks']}], 'prompt': 'What does that show?',
   'choices': [ch('A security and correctness gap that green tests missed.', 'classify', 10, 'The checklist covered what tests did not.'), ch('A style issue.', 'wrong', -3, 'It is a real defect.'), ch('An AI flag only.', 'wrong', -3, 'Verified by running.'), ch('Nothing important.', 'wrong', -5, 'Contracts would pass unchecked.')]},
  {'clock': 'T+01:00', 'reveal': [{'kind': 'page', 'title': 'Process', 'lines': ['Team has 30 heavy users and many chat-only users.']}], 'prompt': 'What process change helps?',
   'choices': [ch('Automate the four-dimension checklist into gates, and run a champion rollout.', 'learn', 10, 'Automates and spreads practice.'), ch('Ban generated code.', 'wrong', -3, 'Overcorrects.'), ch('Rely on reviewers alone.', 'wrong', -3, 'Does not scale.'), ch('Do nothing.', 'wrong', -5, 'Recurs.')]}],
 ['Green tests do not prove understanding.', 'The human decides; flags are input.', 'Automate the checklist.'], ['Empty clause list is rejected'], ['Checklist pass rate']))

def clue(t, key, why, wz): return {'t': t, 'key': key, 'why': why, 'whyZh': wz}
def opt(t, ok, why, wz): return {'t': t, 'ok': ok, 'why': why, 'whyZh': wz}
cases = [
 {'id': 'DET-01', 'title': 'The support agent that can delete', 'zh': '能删除的客服 agent', 'domain': 'D3', 'concepts': ['D3.1.a', 'D5.1.a'],
  'brief': 'Illustrative case. A support agent can read tickets, draft replies, issue refunds and delete accounts. Staff only read and draft.', 'briefZh': '示意案例。客服 agent 可以读工单、写回复、退款并删除账户。员工只需要读和写。',
  'clues': [clue('Role needs only read and draft', True, 'Least privilege is the cue.', '最小权限是线索。'), clue('Refund and delete tools are loaded', True, 'Capability the role never uses.', '角色用不到的能力。'), clue('Team asks for audit logging', False, 'Logging is detective.', '日志是检测性的。'), clue('Dashboards are green', False, 'Does not address privilege.', '与权限无关。')], 'multi': 2,
  'classify': [opt('Capability bloat', True, 'Unused powers are present.', '存在用不到的权力。'), opt('Latency problem', False, 'No latency clue.', '没有延迟线索。'), opt('Retrieval drift', False, 'No retrieval clue.', '没有检索线索。')],
  'act': [opt('Remove the refund and delete tools', True, 'Preventive beats detective.', '预防优于检测。'), opt('Log those tools', False, 'Detective only.', '仅检测。'), opt('Add a CLAUDE.md rule', False, 'Not enforced.', '不强制。')],
  'lesson': 'Removing capability beats logging it and beats confirming it.', 'lessonZh': '移除能力优于记录它，也优于确认它。'},
 {'id': 'DET-02', 'title': 'Spend doubled', 'zh': '花费翻倍', 'domain': 'D7', 'concepts': ['D7.3.a', 'D4.5.a'],
  'brief': 'Illustrative case. Monthly cost doubled. Volume is flat. No deploy happened.', 'briefZh': '示意案例。月成本翻倍，流量不变，没有部署。',
  'clues': [clue('Volume is flat', True, 'Points to per-request cost.', '指向每请求成本。'), clue('No deploy', True, 'Rules out rollback.', '排除回滚。'), clue('Finance wants a bigger budget', False, 'Distractor.', '干扰项。')], 'multi': 2,
  'classify': [opt('Tier escalation or cache degradation', True, 'Per-request cost changed.', '每请求成本变了。'), opt('Traffic growth', False, 'Volume is flat.', '流量不变。'), opt('Bad deploy', False, 'No deploy.', '没有部署。')],
  'act': [opt('Check per-request tier and cache-hit rate', True, 'Runbook first action.', '运行手册首要动作。'), opt('Roll back', False, 'Nothing to roll back.', '无可回滚。'), opt('Disable caching', False, 'Raises cost.', '会增加成本。')],
  'lesson': 'Read the givens as eliminations.', 'lessonZh': '把已知条件当作排除项。'},
 {'id': 'DET-03', 'title': 'Green tests, silent author', 'zh': '测试全绿，作者无言', 'domain': 'D7', 'concepts': ['D7.2.a'],
  'brief': 'Illustrative case. Tests pass and review approves, but the author cannot explain an input.', 'briefZh': '示意案例。测试通过、评审批准，但作者无法解释某个输入。',
  'clues': [clue('Author cannot explain behavior', True, 'Human understanding is missing.', '缺少人的理解。'), clue('Tests are green', False, 'Does not prove understanding.', '不能证明理解。'), clue('Review approved', False, 'Reviewer may share the gap.', '评审者可能有同样的盲区。')], 'multi': 1,
  'classify': [opt('Missing human-understanding check', True, 'A checklist dimension.', '清单维度。'), opt('Model too small', False, 'Not the issue.', '不是问题所在。'), opt('Slow CI', False, 'Irrelevant.', '无关。')],
  'act': [opt('Pause the merge and add a test for the input', True, 'Understanding first.', '先理解。'), opt('Merge and watch', False, 'Risky.', '有风险。'), opt('Switch model', False, 'Not a model issue.', '不是模型问题。')],
  'lesson': 'Green tests do not prove understanding.', 'lessonZh': '测试全绿不能证明理解。'},
]
dump('content/detective.json', cases)
print('ok')
