import json,glob,sys,re
KINDS={'box','model','tool','store','gate','user','alert','cloud'}
bad=0
for f in sorted(glob.glob('content/objectives/*.json')):
    o=json.load(open(f)); i=o['id']
    n=len(o['narration']); 
    if len(o['narrationZh'])!=n: print(i,'zh len'); bad+=1
    ids={x['id'] for x in o['scene']['nodes']}|{e['id'] for e in o['scene']['edges']}
    nodes={x['id'] for x in o['scene']['nodes']}
    for x in o['scene']['nodes']:
        if x['kind'] not in KINDS: print(i,'kind',x['kind']); bad+=1
        if not(0<=x['x']<=1000 and 0<=x['y']<=560): print(i,'pos',x['id']); bad+=1
        if x['x']+x['w']/2>1000 or x['x']-x['w']/2<0: print(i,'edge overflow',x['id'],x['x'],x['w'])
    for e in o['scene']['edges']:
        if e['from'] not in nodes or e['to'] not in nodes: print(i,'edge ref',e['id']); bad+=1
    for s in o['scene']['steps']:
        if s['line']>=n: print(i,'step line',s['line']); bad+=1
        for k in ('show','hi','warn','bad','ok','strike'):
            for r in s.get(k,[]):
                if r not in ids: print(i,'ref',r); bad+=1
    if len(o['cards'])<5 or len(o['rules'])<5 or len(o['traps'])<4: print(i,'thin'); bad+=1
    s=json.dumps(o,ensure_ascii=False)
    if '—' in s or '–' in s: print(i,'dash'); 
for f in sorted(glob.glob('content/items/*.json')):
    for it in json.load(open(f)):
        ok=sum(1 for o in it['options'] if o['ok'])
        if ok!=it['select']: print(it['id'],'select mismatch'); bad+=1
        if any(not o.get('why') for o in it['options']): print(it['id'],'why'); bad+=1
        s=json.dumps(it,ensure_ascii=False)
        if '—' in s: print(it['id'],'emdash')
print('bad',bad)
