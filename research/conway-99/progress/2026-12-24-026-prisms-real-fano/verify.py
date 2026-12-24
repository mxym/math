"""Exact integer certificate: Fano moves on independent-shore 026 triangles. Usage: python3 -I verify.py q1-3 (or q4). No oracle or third-party dependencies."""
from itertools import permutations, product, combinations
from collections import Counter
P=list(permutations(range(4)))
index={p:i for i,p in enumerate(P)}
mul=[[index[tuple(a[b[k]] for k in range(4))] for b in P] for a in P]
inv=[next(j for j in range(24) if mul[i][j]==0) for i in range(24)]
four=[i for i,p in enumerate(P) if len({0,p[0],p[p[0]],p[p[p[0]]]})==4]
def matches(w):
    p,q,r,s=w; a={}
    for (i,j),(u,v) in zip(((0,1),(0,2),(1,2)),((0,q),(0,r),(p,s))):
        a[i,j]=u,v;a[j,i]=inv[u],inv[v]
    return a
def orbit(w):
    a=matches(w); out=set()
    for i,j,k in permutations(range(3)):
        for f in (0,1):
            U,V=a[i,j][f],a[i,k][f]
            z=(mul[inv[V]][mul[a[j,k][f]][U]],mul[inv[U]][a[i,j][1-f]],
               mul[inv[V]][a[i,k][1-f]],mul[inv[V]][mul[a[j,k][1-f]][U]])
            for g in range(24):
                out.add(tuple(mul[g][mul[x][inv[g]]] for x in z))
    return out

def field(b):
    return sum(1<<j for j in b)

def ids(m):
    while m: b=m&-m; yield b.bit_length()-1; m-=b
