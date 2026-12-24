"""All normalized real C8 x three cube frames, and the saturated alternating colors.
No assertion of graph realization; only relabelings and necessary contacts are used.
"""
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
    o=make(4)
    if not o:return
    tr=transrows(NN)
    for a,d in o:
        if 12+sum((L[v]&a).bit_count() for v in ids(a))//2!=20:continue
        if a!=min(maskorbit(w,a,NN)):continue
        H=twincube(w,a,d,L,NN,tr)
        print(w,hex(a),H,flush=True)
    return Counter(),[]
from functools import lru_cache
def transrows(NN):
    z=[(1<<i,1<<(4+j)) for i in range(4) for j in range(4)]
    bal=[0]+[x|y for x,y in z]
    rows=[h|j<<8|k<<16 for h,j,k in product(bal,repeat=3)]
    rows+=[(1<<i)|(1<<(8+j))|(1<<(16+k)) for st in (0,4) for i,j,k in product(range(st,st+4),repeat=3)]
    # no two core sites may receive an additional common neighbor if already full on core
    badpair=tuple((1<<v)|(1<<t) for v,t in combinations(R,2) if (NN[v]&NN[t]).bit_count()>=2-((NN[v]>>t)&1))
    return [m for m in rows if not any((m&z)==z for z in badpair)]


