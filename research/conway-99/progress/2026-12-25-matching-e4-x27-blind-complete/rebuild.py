from itertools import combinations,product
from collections import Counter
from geom import mids,PP,maps,tr,psd,basemat
from frames import reps,visit
bc=int.bit_count
def violation(z,d):return max(-z,z-d,0)
def midswept(X,pg,ng):
 for B,tr,_,_ in mids(X):
    s=[2-bc(r)for r in tr];q=ng+s
    if min(s)<-2 or max(s)>0:continue
    t=[6-4*pg[i]-pg[i^1]-sum(q[j]for j in range(13)if r>>j&1)for i,r in enumerate(B)]
    exc=list(map(lambda t:violation(t,8),t))
    yield ((B,tr,s),exc)
def md(B):
 G=[sum((r>>j&1)<<i for i,r in enumerate(B))for j in range(13)]
 A=[r<<13|(1<<(i^1)if i<8 else 0)for i,r in enumerate(B)]+[r|(1<<(13+(i^1)))if i<8 else r for i,r in enumerate(G)]
 e=255|255<<13
 g=[3*((e>>i)&1)+2-bc(r&e)for i,r in enumerate(A)];k=3-sum(abs(a)==2 for a in g)
 s=[6-4*g[i]-sum(g[j]for j in range(26)if r>>j&1)for i,r in enumerate(A)]
 d=[14-bc(r)for r in A]
 # a singleton sees d1=-g_i height-one sites, each m>=1;
 # all negative m costs count only at non-height-one sites.
 lo=[max(-g[i],0) if i%13>=8 else 0 for i in range(26)]
 exc=[max(lo[i]-s[i],s[i]-d[i],0)for i in range(26)]
 return max(exc)<=k and max(sum(exc[:13]),sum(exc[13:]))<=2*k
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
            L=[4-bc(r)for r in X];R=[4-bc(r)for r in Y];p=(L+R).count(2);stats['frames'+str(p)]+=1
            V=set()
            for (a,le),(b,re) in product(midswept(X,L,R),midswept(Y,R,L)):
                k=3-p-(a[2]+b[2]).count(-2)
                if k<0 or max(le+re)>k or max(sum(le),sum(re))>2*k:continue
                for v in complete(a,b):
                    stats['raw']+=1
                    if md(v):V.add(v)
            stats['directed'+str(p)]+=len(V)
            if not V:continue
            k,j=key(X),key(Y)
            if k in seen or j in seen:continue
            seen.update((k,j));g=maps(X,X);t=maps(Y,X) if k==j else []
            vs=sorted({canon(v,g,t)for v in V});stats['iso']+=len(vs)
            z=[list(v)for v in vs if psd(basemat(v)[1])];stats['PSD'+str(p)]+=len(z);boards+=z
    assert stats['frames0']==167 and stats['frames1']==546 and stats['raw']==41283
    assert stats['directed0']==19047 and stats['directed1']==21080 and stats['PSD0']==7603 and stats['PSD1']==9927
    return boards,stats
