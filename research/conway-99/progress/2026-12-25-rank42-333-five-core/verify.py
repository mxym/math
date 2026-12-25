"""No external packages: reconstruct the five real cell models and their integer duals."""
from pathlib import Path
from itertools import combinations, combinations_with_replacement as crep, permutations, product
from math import comb
from collections import Counter
import json
R=Path(__file__).parent
D=[json.loads(z)for z in (R/'duals.jsonl').read_text().splitlines()]
assert {(d['B'],d['e'])for d in D}=={(24,0),(25,0),(25,1),(26,0),(26,1)} and len(D)==5
C=[p for p in product(range(7),repeat=2) if sum(x*x for x in p)%7==5]
def overlap(p,q):
    return next((k for k in range(17,21)if (k-4-3*sum(i*j for i,j in zip(p,q)))%7==0),0)
def permutes_to(cs,ns,ed):
    for v in permutations(cs):
        ind=[j for j,n in enumerate(ns) for _ in range(n)]
        if all(overlap(v[i],v[j])-17==ed[ind[i]][ind[j]] for i,j in combinations(range(5),2)):return True
    return False
def spec(B):
    if B==24:return [4,1],[[2,3],[3,0]]
    return [3,1,1],[[2,3,3],[3,0,B-24],[3,B-24,0]]
seen=set()
for cs in crep(C,5):
    if not all(tuple(sorted(overlap(a,b)for a,b in combinations(tr,2)))in {(19,19,19),(19,20,20),(18,20,20)}for tr in combinations(cs,3)):continue
    B=sum(overlap(a,b)-17 for a,b in combinations(cs,2))
    if (230+2*B)*748<8092*25:continue
    assert B in (24,25,26) and permutes_to(cs,*spec(B))
    seen.add(B)
assert seen=={24,25,26}
def model(B,e):
    ns,ed=spec(B);g=len(ns);p=[(a,b)for a,b in crep(range(g),2)if a!=b or ns[a]>=2]
    pairs=[(comb(ns[i],2)if i==j else ns[i]*ns[j])*ed[i][j]for i,j in p]
    singles=[16*ns[i]-sum(z*((a==i)+(b==i))for z,(a,b)in zip(pairs,p))for i in range(g)]
    n=[17,2+B,*singles,*pairs]
    assert sum(n)==99 and sum(pairs)==B
    weight=[ns,[0]*g,*[[int(i==j)for j in range(g)]for i in range(g)],*[[int(a==i)+int(b==i)for i in range(g)]for a,b in p]]
    def hist(w):
        for hk in range(7):
            if w==0 and hk>e:continue
            # iterate every bounded occupancy on the pair cells, then uniquely reconstruct singleton and empty cells.
            u=[(6-hk)*ni-4*bi for ni,bi in zip(ns,weight[w])]
            if min(u)<0:continue
            for xs in product(*(range(min(s,14-hk)+1)for s in pairs)):
                if sum(xs)+hk>14:continue
                ss=[u[i]-sum(z*((a==i)+(b==i))for z,(a,b)in zip(xs,p))for i in range(g)]
                h=[hk,14-hk-sum(xs)-sum(ss),*ss,*xs]
                if all(0<=v<=n[i]-(i==w)for i,v in enumerate(h)):yield h
    return n,hist
def val(r,w,h):
    tag=r[0];i=r[1]
    if tag=='edges':return (w==0)*h[0]
    if tag=='n':return int(w==i)
    j=r[2]
    if tag=='sym':return (w==i)*h[j]-(w==j)*h[i]
    assert tag=='A2' and i<=j
    return h[i]*h[j]+(w==i)*h[j]
def rhs(r,n,e):
    tag=r[0];i=r[1]
    if tag=='edges':return 2*e
    if tag=='n':return n[i]
    if tag=='sym':return 0
    assert tag=='A2';j=r[2];return 12*(i==j)*n[i]+2*n[i]*n[j]
for d in D:
    B,e=d['B'],d['e'];n,hist=model(B,e);W=d['weights']
    rr=sum(r[-1]*rhs(r,n,e)for r in W);assert rr==d['rhs']<0
    vals=[sum(r[-1]*val(r,w,h)for r in W)for w in range(len(n))if n[w] for h in hist(w)]
    assert len(vals)==d['cols']and min(vals)==d['lo']>=0
    print(B,e,len(vals),min(vals),rr)
print('PASS: every 17-site core has at most four true 333 extensions on the stated face.')
