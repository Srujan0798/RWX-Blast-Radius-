import json, re, sqlite3, sys, collections
K='/tmp/br/kit/sample'
T=json.load(open(K+'/tests.json'))['tests']; A=json.load(open(K+'/answers.json'))['commits']
ms={t['number']:round(t['seconds']*1000) for t in T}
id2n={t['id']:t['number'] for t in T}
# load coverage contexts: file -> line -> set(test numbers)
db=sqlite3.connect('/tmp/br/cov2.db')
files={r[0]:r[1] for r in db.execute('select id,path from file')}
ctx={r[0]:r[1] for r in db.execute('select id,context from context')}
def ctx2n(c):
    # coverage context like tests.test_parser.TestParser.test_union
    if not c: return None
    parts=c.split('.')
    for i in range(len(parts),0,-1):
        f='/'.join(parts[:i])+'.py'; rest='::'.join(parts[i:])
        k=f+'::'+rest
        if k in id2n: return id2n[k]
    return None
cn={k:ctx2n(v) for k,v in ctx.items()}
from coverage.numbits import numbits_to_nums
cov=collections.defaultdict(lambda: collections.defaultdict(set))
for fid,cid,nb in db.execute('select file_id,context_id,numbits from line_bits'):
    n=cn.get(cid)
    if n is None: continue
    p=files[fid].split('/sqc/')[-1]
    for ln in numbits_to_nums(nb): cov[p][ln].add(n)
mapped=set(); [mapped.update(s) for f in cov.values() for s in f.values()]
print('tests mapped',len(mapped),'/',len(T),file=sys.stderr)
def changed(patch):
    out=collections.defaultdict(set); cur=None
    for l in open(patch):
        if l.startswith('+++ '): cur=l[6:].strip(); continue
        m=re.match(r'@@ -(\d+)(?:,(\d+))? \+',l)
        if m: o=int(m.group(1)); continue
        if cur is None or l.startswith('---') or l.startswith('diff'): continue
        if l.startswith('-'): out[cur].add(o); o+=1
        elif l.startswith('+'): out[cur].add(o); out[cur].add(o-1)
        elif l.startswith(' '): o+=1
    return out
byfile=collections.defaultdict(list)
for t in T: byfile[t['file']].append(t['number'])
def select(patch,rad=0):
    S=set()
    for f,lines in changed(patch).items():
        if f.startswith('sqlglot/') and f.endswith('.py'):
            fc=cov.get(f,{})
            for ln in lines:
                for d in range(-rad,rad+1): S|=fc.get(ln+d,set())
        elif f.startswith('tests/fixtures/'):
            name=f.split('/')[-1].split('.')[0].split('__')[0]
            S|={t['number'] for t in T if 'optimizer' in t['file'] and name in t['id']}
            if not S: S|=set(byfile['tests/test_optimizer.py'])
        else:
            S|={t['number'] for t in T}
    return S
def cost(sel):
    if not sel: return 0
    d=sorted((ms[i] for i in sel),reverse=True); b=10**12
    for w in range(1,9):
        L=[0]*w
        for x in d: L[L.index(min(L))]+=x
        b=min(b,max(L)+2000*w)
    return b

import ast as _a
_fn={}
def infunc(f):
    if f not in _fn:
        s=set()
        try:
            for n in _a.walk(_a.parse(open('/tmp/br/sq/'+f).read())):
                if isinstance(n,(_a.FunctionDef,_a.AsyncFunctionDef)):
                    s.update(range(n.body[0].lineno, n.end_lineno+1))
        except Exception: pass
        _fn[f]=s
    return _fn[f]
_old=select
def select(patch,rad=0):
    S=_old(patch,rad)
    for f,lines in changed(patch).items():
        if f.startswith('sqlglot/') and f.endswith('.py') and any(l not in infunc(f) for l in lines):
            for s in cov.get(f,{}).values(): S|=s
    return S
rad=int(sys.argv[1]) if len(sys.argv)>1 else 0
tot=0;miss=0;orc=0
for c,v in sorted(A.items()):
    S=select(f'{K}/commits/{c}.patch',rad); F=set(v['failing'])
    m=not F<=S; miss+=m; cc=cost(S); tot+=cc; orc+=cost(F)
    print(f"{c} {v['kind']:8} sel={len(S):5} fail={len(F):3} miss={'YES '+str(sorted(F-S)[:4]) if m else '-'} cost={cc/1000:.1f}")
print(f'STATIC: simulated={tot/1000:.1f}s misses={miss} total={(tot+300000*miss)/1000:.1f}s oracle={orc/1000:.1f}s')
