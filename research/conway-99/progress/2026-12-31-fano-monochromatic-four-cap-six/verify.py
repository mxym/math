from pathlib import Path
from itertools import combinations
from collections import Counter
import json,runpy
P=Path(__file__).resolve().parent
runpy.run_path(str(P/'signs.py'))
C=runpy.run_path(str(P/'core.py'))
def moments(t,G):
    X=C['cols'](t,G);M=[];V=[];size=[1]*24+[15,15]
    bits=lambda m:[(m>>i)&1 for i in range(24)]
    for i,g in enumerate(G):
        own=int(i>=14);rt=[i<4 or a==own for a in range(2)];K=[False,False]
        K[1-own]=bool(t and i in (8,13,18,23))
        M.append(bits(1<<i)+K);V.append(bits(g)+[3*int(not(r or k))for r,k in zip(rt,K)])
    for m,bl in sorted(X.items()):
        M.append([0]*24+list(bl));V.append(bits(m)+[3*(1-v) for v in bl])
    rows=[];rhs=[]
    def add(ls,value):
        coef=ls[24:];rhs0=value-sum(ls[:24])
        if any(coef) or rhs0:rows.append(coef);rhs.append(rhs0)
    add([1]*len(M),99)
    for j in range(26):
        add([m[j]for m in M],size[j]);add([v[j]for v in V],14*size[j])
        for k in range(j,26):
            add([v[j]*v[k]+v[j]*m[k]-12*m[j]*m[k]for m,v in zip(M,V)],2*size[j]*size[k])
            if k!=j:add([v[j]*m[k]-v[k]*m[j]for m,v in zip(M,V)],0)
    return rows,rhs
certs={tuple(tuple(x)for x in p):w for p,w in json.loads((P/'prices.json').read_text())}
obs=[];used=set()
for t,num,orbs,exts in ((0,5184,154,168),(1,576,34,0)):
    assert len(C['pairs'](t))==num
    O=C['canon'](t); assert len(O)==orbs
    H=Counter();tails=0
    for p in O:
        G=C['board'](t,p);cand=C['frame'](G);hh=C['hist'](cand,G);H.update(hh)
        if hh[5]:
            tails+=1
            assert t==0 and p in certs and p not in used
            used.add(p);a,b=moments(t,G);w=certs[p];assert len(dict(w))==len(w) and all(type(i) is int and type(c) is int and 0<=i<len(b)for i,c in w)
            low=min(sum(c*a[i][j]for i,c in w)for j in range(len(a[0])));rr=sum(c*b[i]for i,c in w)
            assert low>=0 and rr<0;obs.append((len(a[0]),low,rr))
    assert H[5]==exts and tails==(3 if t==0 else 0)
    print('PASS',t,num,orbs,dict(sorted(H.items())),tails)
assert set(certs)==used and sorted(obs)==[(225,998,-1044),(261,98,-135),(297,7,-98)]
print('PASS three full 75-station price gaps',sorted(obs),'no seven real angle-four Fanos')
