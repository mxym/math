from itertools import combinations,product
from collections import Counter
from geom import mids,PP,maps,tr,psd,basemat
from frames import reps,visit
bc=int.bit_count
# Case flags: (how many negative-double singletons, neighbor lower zsum bound)
def side(X,pg,ng,sd,lo):
 for B,tr,_,_ in mids(X):
    sg=[2-bc(t)for t in tr]; q=ng+sg
    if min(sg)<-2 or max(sg)>0 or sg.count(-2)>sd:continue
    if any(pg[u^1]+sum(q[j]for j in range(13)if x>>j&1)>-4-lo for u,x in enumerate(B)if pg[u]==2):continue
    yield B,tr,sg
def prep(X,Y):
 gx=[4-bc(t)for t in X];gy=[4-bc(t)for t in Y]
 assert max(gx+gy)<=2 and (gx+gy).count(2) in (2,3)
 mods={}
 for sd,lo in ([(0,-2)] if (gx+gy).count(2)==3 else [(1,-2),(0,-3)]):
    A=list(side(X,gx,gy,sd,lo));B=list(side(Y,gy,gx,sd,lo))
    duo=[(a,b)for a,b in product(A,B)if a[2].count(-2)+b[2].count(-2)==sd]
    if duo:mods[sd,lo]=duo
 return mods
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
            n=sum(bc(v)==2 for v in X+Y);stats['frames'+str(n)]+=1
            ds=prep(X,Y)
            if n==3:
                assert not ds
                continue
            U=set()
            for pairs in ds.values():
                for a,b in pairs: U.update(complete(a,b))
            stats['labeled']+=len(U)
            if not U:continue
            k,j=key(X),key(Y)
            if k in seen or j in seen:continue
            seen.update((k,j))
            g=maps(X,X);t=maps(Y,X) if k==j else []
            N=sorted({canon(b,g,t) for b in U});stats['iso']+=len(N)
            boards.extend(list(b)for b in N if psd(basemat(b)[1]))
    assert stats=={'frames2':545,'frames3':160,'labeled':9989,'iso':5059},stats
    assert len(boards)==4869
    return boards,stats
