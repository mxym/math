from itertools import product,combinations
from collections import Counter
import json

def canon(x):
    f=next(i for i in x if i)
    return tuple((f*i)%3 for i in x)

P=sorted({canon(x) for x in product(range(3),repeat=6) if any(x)})
F={i:set(j for j,x in enumerate(P) if sum(a*b for a,b in zip(P[i],x))%3==0) for i in range(364)}
rows=json.load(open('rows.json'))
coords=next(set(row[2]) for row in rows if row[:2]==[36,2946])
q=P[256]; basis=[P[i] for i in [19,21,30,32,49,121]]
def combo(c):
    return tuple(sum(a*b for a,b in zip(c,v))%3 for v in zip(*basis))
assert len({combo(c) for c in product(range(3),repeat=6)})==729
assert combo([1,1,1,2,1,1])==q
T=[]
for i,L in F.items():
    X=coords&L
    if len(X)!=18 or max(len(X&M) for j,M in F.items() if i!=j)>8: continue
    secant=set()
    for a,b in combinations(X,2):
        for e in (1,2): secant.add(canon(tuple((p+e*q)%3 for p,q in zip(P[a],P[b]))))
    z={j for j in L-X if P[j] not in secant and all(j not in M or len(M&X)<8 for k,M in F.items() if k!=i)}
    ext=[tuple((sum(a*b for a,b in zip(P[i],P[j]))*k)%3 for k in P[j]) for j in coords-L]
    hist=Counter(canon(tuple((x-y)%3 for x,y in zip(p,q))) for p,q in combinations(ext,2))
    assert len(z)==2 and sum(hist.values())==325
    assert all(canon(tuple((p+e*q)%3 for p,q in zip(P[a],P[b]))) not in {P[j] for j in X|z} for a,b in combinations(X|z,2) for e in (1,2))
    assert max(len((X|z)&M) for k,M in F.items() if k!=i)==8
    T.append((i,tuple(sorted(Counter((j in X,j in z,hist[P[j]]) for j in L).items()))))
assert len(T)==len({s for _,s in T})==26
print('Independent six-coordinate representative check: 26 clean cuts, unique caps/26 distinct signatures, projective frame verified')
