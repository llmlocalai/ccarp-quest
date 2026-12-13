import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lib import item, write_items

def B(oid, n, scen, stem, ev, ask, right, rwhy, wrongs, rule, ruleZh, actZh, take, takeZh, tag=None):
    opts = [(right, True, rwhy, None)] + [(t, False, w, m) for t, w, m in wrongs]
    return item(f'{oid}-q{n}', scen, tag or f'{oid[:2]} · Practice', stem, ev, ask, opts,
                [('Locate the tested objective and the cue in the stem.', '定位考点和题干里的线索。'), (rule, ruleZh), (f'Act: {right}', actZh)], take, takeZh)

def run(domain, rows):
    write_items(domain, [B(*r) for r in rows], name=domain + '-bank')
    print(domain, len(rows))
