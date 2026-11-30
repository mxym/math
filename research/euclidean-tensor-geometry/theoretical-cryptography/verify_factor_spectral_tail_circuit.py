"""Finite exact regression for the relative Frobenius bound.

This is neither a general SVD implementation nor a device simulation benchmark.
"""
if not __debug__:
    raise RuntimeError("Run without -O")
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod
from random import Random

def real_fixture(m,n,D,r,rng):
    # The retained Pythagorean pairs have sigma^2-shrink^2=tau^2.
    tau=F(rng.randint(1,6),rng.randint(1,6))
    s=min(m,n)
    u=sorted((F(rng.randint(4,14),4) for _ in range(D)),reverse=True)
    x=[tau*(v+1/v)/2 for v in u]+[tau]+[
                                    tau*F(rng.randrange(9),8) for _ in range(s-D-1)]
    y=[tau*(v-1/v)/2 for v in u]+[F(0)]*(s-D)
    assert all(x[i]**2-y[i]**2==tau*tau for i in range(D))
    # Deliberately use signed rank-r reference with nontrivial off diagonal.
    # Represent Gaussian rationals as (real, imaginary) to avoid floats.
    def draw():
        return (F(rng.randint(-4,4),3),F(rng.randint(-4,4),4))
    B=[[draw() for k in range(r)] for i in range(m)]
    C=[[draw() for j in range(n)] for k in range(r)]
    e=q=F(0)
    for i in range(m):
        for j in range(n):
            a=sum(B[i][k][0]*C[k][j][0]-B[i][k][1]*C[k][j][1] for k in range(r))
            b=sum(B[i][k][0]*C[k][j][1]+B[i][k][1]*C[k][j][0] for k in range(r))
            e+=(a-(y[i] if i==j else 0))**2+b*b
            q+=(a-(x[i] if i==j else 0))**2+b*b
    assert e*(D+1-r)<=(D+1)*q

def sharp(D,r):
    # Flat X on D+1 coordinates, Y=0, rank-r witness shape m=a I_r.
    a=F(D+1,r)
    before=F(D+1-r)+r*(1-a)**2
    after=r*a*a
    assert after*(D+1-r)==before*(D+1)
    # Rank-cap lower bound uses ambient D+r and a vector subspace in ker Y.
    a2=F(D+r,r)
    before2=F(D)+r*(1-a2)**2
    after2=r*a2*a2
    assert after2*D==before2*(D+r)
    if r==1:
        assert after/before==after2/before2

def root_bounds(x,b=80):
    assert x>=0
    d=1<<b
    a=isqrt((d*d*x.numerator)//x.denominator)
    lo,hi=F(a,d),F(a+1,d)
    assert lo*lo<=x<hi*hi
    return lo,hi

def apply(v,j,M):
    w=[F(0)]*len(v)
    for s,a in enumerate(v):
        if not a:
            continue
        u=(s>>j)&3
        for b in range(4):
            w[(s&~(3<<j))|(b<<j)]+=M[b][u]*a
    return w

def physical():
    # Prepare three weak entangled pairs with rational two-qubit rotations.
    # Move one end of each pair across the middle cut using adjacent SWAPs.
    n=6
    v=[F(i==0) for i in range(1<<n)]
    pars=(100,120,200)
    for j,p in zip((0,2,4),pars):
        a,b=F(p*p-1,p*p+1),F(2*p,p*p+1)
        assert a*a+b*b==1
        v=apply(v,j,((a,0,0,-b),(0,1,0,0),(0,0,1,0),(b,0,0,a)))
    M=((1,0,0,0),(0,0,1,0),(0,1,0,0),(0,0,0,1))
    for j in (1,3,2):
        v=apply(v,j,M)
    # Reshape at wire 3: exactly a positive diagonal matrix, rank 8.
    x=[v[i+(i<<3)] for i in range(8)]
    assert sum(t*t for t in x)==sum(t*t for t in v)==1
    assert all(v[i+(j<<3)]==0 for i,j in product(range(8),repeat=2) if i!=j)
    rank=1
    keep=3
    S=sorted(x,reverse=True)
    assert len(set(S))==8 and S[-1]>0
    tau=S[keep]
    lows=[]; highs=[]
    for t in x:
        a,b=root_bounds(max(F(0),t*t-tau*tau))
        if t<=tau:a=b=F(0)
        lows.append(a); highs.append(b)
    assert sum(t>0 for t in lows)==3
    ref=[F(0)]*8
    ref[x.index(S[0])]=S[0]
    old=sum((a-b)**2 for a,b in zip(x,ref))
    new_upper=sum(max((a-c)**2,(b-c)**2)
                                          for a,b,c in zip(lows,highs,ref))
    assert new_upper*(keep+1-rank)<old*(keep+1)
    # Physical one-output Z on wire 0.  Keep the signed expectation and raw norm.
    z=sum((1-2*(i&1))*t*t for i,t in enumerate(x))
    expected=1-2*(F(2*pars[0],pars[0]**2+1)**2)
    assert z==expected
    clo=sum((a*a if not (i&1) else -b*b) for i,(a,b) in enumerate(zip(lows,highs)))
    chi=sum((b*b if not (i&1) else -a*a) for i,(a,b) in enumerate(zip(lows,highs)))
    assert F(99,100)<clo<=chi<=1 and abs(z-clo)<F(1,1000) and abs(z-chi)<F(1,1000)
    return z

def accumulated():
    # This is an upper-envelope check, not a dense simulation of large tensors.
    # q <= 1+theta/2 for theta=r/(D+1-r); all arithmetic is rational.
    for T in range(1,121):
        for r in (1,2,5,16):
            D=2*T*r
            q=1+F(r,2*(D+1-r))
            assert q*q>=F(D+1,D+1-r) and q**T<2
            delta=F(1,320*T)
            e=F(0)
            for _ in range(T):
                e=q*e+2*(q+1)*delta
            assert e<=F(1,40)
            assert (2+e)*e<F(1,10)

def main():
    rng=Random(573)
    pairs=0
    for D in range(1,10):
        for r in range(1,D+1):
            sharp(D,r)
            for p in range(4):
                s=D+1+(p%3)
                real_fixture(s+(p&1),s+(1-p%2),D,r,rng)
                pairs+=1
    assert pairs==180
    print("PASS 180 exact complex rational matrix/reference pairs and 45 sharp flat cases")
    print("PASS physical 6-qubit 6-gate weak-pair endpoint, Z bias",physical())
    accumulated()
    print("PASS 480 rational accumulation envelopes")
if __name__=="__main__":
    main()
