"""Exact finite checks of the anchor-affine overlap oracle and stable projection."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

R0=(F(0),F(0))
C0=(R0,R0)
def rr(a): return F(a),F(0)
def radd(a,b): return a[0]+b[0],a[1]+b[1]
def rsc(a,c): return a[0]*c,a[1]*c
def rneg(a): return -a[0],-a[1]
def rsub(a,b): return radd(a,rneg(b))
def rmul(a,b):
    return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def rsign(v):
    a,b=v
    if a==0:return (b>0)-(b<0)
    if b==0 or (a>0)==(b>0):return (a>0)-(a<0)
    u=a*a-2*b*b
    assert u!=0
    return ((a>0)-(a<0))*((u>0)-(u<0))
def cadd(a,b): return radd(a[0],b[0]),radd(a[1],b[1])
def csc(a,c): return rsc(a[0],c),rsc(a[1],c)
def cconj(a): return a[0],rneg(a[1])
def cmul(a,b):
    x,y=a;u,v=b
    return rsub(rmul(x,u),rmul(y,v)),radd(rmul(x,v),rmul(y,u))
def cabs(a):return radd(rmul(a[0],a[0]),rmul(a[1],a[1]))
def csum(seq):
    x=C0
    for z in seq:x=cadd(x,z)
    return x
def ip(a,b):
    return csum(cmul(cconj(u),v) for u,v in zip(a,b) if u!=C0 and v!=C0)
def phaseval(t,v):
    return ((v,R0),(R0,v),(rneg(v),R0),(R0,rneg(v)))[t%4]

def basis(ys):
    B=[];S={0}
    for x in ys:
        if x in S:continue
        S|={u^x for u in S};B.append(x)
    return B
def affine_span(xs):
    if not xs:return frozenset()
    a=min(xs); B=basis([x^a for x in xs]); S={a}
    for b in B:S|={u^b for u in S}
    return frozenset(S)
def phases(B,U):
    triples=[(i,j) for j in range(len(B)) for i in range(j)]
    return sum(c for i,c in enumerate(U[:len(B)]) if B[i])+sum(
        2*c for c,(i,j) in zip(U[len(B):],triples) if B[i] and B[j])

@lru_cache(None)
def atoms(n):
    Q=1<<n; labels=range(Q)
    L={frozenset((0,))}
    for _ in range(n):
        L|={S|{u^a for u in S} for S in L for a in labels if a not in S}
    A={frozenset(x^a for x in S) for S in L for a in labels}
    out=[]
    for S in sorted(A,key=lambda v:(len(v),tuple(sorted(v)))):
        a=min(S); BS=basis(sorted(x^a for x in S));d=len(BS)
        B=basis(BS+[1<<i for i in range(n)])
        for U in product(*([range(4)]*d+[range(2)]*(d*(d-1)//2))):
            data=a,B,d,U
            out.append((S,data,col(n,data,0)))
    return out

def col(n,prep,x):
    a,B,d,U=prep
    c=(F(0),F(1,1<<((d+1)//2))) if d%2 else (F(1,1<<(d//2)),F(0))
    v=[C0]*(1<<n)
    for u in range(1<<d):
        y=(x>>d<<d)|u
        gs=a
        for i,b in enumerate(B):
            if y>>i&1: gs^=b
        q=phases([(u>>i)&1 for i in range(d)],U)+2*((x&u).bit_count()%2)
        v[gs]=phaseval(q,c)
    return v

def mx(values):
    w=R0
    for z in values:
        if rsign(rsub(z,w))>0:w=z
    return w

def q2(q):return ip(q,q)[0]
def good_gap(best,found,eps):
    # sqrt(best) <= sqrt(found)+eps, without extraction of square roots.
    t=rsub(rsub(best,found),rr(eps*eps))
    return rsign(t)<=0 or rsign(rsub(rmul(t,t),rsc(found,4*eps*eps)))<=0

def oracle_check(n,terms,A,eps):
    At=atoms(n)
    q=[csum(csc(At[j][2][i],c) for j,c in terms) for i in range(1<<n)]
    full=mx(cabs(ip(s,q)) for _,_,s in At)
    B=0
    while (1<<B)<(2*A/eps)**2:B+=1
    B=min(n,B)
    h0=eps/(8*(1<<((B+1)//2)))
    found=R0
    excluded=restrictions=0
    supports={S:[] for S,_,_ in At}
    for S,o,s in At:supports[S].append(s)
    for a,c in terms:
        Pa=At[a][1]
        q0=[ip(col(n,Pa,x),q) for x in range(1<<n)]
        assert q2(q)==q2(q0)
        heavy={x for x,v in enumerate(q0) if rsign(rsub(cabs(v),rr(h0*h0)))>0}
        excluded+=(1<<n)-len(heavy)
        X={affine_span(t) for d in range(1,min(B+1,len(heavy))+1)
          for t in _combs(heavy,d)}
        for S in X:
            if not S: continue
            z=mx(cabs(ip(v,q0)) for v in supports[S])
            found=mx((found,z))
        Ctest=At[:min(70,len(At))]
        for S,o,v in Ctest:
            if len(S)>1<<B:continue
            T=affine_span(S&heavy)
            if T and T!=S:
                u=[c if j in T else C0 for j,c in enumerate(v)]
                a0=cabs(ip(v,q0));a1=cabs(ip(u,q0))
                nrm=F(len(T),len(S))
                assert good_gap(a0,rsc(a1,1/nrm),eps/8)
                restrictions+=1
    assert good_gap(full,found,eps)
    return excluded,restrictions

def _combs(A,k):
    from itertools import combinations
    return combinations(sorted(A),k)

def conv_checks(rng):
    cnt=0
    for _ in range(120):
        q=tuple(F(rng.randrange(-50,51),13) for _ in range(2))
        u=tuple(F(rng.randrange(-50,51),13) for _ in range(2))
        box=tuple(F(rng.randrange(1,9),6) for _ in range(2))
        def norm(v):return sum(x*x for x in v)
        def dist(x,y):return norm(tuple(a-b for a,b in zip(x,y)))
        def clamp(x):return tuple(max(-a,min(a,b)) for a,b in zip(box,x))
        a,b=clamp(q),clamp(u)
        assert dist(a,u)<=dist(q,u)+dist(b,u)
        z=(F(0),F(0))
        eta=F(0)
        C2=sum(x*x for x in box)
        for it in range(55):
            w=tuple(c if p>=t else -c for p,t,c in zip(q,z,box))
            gam=F(2,it+2)
            z=tuple((1-gam)*p+gam*v for p,v in zip(z,w))
            gap=(dist(z,q)-dist(a,q))/2
            assert gap>=dist(z,a)/2
            assert gap<=eta+8*C2/F(it+3)
            cnt+=1
    return cnt

def main():
    r=Random(71062)
    assert len(atoms(1))==6 and len(atoms(2))==60 and len(atoms(3))==1080
    excluded=restr=0
    instances=0
    for n,k in ((1,5),(2,10),(3,5)):
        N=len(atoms(n))
        for _ in range(k):
            q=[(r.randrange(N),F(r.randrange(1,4),6)),
               (r.randrange(N),F(r.choice((1,2)),2000)),
               (r.randrange(N),F(-r.choice((1,2)),13))]
            A=sum(abs(c) for _,c in q)+1
            a,b=oracle_check(n,q,A,F(1,4))
            excluded+=a;restr+=b;instances+=1
    assert excluded>0 and restr>0
    print("PASS",instances,"all-atom maxima / anchor searches;",
          excluded,"pruned coordinates;",restr,"proper affine restrictions;",
          conv_checks(r),"exact conditional-gradient / projection steps")
if __name__=="__main__":
    main()
