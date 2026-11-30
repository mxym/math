"""Exact physical cross-layer pivot scales and cubic/quantum gap regressions."""
if not __debug__:
    raise RuntimeError("Run in normal Python mode.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random

from verify_factor_fixed_affine_guard_search import ix, odd, out, rank

def masks(n,d):
    return [sum(1<<i for i in R) for r in range(d+1)
            for R in combinations(range(n),r)]

def fresh(allowed,d,rng):
    L=list(allowed)
    P=set()
    for token in masks(len(L),d):
        if rng.randrange(4)==0:
            P.add(sum(1<<L[i] for i in ix(token)))
    return P

def vector(pp,z):
    return sum(out(P,z)<<i for i,P in enumerate(pp))

def rdot(x,y):
    return odd(x&y)

def sign(x):
    return 1-2*x

def pairing(a,b,r,l,rawxy):
    U,V=r+a,r+b
    base=[]
    for X in range(U+b+l):
        row=0
        for Y in range(V+a+l):
            if rawxy(1<<X,1<<Y):
                row|=1<<Y
        base.append(row)
    return rank(base)

def experiment(rng,n,r,a,b):
    l=n-r-a-b
    u,v=r+a,r+b
    # Left x=(t,z), right y=(s,w); a/b residual conservation rows.
    f=fresh(range(b+l),3,rng); g=fresh(range(a+l),3,rng)
    PP=[fresh(range(b+l),2,rng) for _ in range(r)]
    QQ=[fresh(range(a+l),2,rng) for _ in range(r)]
    AX=[rng.randrange(1<<(a+l)) for _ in range(r)]
    BX=[rng.randrange(1<<(b+l)) for _ in range(r)]
    A=lambda y:sum(rdot(p,y)<<i for i,p in enumerate(AX))
    B=lambda x:sum(rdot(p,x)<<i for i,p in enumerate(BX))
    maskR=(1<<r)-1;maskA=(1<<a)-1;maskB=(1<<b)-1
    live=[(0,j) for j in range(b)]+[(1,j) for j in range(a)]
    rng.shuffle(live)
    reserve=rng.randrange(min(len(live),3)+1)
    free=live[:reserve];order=live[reserve:]
    X0=[None]*a;Y0=[None]*b
    known=set(free)
    for side,j in free+order:
        dep=range(b,b+l) if side==1 else range(a,a+l)
        allowed=list(dep)+[i for s,i in known if s!=side]
        P=fresh(sorted(set(allowed)),2,rng)
        (X0 if side==1 else Y0)[j]=P
        known.add((side,j))
    assert None not in X0+Y0
    def dec(j,k):
        return j&maskR,(j>>r)&maskA,j>>u,k&maskR,(k>>r)&maskB,k>>v
    def pure_cross(j,k):
        U,T,x,V,S,y=dec(j,k)
        # Extra pair-to-data edges with the exact compensating Schur term.
        return rdot(U,V)^rdot(U,A(y))^rdot(V,B(x))^rdot(A(y),B(x))^rdot(T,y)^rdot(S,x)^rdot(x>>b,y>>a)
    assert pairing(a,b,r,l,pure_cross)==n
    S=0
    for j in range(1<<n):
        for k in range(1<<n):
            U,T,x,V,W,y=dec(j,k)
            delta=out(f,x)^out(g,y)^rdot(U,vector(PP,x))^rdot(V,vector(QQ,y))
            delta^=rdot(T,vector(X0,x))^rdot(W,vector(Y0,y))
            S+=sign(delta^pure_cross(j,k))
    direct=F(S,1<<(2*n))
    S=0;bad=0
    for z in range(1<<(2*l+reserve)):
        x=(z&((1<<l)-1))<<b
        y=((z>>l)&((1<<l)-1))<<a
        for i,(side,j) in enumerate(free):
            val=(z>>(2*l+i)&1)<<j
            if side==0:x|=val
            else:y|=val
        for side,j in order:
            if side==0:x|=out(Y0[j],y)<<j
            else:y|=out(X0[j],x)<<j
        if (y&maskA)!=vector(X0,x) or (x&maskB)!=vector(Y0,y):
            bad+=1
            continue
        schur=rdot(vector(PP,x)^A(y),vector(QQ,y)^B(x))
        rest=out(f,x)^out(g,y)^rdot(x>>b,y>>a)^rdot(A(y),B(x))
        S+=sign(schur^rest)
    prop=F(S,1<<(2*l+r+a+b))
    assert direct==prop
    return r,reserve,bad>0,direct

def tests():
    rng=Random(396);hist=Counter()
    for j in range(90):
        n=2+2*(j%3)
        r=rng.randrange(min(n,2)+1)
        a=rng.randrange(n-r+1);b=rng.randrange(n-r-a+1)
        p,j,bad,t=experiment(rng,n,r,a,b)
        hist[p,j,bad,t==0]+=1
    assert all(any(r==s for r,_,_,_ in hist) for s in (0,1,2))
    assert any(j and b for _,j,b,_ in hist)
    # One reserved pivot cannot be treated as dropping its equation:
    # x=y and y=x+1 has no assignment; y=x has two.
    assert [sum(t==s and s==(t^v) for s in (0,1) for t in (0,1))
        for v in (0,1)]==[2,0]
    return sum(hist.values()),sum(v for (r,j,b,z),v in hist.items() if j),sum(v for (r,j,b,z),v in hist.items() if b)

def selected_input(x,y,t,defect,mark):
    p=(x&1) if mark and not t else 0
    X=[];Y=[]
    for j in range(3):
        a,b=x>>(2*j)&1,x>>(2*j+1)&1
        c,d=y>>(2*j)&1,y>>(2*j+1)&1
        Y.append(a*b if t else a)
        X.append(c*d if t else d)
    if t and defect:
        X[0]^=Y[1]*Y[2]
    f=rdot(x,y)
    if t:
        f^=X[0]*X[1]*X[2]^Y[0]*Y[1]*Y[2]
    else:
        for j in range(3):
            f^=X[j]*(x>>(2*j+1)&1)^Y[j]*(y>>(2*j)&1)
    return sign(f^p)

def fixture():
    def average(t,defect,mark):
        return F(sum(selected_input(x,y,t,defect,mark) for x in range(64) for y in range(64)),4096)
    u,d=average(1,False,False),average(1,True,False)
    assert (u,d)==(F(17,1024),F(13,1024))
    assert average(0,True,False)==1 and average(0,True,True)==0
    vals=[]
    for M in (1,2,5,16):
        n=12*M+2;Gamma=1<<(n//2)
        m1,m2=3*M+1,3*M
        assert m1+m2==n//2
        assert Gamma*(F(1,2)**(m1+m2))==1
        assert n//2-(4*M+2)>0
        if M>=5:assert n//2-(4*M+10)>0
        v=d*u**(M-1)
        A0,A1=(1+v)/2,v/2
        assert 1-(1-A0*A0)**4>=F(175,256)>F(2,3)
        assert 1-(1-A1*A1)**4<=4*A1*A1<F(1,3)
        vals.append((M,n,n//2))
    return (u,d,vals)

if __name__=="__main__":
    print("exact full cross sums, reserved cases, nonzero discarded residual tests:",tests(),flush=True)
    print("signed coupled pivot gap fixture and actual half-width paid:",fixture(),flush=True)
    print("two-sided nonlinear physical pivot contraction: exact PASS")