def permute(p,m):return field(p[i] for i in ids(m))
@lru_cache(None)
def autos(w):
    D=matches(w); out=[]
    for tau in permutations(range(3)):
        for f in (0,1):
            for pi0 in P:
                ff=[pi0]
                for j in (1,2):
                    V=P[D[tau[0],tau[j]][f]];U=P[D[0,j][0]]
                    vv=[0]*4
                    for x in range(4):vv[U[x]]=V[pi0[x]]
                    ff.append(vv)
                pm=tuple(tau[i//8]*8+4*((i%8//4)^f)+ff[i//8][i%4] for i in R)
                if all(P[D[tau[i],tau[j]][s^f]][ff[i][u]]==ff[j][P[D[i,j][s]][u]] for i,j in combinations(range(3),2) for s in (0,1) for u in range(4)):out.append(pm)
    assert out
    return out
def maskorbit(w,a,NN):
    aa=autos(w)
    assert all(permute(pm,NN[x])==NN[pm[x]] for pm in aa for x in R)
    return set(permute(pm,a) for pm in aa)



def twincube(w,a,d,L,NN,tr):
    pp=a^S
    i=next(i for i in range(3) if sum((L[x]&a).bit_count() for x in ids(a&(255<<8*i)))==4)
    Tm=a&(255<<8*i)
    # switch one of the original two nonedge pairs in the e=2 cube: the 2+2 old pairs are uniquely determined by their missing edges.
    cc0={x:next(j for j in ids(Tm) if ((x%8//4)!=(j%8//4)) and not NN[x]>>j&1) for x in ids(Tm)}
    ablist=[(x,cc0[x]) for x in ids(Tm) if x%8>=4]
    (a0,b0),(c0,d0)=ablist
    masks=[(1<<a0)|(1<<b0),(1<<c0)|(1<<d0)]
    choices=[[m for m in tr if m&Tm==p] for p in masks]
    B=[[(x,y) for x,y in combinations_with_replacement(vs,2) if x&y==p] for p,vs in zip(masks,choices)]
    # x,y may be twins on frame only (same two marks), hence repetitions must be included.
    if not all(B):return 0
    D0=[d[v] if not(pp>>v&1) else 0 for v in R];D1=[d[v] if pp>>v&1 else 0 for v in R];hn=Counter();used=set()

    for Y in B[0]:
        for Z in B[1]:
            WW=Y+Z
            if any((sum((m>>j&1)*(m>>k&1) for m in WW) + (NN[j]&NN[k]).bit_count() > 2-((NN[j]>>k)&1)) for j,k in combinations(R,2)):continue
            for ch in (0,1):
                N=list(NN)+list(WW)
                for j,m in enumerate(WW):
                    N[24+j]|=1<<(24+((j^2)^ch))
                    for k in ids(m):N[k]|=1<<(24+j)
                if any((N[j]&N[k]).bit_count()>2-(N[j]>>k&1) for j,k in combinations(range(28),2)):continue
                # Any vertex outside the alternate explicit cube sees at most one of each of its intrinsic signs; equivalent to known same-shore codegree saturation.
                hn['paircompat']+=1
                # Each of 4 rows has known old 026 signed balance at zero; determine feasible X pair counts and 30-site PSD.
                sgn=[(m&(a^255)&pp).bit_count()-(m&(a^255)&~pp).bit_count() for m in WW]
                # Constraints on external contact quotas from existing true 026 original.
                direct=[]
                for j,m in enumerate(WW):
                    r=sgn[j]
                    opts=[]
                    for x in range(8):
                        y=x+r
                        if not 0<=y<=7 or x+y+N[24+j].bit_count()>14:continue
                        if any((N[24+j]&N[k]).bit_count()+max(0,D0[k]+x-7)+max(0,D1[k]+y-7)>2-(m>>k&1) for k in R):continue
                        opts.append((x,y))
                    direct.append(opts)
                if all(direct):
                    used.add(WW+(ch,))
    assert hn['paircompat']==len(used)==32,(w,hex(a),hn,len(used))
    if used:
        au=[pp for pp in autos(w) if permute(pp,a)==a]
        def obj(z):return min(tuple(sorted(tuple(sorted([permute(pp,z[t]),permute(pp,z[2+(t^z[4])])])) for t in range(2))) for pp in au)
        bc={}
        for z in sorted(used):bc.setdefault(obj(z),z)
        print('ORB',w,hex(a),len(bc),flush=True)
        for ba in bc.values():
            sslist=(-1,) if (a,tuple(ba),-1) in certs else (0,1)
            for which in sslist:
                sol=pairlp(a,d,NN,tr,ba,which)
                assert isinstance(sol,tuple)
                ncert.append(sol)
    return len(used)

import json,base64,zlib
ncert=[]
from pathlib import Path
certs={(a,tuple(z),s):(neg,cols,y) for a,z,s,neg,cols,y in json.loads((Path(__file__).with_name('prices.json')).read_text())}
assert len(certs)==114
def pairlp(a,d,NN,tr,lbl,which):
    WW=lbl[:4];ch=lbl[4];ss=a^S;n=28
    NN=tuple(NN)
    N=list(NN)+list(WW)
    for j,m in enumerate(WW):
        N[24+j]|=1<<(24+((j^2)^ch))
        for k in ids(m):N[k]|=1<<(24+j)
    DD=[[d[i] if bool(ss>>i&1)==bool(s) else 0 for i in R]+[0]*4 for s in (0,1)]
    hh=lambda m:4-(m&(a^255)).bit_count()
    def sg(m):return (m&ss&(a^255)).bit_count()-(m&~ss&(a^255)).bit_count()
    if which>=0:
        core=next(255<<8*i for i in range(3) if sum((NN[v] & a & (255<<8*i)).bit_count() for v in ids(a&(255<<8*i)))==4)
        M=a&core
        ls=[(v,next(j for j in ids(M) if bool(j%8//4)!=bool(v%8//4) and not NN[v]>>j&1)) for v in ids(M) if v%8>=4]
        (a0,b0),(c0,d0)=ls
        # z' = z - d_X + d_Y, either changing a or changing b
        X,Y=[(a0,d0),(c0,b0)][which]
        Wmask=M|15<<24
        old=[(-2 if S>>k&1 else 2) if M>>k&1 else (-1 if S>>k&1 else 1) if core>>k&1 else (1 if S>>k&1 else -1) if not (a>>k&1) else 0 for k in range(24)]+[0]*4
        target=[v+int(N[k]>>X&1)-int(N[k]>>Y&1)-3*(k==X)+3*(k==Y) for k,v in enumerate(old)]
        assert sorted(target[k] for k in ids(M))==[-2,-2,2,2] and all(abs(target[k])==1 for k in range(24,28))
        perm=[(v//2 if (M>>k&1) else -v if k>=24 else v) for k,v in enumerate(target)]
        if any(perm[k] and perm[k]==perm[j] and (N[k]>>j&1) and not(Wmask>>k&1 and Wmask>>j&1) for k,j in combinations(range(28),2)):return 'early'
        # Actual old X0 positive and X1 negative. The positive X0 points deleted by z' are exactly the two neighbours of Y (negative z double); ditto X and X1.
        def oldx(s,p,w,known=None):
            co=Y if s==0 else X
            q=p[s]
            # All such X-s neighbours must lie in the old neighbourhood of co.
            if known==co:return True
            return q <= 2-int(w>>co&1)-(w&N[co]).bit_count()
        def refok(m,ell,t,p):
            w=m|ell<<24; v=(1 if t==0 else -1 if t==1 else 0)+int(w>>X&1)-int(w>>Y&1)
            if abs(v)>1:return False
            if not v:return True
            if any(perm[j]==v for j in ids(w)):return False
            return oldx(int(v<0),p,w)
    rr={};rhs=[];sz=0;totalrows=0
    neg,num,encoded=certs.pop((a,tuple(lbl),which))
    yy=json.loads(zlib.decompress(base64.b85decode(encoded)).decode())
    assert all(type(v) is int for v in yy)
    def put(k,v):rr[k]=len(rhs);rhs.append(v)
    def add(ob):
        nonlocal sz
        assert sum(yy[rr[k]]*v for k,v in ob)>=0,(a,lbl,sz)
        sz+=1
    for t in range(3):put(('n',t),7 if t<2 else 57)
    for z in range(4):put(('pin',z),1)
    for s in range(2):
        put(('ox',s),98-20-sum(DD[s]));put(('pp',s),42-sum(t*(t-1)//2 for t in DD[s]))
        for j in range(28):
            put(('dj',s,j),DD[s][j])
            put(('mp',s,j),14-DD[s][j]-sum(DD[s][k] for k in ids(N[j])))
    put('pq',98-20)
    for j in range(28):put(('do',j),14-N[j].bit_count()-DD[0][j]-DD[1][j])
    for j,k in combinations(range(28),2):put(('mm',j,k),2-(N[j]>>k&1)-(N[j]&N[k]).bit_count())
    if min(rhs)<0:return 'base'
    # Two known codegree masks per named vertex; cache the exact scalar
    # overlap inequalities for each possible pair of X-neighbour counts.
    ban=[field(j for j in range(i) if (N[i]&N[j]).bit_count()>=2-(N[j]>>i&1)) for i in range(n)]
    paid={(p,q):tuple(max(0,DD[0][i]+p-7)+max(0,DD[1][i]+q-7) for i in range(n)) for p in range(8) for q in range(8)}
    lastword= -1;cv=();pop=0
    def pp(m,p,ell,t):
        nonlocal lastword,cv,pop
        w=m|ell<<24
        if w!=lastword:
            lastword=w; pop=w.bit_count()
            if any(ban[i]&w for i in ids(w)):cv=None
            else:cv=tuple(2-(w>>i&1)-(w&h).bit_count()for i,h in enumerate(N))
        if cv is None or pop+sum(p)>14:return False
        return all(b<=c for b,c in zip(paid[tuple(p)],cv))
    for z,m in enumerate(WW):
        j=24+z
        for x in range(8):
            y=x+sg(m)
            if not 0<=y<=7 or N[j].bit_count()+x+y>14:continue
            if any((N[j]&N[k]).bit_count()+max(0,DD[0][k]+x-7)+max(0,DD[1][k]+y-7)>2-(N[j]>>k&1) for k in R):continue
            if which>=0 and not oldx(int(perm[j]<0),(x,y),N[j],j):continue
            ob=[(('pin',z),1),('pq',x*y),(('do',j),x+y)]
            for s,v in enumerate((x,y)):
                ob+=[(('dj',s,j),-v),(('mp',s,j),v),(('ox',s),v),(('pp',s),v*(v-1)//2)]
                ob +=[(('mp',s,k),v) for k in ids(N[j])]
            add(ob)
    for m in tr:
        for t in range(3):
            if t<2:
                if m&~field(k for k in R if DD[t][k]) or not 1<=hh(m)<=4:continue
                vals=[(0,hh(m)) if t==0 else (hh(m),0)]
            else:vals=[(x,x+sg(m)) for x in range(8) if 0<=x+sg(m)<=7]
            for ell in range(16):
                w=m|ell<<24;I=list(ids(w))
                for p in vals:
                    if which>=0 and not refok(m,ell,t,p):continue
                    if not pp(m,p,ell,t):continue
                    ob=[(('n',t),1),('pq',p[0]*p[1])]
                    ob +=[(('mm',i,j),1) for i,j in combinations(I,2)]
                    ob +=[(('dj',t,i) if t<2 else ('do',i),1) for i in I]
                    for s,v in enumerate(p):
                        if t==2:ob.append((('ox',s),v))
                        ob.append((('pp',s),v*(v-1)//2));ob +=[(('mp',s,k),v) for k in I]
                    add(ob)
    b=sum(v*t for v,t in zip(yy,rhs))
    assert len(yy)==len(rhs) and sz==num and b==neg<0
    return sz,b
from itertools import combinations_with_replacement
D={(p,q,r,mul[p][s]) for p,q,r,s in product(range(24),four,four,four)}
ans=Counter();K=[]
while D:
    w=min(D);o=orbit(w);assert o<=D;D-=o
    x=ck(w)
    if x:
        a,k=x;ans.update(a);K+=k
        print(w,a,len(k),flush=True)
assert not certs and len(ncert)==114
print('PASS',len(ncert), min(x for x,_ in ncert),max(x for x,_ in ncert), max(b for x,b in ncert))
