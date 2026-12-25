from framesets import *
from itertools import permutations,product,combinations
from functools import lru_cache
from collections import Counter
from pathlib import Path
import sys
P=Path(__file__).parent
bc=int.bit_count
def rowsp(kind,side):
 if side or kind=='d':return tuple([8+j//2 for j in range(8)]if side else [8,8,8,8,9,9,10,10])
 return (8,8,9,9,10,10,-1,-1)
def halves(X,gx,gy,caps,kind,side):
 opts=[]
 for i,r in enumerate(X):
    mand=caps[i];deg=5-bc(r);base=(1<<(mand-8))if mand>=8 else 0
    if deg<bc(base):return
    opts.append([base|sum(1<<q for q in tup)for tup in combinations([j for j in range(5)if not base>>j&1],deg-bc(base))])
 for w in product(*opts):
    B=[r|(a<<8)for r,a in zip(X,w)]
    if any(bc(B[i]&B[j])>2-int(i==j^1)for i,j in combinations(range(8),2)):continue
    if any((w[i]&w[i^1])!=((1<<(caps[i]-8))if caps[i]>=8 else 0) for i in range(0,8,2)):continue
    t=[sum((w[i]>>j&1)<<i for i in range(8))for j in range(5)]
    if min(bc(a)for a in t)<1 or max(bc(a)for a in t)>4 or any(bc(a&b)>2 for a,b in combinations(t,2)):continue
    sg=[2-bc(v)for v in t];q=gy+sg
    s=[4-4*gx[i]-gx[i^1]-sum(q[j]for j in range(13)if r>>j&1)for i,r in enumerate(B)]
    ex=[max(0,-v,v-8)for v in s]
    if max(ex)>3:continue
    yield (B,t,sg),ex
def signedfilter(B,k):
 T=[sum((r>>j&1)<<i for i,r in enumerate(B))for j in range(13)];A=[r<<13|((1<<(i^1))if i<8 else 0)for i,r in enumerate(B)]+[r|((1<<(13+(i^1)))if i<8 else 0)for i,r in enumerate(T)]
 E=255|(255<<13);g=[2+3*(i%13<8)-bc(a&E)for i,a in enumerate(A)]
 S=[4-4*v-sum(g[j]for j in range(26)if a>>j&1)for v,a in zip(g,A)]
 ce=[max(0,(max(0,-g[i])if i%13>=8 else 0)-S[i],S[i]-(8 if i%13<8 else 10))for i in range(26)]
 return max(ce)<=k and max(sum(ce[:13]),sum(ce[13:]))<=3*k
def complete(a,b):
 RX,ry,sy=a;RY,rx,sx=b
 gy=[4-bc(r)for r in ry]
 cand=[[v for v in range(32)if bc(v)==4-bc(r0) and all(bc((r0|v<<8)&r)<=2 for r in RX)]for r0 in rx]
 def go(i,V,d):
    if i==5:
        if d!=gy:return
        W=[r|(sum((v>>j&1)<<a for a,v in enumerate(V))<<8)for j,r in enumerate(ry)]
        if any(bc(w&z)>2 for w,z in combinations(W,2))or any(bc(w&r)>2 for w in W for r in RY):return
        yield tuple(RX+[r|v<<8 for r,v in zip(rx,V)]);return
    for v in cand[i]:
        w=rx[i]|v<<8
        if any(bc(w&(rx[j]|z<<8))>2 for j,z in enumerate(V)):continue
        nd=[d[j]+(v>>j&1) for j in range(5)]
        if any(a>b for a,b in zip(nd,gy)):continue
        yield from go(i+1,V+[v],nd)
 yield from go(0,[],[0]*5)
def run(c):
 kind,i,X=c
 Y=trans(X);gx=[4-bc(r)for r in X];gy=[4-bc(r)for r in Y];pc=sum(v*(v-1)//2 for v in gx+gy)
 cp=rowsp(kind,0);cn=rowsp(kind,1);r=list(halves(X,gx,gy,cp,kind,0));s=list(halves(Y,gy,gx,cn,kind,1));ct=Counter();ps=set()
 for (a,ae),(b,be) in product(r,s):
    gs=a[2]+b[2];f=gs.count(1);k=3-f-gs.count(-2)-pc
    if f>2 or max(a[2].count(1),b[2].count(1))>1 or k<0 or max(ae+be)>k or max(sum(ae),sum(be))>3*k:continue
    ct['mid']+=1
    for V in complete(a,b):
       ct['raw']+=1
       if signedfilter(V,k):ps.add(V)
 return sorted(ps),ct
