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
        ee=12+sum((L[v]&a).bit_count() for v in ids(a))//2;nwords[ee]+=1
        if ee!=21:continue
        orbit=maskorbit(w,a,NN)
        if min(orbit)!=a:continue
        H=q4lp(w,a,d,L,NN,tr)
        print("CASE",w,hex(a),len(orbit),H[:3],flush=True)
        coverage[1]+=1;coverage[2]+=len(orbit);verified.add(str((w,a)))
    return Counter(),[]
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
import base64,zlib,json
prices=json.loads(zlib.decompress(base64.b64decode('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')))
verified=set(); coverage=Counter(); nwords=Counter()


def q4lp(w,a,d,L,NN,tr):
    posperm=a^S; Dsign=[tuple(d[i] if bool(posperm>>i&1)==bool(s) else 0 for i in R) for s in (0,1)]
    # X_s is indexed by the sign of its permitted core neighbors. Its own sign is opposite s.
    EE=12+sum((L[v]&a).bit_count() for v in ids(a))//2
    pools=[]
    for s in (0,1):
        poss=field(v for v in R if Dsign[s][v])
        ms=[m for m in tr if not m&~poss and max((m&(a^(255<<8*i))).bit_count() for i in range(3))<=3]
        ms=[m for m in ms if all((m&NN[v]).bit_count()<=2-((m>>v)&1) for v in R)]
        pools.append(ms)
    rhs=[];row={}
    def put(k,v):row[k]=len(rhs);rhs.append(v)
    put('X0',7);put('X1',7);put('O',61)
    for i in R:
        put(('nc',i),9-d[i])
    for s in (0,1):
        put(('nx',s),98-EE-sum(Dsign[s]))
        for i in R:
            put(('xc',s,i),Dsign[s][i])
            put(('pc',s,i),14-Dsign[s][i]-sum(Dsign[s][j] for j in ids(NN[i])))
        put(('px',s),42-sum(t*(t-1)//2 for t in Dsign[s]))
    put('pxn',98-EE)
    for i,j in combinations(R,2):put(('cc',i,j),2-((NN[i]>>j)&1)-(NN[i]&NN[j]).bit_count())
    y=prices[str((w,a))]
    assert len(y)==len(rhs)
    sz=0; mn=None
    def add(ob):
        nonlocal sz,mn
        val=sum(v*y[row[k]] for k,v in ob)
        assert val>=0,(w,a,sz,val)
        mn=val if mn is None else min(mn,val)
        sz+=1
    for s in (0,1):
        for m in pools[s]:
            h=4-(m&(a^255)).bit_count(); I=list(ids(m))
            ob=[('X'+str(s),1),(('px',1-s),h*(h-1)//2)]
            ob +=[(('cc',i,j),1) for i,j in combinations(I,2)]
            ob +=[(('xc',s,i),1) for i in I]+[(('pc',1-s,i),h) for i in I]
            add(ob)
    nx=sz
    for m in tr:
        I=list(ids(m))
        # X_0 has positive source sign, X_1 negative. Need x0-x1 plus signed sum on represented source's core zero.
        pop=(m&(a^255)&posperm).bit_count();neg=(m&(a^255)&~posperm).bit_count()
        cc=[(m&NN[v]).bit_count() for v in R]
        for x0 in range(8):
            x1=x0+pop-neg
            if not 0<=x1<=7 or len(I)+x0+x1>14:continue
            if any(cc[i]+max(0,Dsign[0][i]+x0-7)+max(0,Dsign[1][i]+x1-7)>2-((m>>i)&1) for i in R):continue
            if not all((m&(a^(255<<8*i))&posperm).bit_count()-(m&(a^(255<<8*i))&~posperm).bit_count()==pop-neg for i in range(3)):raise AssertionError
            ob=[('O',1),(('nx',0),x0),(('nx',1),x1),(('px',0),x0*(x0-1)//2),(('px',1),x1*(x1-1)//2),('pxn',x0*x1)]
            ob +=[(('nc',i),1) for i in I]+[(('pc',0,i),x0) for i in I]+[(('pc',1,i),x1) for i in I]+[(('cc',i,j),1) for i,j in combinations(I,2)]
            add(ob)
    rhsvalue=sum(r*s for r,s in zip(rhs,y)); assert rhsvalue<0
    return mn,sz,rhsvalue
D={(p,q,r,mul[p][s]) for p,q,r,s in product(range(24),four,four,four)}
ans=Counter();K=[]
while D:
    w=min(D);o=orbit(w);assert o<=D;D-=o
    x=ck(w)
    if x:
        a,k=x;ans.update(a);K+=k
        print(w,a,len(k),flush=True)
print(ans,'final survivors',len(K),flush=True)

assert len(verified)==len(prices)==coverage[1]==10 and coverage[2]==32
assert nwords=={20:8,21:32,22:8}
print('PASS: 32 physical q4 masks, 10 exact prices',nwords)