S=0x0f0f0f; A=2**24-1; R=range(24)
def ck(w):
    nb=[0]*24
    L=[field(8*(i//8)+j for j in range(8) if j//4!=i%8//4 and j%4!=i%4) for i in R]
    for (i,j),pp in matches(w).items():
        for s,rr in enumerate(pp):
            for a,b in enumerate(P[rr]):nb[8*i+4*s+a]|=1<<(8*j+4*s+b)
    NN=[a|b for a,b in zip(L,nb)]
    local={q:[field(x) for x in combinations(range(8),q) if q!=3 or 0<(field(x)&15).bit_count()<3] for q in (1,2,3,4)}
    def make(q):
        tr=[{g:sum(nb[a+8*i] for a in ids(g)) for g in local[q]} for i in range(3)]
        out=[]
        for a in local[q]:
            for b in local[q]:
                if tr[0][a]&b<<8:continue
                z=a|b<<8;forb=tr[0][a]|tr[1][b]
                for c in local[q]:
                    if forb&c<<16:continue
                    m=z|c<<16
                    d=tuple(3-(L[v]&m).bit_count() if m>>v&1 else 1+(L[v]&m).bit_count()-(nb[v]&m).bit_count() for v in R)
                    if min(d)>=0:out.append((m,d))
        return out
    keep=[];stats=Counter()
    if mode=='q1-3':
        src=make(3); dst=dict(make(1))
        def boards():
            for a,d in src:
                for xyz in product(*(tuple(ids(a&(255<<8*i))) for i in range(3))):
                    b=field(xyz)
                    if b in dst:yield 1,a,d,b,dst[b]
    else:
        src=make(4)
        if not src:return
        def boards():
            for q in (3,4):
                for b,dd in (src if q==4 else make(q)):
                    for a,d in src:
                        if a!=b:yield q,a,d,b,dd
    for q,a,d,b,dd in boards():
        g=a^b; pos=g&(a^S);neg=g^pos;G=(pos,neg)
        stats[q,'start']+=1
        # Each intrinsic/Fano sign cell ≤1. Each Fano shore separately has the same signed intrinsic mass in each cube.
        if not all(max(s:=[(z>>(8*i+lane)&15).bit_count() for i in range(3) for lane in (0,4)])<=1 and len(set(s[2*i]-s[2*i+1] for i in range(3)))==1 for z in G):continue
        stats[q,'cells']+=1
        if any(NN[v]&z for z in G for v in ids(z)):continue
        if any(any((NN[v]&z).bit_count()>1 for z in G) for v in ids(A^g)):continue
        if any((NN[v]&opp).bit_count()>4 for z,opp in (G,G[::-1]) for v in ids(z)):continue
        stats[q,'visible']+=1
        # Real Fano supports induce a sub-incidence matrix of the Fano complement (dot=1 over F2^3).
        if not extendable(NN,pos,neg):continue
        stats[q,'embed']+=1
        ncases=joint(NN,nb,q,a,b,d,dd,pos,neg)
        stats[q,'nonempty-row-products']+=ncases
        keep.append((q,pos.bit_count(),neg.bit_count()))
    return stats,keep

from functools import lru_cache
@lru_cache(None)
def embpat(c,r,words):
    if c>r:raise ValueError
    for vals in permutations(range(1,8),c):
        ctr=Counter(sum((x&v).bit_count()%2<<j for j,v in enumerate(vals)) for x in range(1,8))
        if all(ctr[k]>=n for k,n in Counter(words).items()):return True
    return False
def extendable(NN,p,n):
    if p.bit_count()>n.bit_count():p,n=n,p
    if n.bit_count()>7:return False
    pp=list(ids(p))
    mat=tuple(sorted(sum(((NN[w]>>v)&1)<<i for i,v in enumerate(pp)) for w in ids(n)))
    return embpat(len(pp),n.bit_count(),mat)

def embeddings(NN,pos,neg):
    pp=list(ids(pos)); nn=list(ids(neg))
    pats=[sum(((NN[v]>>u)&1)<<j for j,u in enumerate(pp)) for v in nn]
    matrix=lambda x,vals: sum((x&y).bit_count()%2<<i for i,y in enumerate(vals))
    for pv in permutations(range(1,8),len(pp)):
        # ordered rank-increasing positive subsequence may be put into standard basis by GL(3,2)
        span={0};rk=0;ok=True
        for x in pv:
            if x in span:continue
            if x!=(1<<rk):ok=False;break
            span|={i^x for i in span};rk+=1
        if not ok:continue
        opts=[[x for x in range(1,8) if matrix(x,pv)==k] for k in pats]
        for nv in product(*opts):
            if len(set(nv))==len(nv):yield list(zip(pp,pv))+[(u,8+x) for u,x in zip(nn,nv)]

def transrows(NN):
    z=[(1<<i,1<<(4+j)) for i in range(4) for j in range(4)]
    bal=[0]+[x|y for x,y in z]
    rows=[h|j<<8|k<<16 for h,j,k in product(bal,repeat=3)]
    rows+=[(1<<i)|(1<<(8+j))|(1<<(16+k)) for st in (0,4) for i,j,k in product(range(st,st+4),repeat=3)]
    # no two core sites may receive an additional common neighbor if already full on core
    badpair=tuple((1<<v)|(1<<t) for v,t in combinations(R,2) if (NN[v]&NN[t]).bit_count()>=2-((NN[v]>>t)&1))
    return [m for m in rows if not any((m&z)==z for z in badpair)]

def joint(NN,nb,q,a,b,d,dd,pos,neg):
    if not hasattr(joint,'tab'):joint.tab={}
    key=tuple(NN)
    if key not in joint.tab:joint.tab[key]=transrows(NN)
    extrows=joint.tab[key]
    J=(a^255,b^255); G=pos|neg; pperm=a^S; nperm=b^S
    F=list(range(1,8))+list(range(9,16))
    fn={v:{w for w in F if (w>>3)!=(v>>3) and (w&v&7).bit_count()%2} for v in F}
    count=0
    for emb in embeddings(NN,pos,neg):
        ij={v:c for c,v in emb}; K=set(ij);X=[v for v in F if v not in K]
        ep=[v for v in X if v<8];en=[v for v in X if v>=8]
        # row for each exterior g vertex depends only on old/new membership, plus assigned exterior-neighbor budget below.
        opts={}
        for v in X:
            x=field(ij[w] for w in K&fn[v]); posv=(v<8)
            for old in (0,1):
                poss=A^(pperm if posv else A^pperm) if old else (nperm if posv else A^nperm)
                # old external points can only see core opposite old-permanent; if fresh points, opposite to fresh permanent.
                forbidden=field(t for t in R if (d if old else dd)[t]==0)
                masks=[m for m in extrows if m&G==x and not(m&~poss or m&forbidden)]
                # All same-shore Fano pairs already have 2 common neighbors in their true Fano.
                for v0 in K:
                    t=ij[v0]
                    if v0>>3==v>>3:masks=[m for m in masks if not(m&NN[t]&~G)]
                    else:masks=[m for m in masks if (m&NN[t]).bit_count()<=2-((m>>t)&1)]
                opts[v,old]=masks
        for pp in (3,4):
            op=pp-(pos&J[0]).bit_count();on=7-pp-(neg&J[0]).bit_count()
            if not 0<=op<=len(ep) or not 0<=on<=len(en):continue
            for opx,onx in product(combinations(ep,op),combinations(en,on)):
                olds=set(opx+onx)
                if not all(opts[v,v in olds] for v in X):continue
                domains={}
                for v in X:
                    old=v in olds; mask=a if old else b
                    left=4-len(fn[v]&(olds if old else set(X)-olds))
                    domains[v]=[m for m in opts[v,old] if max((m&(mask^(255<<8*i))).bit_count() for i in range(3))<=left]
                if not all(domains.values()):continue
                count+=1
                def solve():
                    p0=field(t for t in R if NN[t]&pos)&~G
                    n0=field(t for t in R if NN[t]&neg)&~G
                    can={}
                    for v in X:
                        old=v in olds
                        seen=p0 if v<8 else n0
                        dr={}
                        for m in domains[v]:
                            t=m&~G
                            if t&seen:continue
                            cap=tuple(2-((m>>i)&1)-(m&NN[i]).bit_count() for i in R)
                            if min(cap)<0:continue
                            dr[m]=tuple(sum(1<<i for i,x in enumerate(cap) if x==c) for c in (0,1,2))
                        if not dr:return False
                        can[v]=dr
                    nn={}
                    for v in X:
                        for w in X:
                            if v==w:continue
                            overlap=0 if (v<8)==(w<8) else 2-int(w in fn[v])
                            nn[v,w]={m:set(n for n in can[w] if (n&m&~G).bit_count()<=overlap and
                                (w not in fn[v] or not(n&can[v][m][0] or m&can[w][n][0]))) for m in can[v]}
                    # domains packed in sets, prune incompatible pairs in both directions
                    dom={v:set(can[v]) for v in X}
                    def ac(dom):
                        while True:
                            ch=False
                            for v,ss in dom.items():
                                nss={m for m in ss if all(nn[v,w][m]&ts for w,ts in dom.items() if w!=v)}
                                if not nss:return False
                                if len(nss)<len(ss):dom[v]=nss;ch=True
                            if not ch:return True
                    if not ac(dom):return False
                    def rec(dom,sel,p,n):
                        if not dom:return p==n
                        upp=p;unn=n
                        for v,ss in dom.items():
                            un=0
                            for m in ss:un|=m
                            if v<8:upp|=un
                            else:unn|=un
                        if ((p&~unn)|(n&~upp))&~G:return False
                        v=min(dom,key=lambda w:len(dom[w]))
                        for m in dom[v]:
                            sel[v]=m
                            if not any(any((z&NN[i]).bit_count()+sum((s>>i)&1 for w,s in sel.items() if w in fn[v0])>2-((z>>i)&1) for i in R) for v0,z in sel.items()):
                                if not any(sum((s>>i)&1 for w,s in sel.items() if (w in olds)==old)>(d if old else dd)[i] for i in R for old in (0,1)):
                                    nxt={w:ss&nn[v,w][m] for w,ss in dom.items() if w!=v}
                                    if all(nxt.values()) and rec(nxt,sel,p|(m&~G) if v<8 else p,n if v<8 else n|(m&~G)):
                                        return True
                            del sel[v]
                        return False
                    return rec(dom,{},p0,n0)
                assert not solve(), (q,a,b,pos,neg,emb,pp,opx,onx)
    return count

import sys
mode=sys.argv[1] if len(sys.argv)>1 else 'q1-3'
assert mode in ('q1-3','q4')
D={(p,q,r,mul[p][s]) for p,q,r,s in product(range(24),four,four,four)}
ans=Counter();K=[]
while D:
    w=min(D);o=orbit(w);assert o<=D;D-=o
    x=ck(w)
    if x:
        a,k=x;ans.update(a);K+=k
        print(w,a,len(k),flush=True)
print('covered',ans,Counter(K),flush=True)
if mode=='q1-3':
    assert [ans[1,x] for x in ('start','cells','visible','embed','nonempty-row-products')]==[213956,73888,3203,1035,283]
    assert Counter(K)=={(1,3,3):1035}
else:
    assert [ans[3,x] for x in ('start','cells','visible','embed')]==[19800,1924,50,50]
    assert [ans[4,x] for x in ('start','cells','visible','embed')]==[336,96,96,96]
    assert Counter(K)=={(4,3,3):96,(3,2,3):38,(3,3,0):12}
    assert ans[3,'nonempty-row-products']==11080 and ans[4,'nonempty-row-products']==1184
print(mode,'all candidate Fano extensions impossible. PASS',flush=True)
