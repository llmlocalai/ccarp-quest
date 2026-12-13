"""Merge Chinese trap text (zh_traps_a/b.py) into content/objectives. Run after d1..d7.py."""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(__file__))
from zh_traps_a import Z as A
from zh_traps_b import Z as B
Z = {**A, **B}
for f in glob.glob(os.path.join(os.path.dirname(__file__), '..', '..', 'content', 'objectives', '*.json')):
    o = json.load(open(f)); z = Z[o['id']]; assert len(z) == len(o['traps'])
    for t, (a, b) in zip(o['traps'], z): t['trapZh'] = a; t['moveZh'] = b
    json.dump(o, open(f, 'w'), ensure_ascii=False, indent=1)
