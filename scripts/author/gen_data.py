"""Generate the concept map, chains, book chapters and flashcard-ready data from the authored objectives.
Everything here is derived from content/objectives/*.json so facts stay in one place."""
import json, glob, os, re
R = os.path.join(os.path.dirname(__file__), '..', '..')
def load(p): return json.load(open(os.path.join(R, p), encoding='utf-8'))
def dump(p, d):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

DOM = {'D1': ('Solution Design & Architecture', '方案设计与架构', 17), 'D2': ('Claude Models, Prompting & Context Engineering', 'Claude 模型、提示词与上下文工程', 13),
       'D3': ('Integration', '集成', 19), 'D4': ('Evaluation, Testing & Optimization', '评测、测试与优化', 16),
       'D5': ('Governance, Safety & Risk Management', '治理、安全与风险管理', 14), 'D6': ('Stakeholder Alignment & Lifecycle', '干系人对齐与生命周期', 14),
       'D7': ('Developer Enablement & Operations', '开发者赋能与运维', 7)}
# One illustrative analogy per domain (labelled as illustrative in the UI text).
ANA = {
 'D1': ('Illustrative: an architect sketches the floor plan and load paths before ordering any bricks. The cheapest design that carries the load wins.', '示意：建筑师先画平面图和承重路径，再订砖。能承重的最简设计胜出。'),
 'D2': ('Illustrative: a kitchen picks the smallest pan that cooks the dish, and writes the recipe card so any cook gets the same result.', '示意：厨房选能做这道菜的最小锅，并写好菜谱卡，让任何厨师都做出同样的结果。'),
 'D3': ('Illustrative: a patch panel connects each room to the network, and every cable gets only the access that room needs.', '示意：配线架把每个房间接入网络，每根线只给该房间需要的权限。'),
 'D4': ('Illustrative: a test range measures every round the same way before a design goes into production.', '示意：试验场在设计投产前，用同一把尺子衡量每一发。'),
 'D5': ('Illustrative: a building has fire doors and a sprinkler system, so safety does not depend on anyone remembering a rule.', '示意：建筑有防火门和喷淋系统，安全不依赖于某个人记得规则。'),
 'D6': ('Illustrative: a project sponsor signs off on a plan, a schedule and a service level before work starts, and reviews it at every handover.', '示意：项目发起人在开工前签认计划、进度和服务水平，并在每次交接时复核。'),
 'D7': ('Illustrative: a shop floor has a shared tool crib with checked-out versions, and a runbook on the wall for the usual breakdowns.', '示意：车间有共享工具房，工具有版本可追溯，墙上有常见故障的运行手册。'),
}
SRC = {'g': {'t': 'CCAR-P Exam Guide v1.0', 'u': '', 'k': 'guide'}, 'm': {'t': 'CCAR-P course module', 'u': '', 'k': 'course'}}
tree = {'id': 'root', 'en': 'CCAR-P', 'zh': 'CCAR-P', 'children': []}
chains = {}
objs = sorted([load(f) for f in glob.glob(os.path.join(R, 'content/objectives/*.json'))], key=lambda o: [int(x) for x in o['id'][1:].split('.')])
bydom = {}
for o in objs: bydom.setdefault(o['domain'], []).append(o)
for d, lst in bydom.items():
    en, zh, w = DOM[d]
    dn = {'id': d, 'en': en, 'zh': zh, 'children': []}
    for o in lst:
        on = {'id': o['id'], 'en': o['title'], 'zh': o['zh'], 'children': []}
        # one concept per rule-set: leaf a = decision rule, b = traps
        leaf = o['id'] + '.a'
        steps = [(f"You see: {o['cues'][0]}." , f"你看到：{o['title']} 相关的线索。")] if o['cues'] else []
        nar = list(zip(o['narration'], o['narrationZh']))
        chain = [(f"You see: {', '.join(o['cues'][:3])}.", f"你看到的线索：{o['cues'][0]} 等。"),
                 (o['hook'], o['zh']),
                 (nar[2][0] if len(nar) > 2 else nar[0][0], nar[2][1] if len(nar) > 2 else nar[0][1]),
                 (o['rules'][0]['en'], o['rules'][0]['zh']),
                 (f"Move: {o['traps'][0]['move']}", f"正确做法：{o['traps'][0]['move']}")]
        chains[leaf] = {'plain': [o['rules'][0]['en'], o['rules'][0]['zh']], 'chain': chain, 'analogy': list(ANA[d])}
        links = [[l, 'Related mission', '相关任务'] for l in o['links']]
        on['children'].append({'id': leaf, 'en': o['title'], 'zh': o['zh'], 's': o['hook'], 'sz': o['zh'],
            'f': [[r['en'], 'g'] for r in o['rules']], 't': [[t['trap'], t.get('trapZh',''), t['move'], t.get('moveZh','')] for t in o['traps']],
            'c': o['cues'], 'x': links, 'src': ['g', 'm']})
        dn['children'].append(on)
    tree['children'].append(dn)
dump('content/knowledge-map.json', {'tree': tree, 'sources': SRC})
dump('content/concepts/chains-all.json', chains)

# Book: one chapter per domain; paragraphs are the bilingual narration of each mission.
for i, (d, lst) in enumerate(sorted(bydom.items())):
    en, zh, w = DOM[d]
    paras = [{'h': True, 'en': f'Chapter {i+1}. {en}.', 'zh': f'第{i+1}章。{zh}。'}]
    for o in lst:
        paras.append({'h': True, 'en': f"{o['id']}. {o['title']}.", 'zh': f"{o['id']}。{o['zh']}。", 'links': []})
        for e, z in zip(o['narration'], o['narrationZh']): paras.append({'en': e, 'zh': z})
    words = sum(len(p['en'].split()) for p in paras)
    dump(f'content/book/{d}.json', {'id': d, 'order': i + 1, 'weight': w, 'minutes': max(3, round(words / 150)),
        'title': f'Chapter {i+1} · {en}', 'zh': f'第{i+1}章 · {zh}',
        'intro': f'{en} is {w} percent of the exam. This chapter walks each mission in order.'.replace(' is ', ' carries ').replace('carries ' + str(w), 'carries ' + str(w)),
        'introZh': f'{zh}占考试的百分之{w}。本章按顺序讲每个任务。', 'paras': paras})
print('objs', len(objs), 'concepts', len(chains))
