"""Authoring helpers: compact Python tuples in, CCAR-P-schema JSON out (content/objectives, content/items)."""
import json, os, hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DOM_TITLE = {
    'D1': 'Solution Design & Architecture', 'D2': 'Models, Prompting & Context', 'D3': 'Integration',
    'D4': 'Evaluation, Testing & Optimization', 'D5': 'Governance, Safety & Risk', 'D6': 'Stakeholders & Lifecycle',
    'D7': 'Developer Productivity & Enablement',
}


def scene(title, nodes, edges, steps):
    """nodes: (id,x,y,w,label,sub,kind); edges: (id,from,to,label,dashed,curve); steps: (line, dict)."""
    N = [dict(id=i, x=max(w // 2 + 14, min(1000 - w // 2 - 14, x)), y=y, w=w, label=l, sub=s, kind=k) for i, x, y, w, l, s, k in nodes]
    E = []
    for e in edges:
        e = list(e) + [None] * (6 - len(e))
        d = dict(id=e[0], **{'from': e[1], 'to': e[2]})
        if e[3]: d['label'] = e[3]
        if e[4]: d['dashed'] = True
        if e[5]: d['curve'] = e[5]
        E.append(d)
    S = []
    for line, d in steps:
        S.append(dict(line=line, **d))
    return dict(title=title, nodes=N, edges=E, steps=S)


def objective(id, title, zh, guide, minutes, hook, sections, rules, traps, cues, sc, narr, cards, links, level='untested'):
    dom = id.split('.')[0]
    secs = []
    for kind, ttl, body, *rest in sections:
        s = dict(id=kind, kind=kind, title=ttl, body=body)
        if rest:
            ex = rest[0]
            for k in ('bullets', 'table', 'code', 'zh'):
                if k in ex: s[k] = ex[k]
        secs.append(s)
    o = dict(
        id=id, domain=dom, title=title, zh=zh, guide=guide, level=level, minutes=minutes, hook=hook, sections=secs,
        rules=[dict(en=a, zh=b) for a, b in rules],
        traps=[dict(trap=t, move=m, why=w, **({'mis': x} if x else {})) for t, m, w, x in traps],
        cues=cues, scene=sc,
        narration=[a for a, b in narr], narrationZh=[b for a, b in narr],
        cards=[dict(q=q, a=a, zh=z) for q, a, z in cards], items=[], links=links,
    )
    d = os.path.join(ROOT, 'content', 'objectives')
    os.makedirs(d, exist_ok=True)
    json.dump(o, open(os.path.join(d, id + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    return o


def _slots(id, n, k):
    """Deterministic slots for the k correct options among n, spread A-D by hash of id."""
    h = int(hashlib.sha1(id.encode()).hexdigest(), 16)
    order = list(range(n))
    start = h % n
    order = order[start:] + order[:start]
    return sorted(order[:k]) if k > 1 else [h % n]


def item(id, scen, tag, stem, evidence, ask, options, reasoning, takeaway, takeawayZh, select=1, pattern=None):
    """options: list of (text, ok, why, mis). Correct ones are listed first in input; placed by slot formula."""
    right = [o for o in options if o[1]]
    wrong = [o for o in options if not o[1]]
    n = len(options)
    slots = _slots(id, n, len(right))
    out = [None] * n
    for s, o in zip(slots, right): out[s] = o
    it = iter(wrong)
    for i in range(n):
        if out[i] is None: out[i] = next(it)
    opts = []
    for t, ok, why, mis in out:
        d = dict(t=t, ok=ok, why=why)
        if mis: d['mis'] = mis
        opts.append(d)
    d = dict(id=id, scenario=scen, tag=tag, stem=stem, evidence=evidence, ask=ask, select=select, options=opts,
             reasoning=[[a, b] for a, b in reasoning], takeaway=takeaway, takeawayZh=takeawayZh)
    if pattern: d['pattern'] = pattern
    return d


def write_items(domain, items, name=None):
    d = os.path.join(ROOT, 'content', 'items')
    os.makedirs(d, exist_ok=True)
    json.dump(items, open(os.path.join(d, (name or domain) + '.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
