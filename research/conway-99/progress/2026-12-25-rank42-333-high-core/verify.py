"""Exact Farkas and signed-switch checks. Python 3 standard library."""
from pathlib import Path
from itertools import permutations,product
import json
from math import comb
R=Path(__file__).parent
duals=[json.loads(s) for s in (R/'dual.jsonl').read_text().splitlines()]
from itertools import combinations,combinations_with_replacement as crep
C=[p for p in product(range(7),repeat=2) if sum(i*i for i in p)%7==5]
def overlap(p,q):
    return (4+3*sum(i*j for i,j in zip(p,q)))%7
def high(p,q):
    return next((k for k in range(17,21)if k%7==overlap(p,q)),0)
def profiles(palette):
    return sorted({tuple(sorted(high(a,b)for a,b in combinations(cs,2))) for cs in crep(C,3) if all(high(a,b)>=palette for a,b in combinations(cs,2))})
allowed17={(19,19,19),(19,20,20),(18,20,20)}
targets={(s,t)for s in profiles(17)for t in range(17,min(s)+1)if not(t==17 and s in allowed17)}
assert {(tuple(D['s']),D['t'])for D in duals}==targets and len(duals)==9
assert set(profiles(18))=={(18,18,19),(18,20,20),(19,19,19),(19,20,20)}
V=[(1,1,1),(0,0,0),*[(1,0,0),(0,1,0),(0,0,1)],*[(0,1,1),(1,0,1),(1,1,0)]]
P=[[0,1,*[2+x for x in p],*[5+x for x in p]] for p in permutations(range(3))]
def neighbors(w,n):
    u=[6-4*c for c in V[w]]
    for h0,*b in product(range(7), repeat=4):
        a=[u[i]-h0-sum(b)+b[i] for i in range(3)]
        h=[h0,14-h0-sum(a)-sum(b),*a,*b]
        if all(0<=x<=s-(j==w) for j,(x,s) in enumerate(zip(h,n))):yield h
def orbit(typ,i,j):
    S=set()
    for p in P:
        z=(p[i],p[j]);S.add(tuple(sorted(z))if typ=='A2' else z)
    return sorted(S)
def column(terms,w,h):
    z=0
    for typ,i,j,c in terms:
        if typ=='sym':y=(w==i)*h[j]-(w==j)*h[i]
        else:
            assert typ=='A2' and i<=j
            y=h[i]*h[j]+(w==i)*h[j]
        z+=c*y
    return z
for D in duals:
    t=D['t'];s=D['s']
    P=[[0,1,*[2+x for x in p],*[5+x for x in p]] for p in permutations(range(3)) if all(s[i]==s[p[i]]for i in range(3))]
    n=[t,sum(s)-t,*[33-s[(i+1)%3]-s[(i+2)%3]+t for i in range(3)],*[v-t for v in s]]
    terms=[(typ,ii,jj,c)for typ,i,j,c in D['rows'] for ii,jj in orbit(typ,i,j)]
    rhs=sum(c*(12*n[i]*(i==j)+2*n[i]*n[j])for typ,i,j,c in terms if typ=='A2')
    vals=[column(terms,w,h)for w in range(8)if n[w] for h in neighbors(w,n)]
    assert rhs==D['rhs']<0 and min(vals)==D['mincol']==0
    print('overlaps',s,'t',t,'cells/neighbour histograms',len(vals),'minimum',min(vals),'negative total',rhs)
# Colour the intersection-20 graph on the eight signed labels.
col={}
for a in C:
    if a in col:continue
    col[a]=0;todo=[a]
    while todo:
        p=todo.pop()
        for q in C:
            if high(p,q)!=20:continue
            if q not in col:col[q]=1-col[p];todo.append(q)
            assert col[q]!=col[p]
m=6; B=2*comb(m,2)+m*m//4
assert B==39 and (6*m*m+16*m+2*B)-369==21
five=set()
for cs in crep(C,5):
    if not all(tuple(sorted(high(a,b)for a,b in combinations(tr,2)))in allowed17 for tr in combinations(cs,3)):continue
    B=sum(high(a,b)-17 for a,b in combinations(cs,2))
    # Integer projection filter for K, using only e>=0.
    if (230+2*B)*748<8092*25:continue
    five.add(B)
    assert (230+2*B)*(748-2*18)<8092*25
assert five=={24,25,26} and 18*24-358-56==18
print('PASS: 18-core multiplicity <=2, 17-core <=5. Five-core B=24,25,26; e(K)<=1, and e=0 for B=24.')
