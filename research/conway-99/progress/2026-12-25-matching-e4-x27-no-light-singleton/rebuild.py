from itertools import combinations,product
from collections import Counter
from geom import PP,maps,tr,psd,basemat
from frames import reps,visit
bc=int.bit_count
def sides(X,one):
 V=[x|(1<<(8+i//2))for i,x in enumerate(X)]
 loss=[4-bc(x)for x in X];opt=[list(combinations([v for v in range(5) if v!=i//2],g))for i,g in enumerate(loss)]
 for ww in product(*opt):
    if (sum(4 in w for w in ww)==1)!=one or not any(4 in w for w in ww):continue
    B=[v|sum(1<<(8+j)for j in w)for w,v in zip(ww,V)]
    if any(bc(B[i]&B[j])>2-int(i==j^1)for i,j in combinations(range(8),2)):continue
    tr=[sum((B[i]>>(8+j)&1)<<i for i in range(8))for j in range(5)]
    if any(bc(r)>4 for r in tr) or any(bc(a&b)>2 for a,b in combinations(tr,2)):continue
    yield (B,tr,[2-bc(r)for r in tr])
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
def key(X):
 def sign(p):
    v=[sum((X[p[i]]>>j&1)<<i for i in range(8))for j in range(8)]
    return tuple(sorted(tuple(sorted(v[i:i+2]))for i in (0,2,4,6)))
 return min(sign(p)for p in PP)
def canon(B,G,T):
 Cand=[]
 for mat,gg in ((B,G),(tr(B),T)):
    for rp,cp in gg:
        Cand.append(tuple(sum((mat[i]>>j&1)<<k for k,j in enumerate(cp))for i in rp))
 return min(Cand)


def rebuild():
 stats=Counter();seen=set();boards=[]
 for rep in reps:
  for X,Y in visit(rep):
   stats['frames']+=1
   p=sum(bc(r)==2 for r in X+Y);U=set()
   for a,b in (pair for wh in (True,False)for pair in product(sides(X,wh),sides(Y,not wh))):
    sd=(a[2]+b[2]).count(-2)
    if sd>3 or p+sd>7:continue
    stats['side pairs']+=1;U.update(complete(a,b))
   stats['labeled']+=len(U)
   if not U:continue
   k,j=key(X),key(Y)
   if k in seen or j in seen:continue
   seen.update((k,j));g=maps(X,X);t=maps(Y,X)if k==j else []
   N=sorted({canon(x,g,t)for x in U});stats['iso']+=len(N)
   boards.extend(list(b)for b in N if psd(basemat(b)[1]))
 assert stats=={'frames':1433,'side pairs':10142,'labeled':51786,'iso':23204},stats
 assert len(boards)==13291
 return boards,stats
