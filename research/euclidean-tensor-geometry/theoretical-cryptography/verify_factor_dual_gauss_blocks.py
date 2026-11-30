"""Exact primal/dual Gaussian blocks and weighted pivot absorption."""
if not __debug__:
    raise RuntimeError("Run Python in normal mode.")
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random
from verify_factor_terminal_cubic_blocks import (
  affine, affine_forms, average, gauss, ix, lin, mul, odd, out, rank, sample_poly, subst)
from verify_factor_cubic_frames import dynamic, cuts

def xor(values):
    x=0
    for u in values:x^=u
    return x

def apply(B,x):return xor(B[j] for j in ix(x))

def space(B):
    S=[0]
    for t in B:S += [x^t for x in S]
    return S

def polar(R,n):
    B=[0]*n
    for p in R:
        if p.bit_count()==2:
            i,j=ix(p);B[i]^=1<<j;B[j]^=1<<i
    return B

def dual(R,n,rows,ratios,orientations):
    """Normalized Fourier weights; s is the Fourier selector."""
    J=len(rows)
    B=polar(R,n)
    _,K=affine(((b,0) for b in B),n)
    W=[]
    for j in range(n):
        x=1<<j
        if rank(K+W+[x])>len(K)+len(W):W.append(x)
    r=len(W)
    assert r==rank(B) and r%2==0
    R0=subst(R,affine_forms(0,W,0,n))
    B0=polar(R0,r)
    spins=[]
    for i,A in enumerate(rows):
        val=[odd(A&v) for v in W]
        v,S=affine(zip(B0,val),r)
        assert not S
        spins.append(v)
    Q=subst(R0,affine_forms(0,spins,0,r))
    p0=gauss(R0)
    assert abs(p0)==F(1,1<<(r//2))
    Q^=({0} if ((0 in R0)^(p0<0)) else set())
    Q^={1<<i for i,v in enumerate(orientations) if v}
    N=[sum(odd(w&u)<<j for j,w in enumerate(rows)) for u in K]
    rhs=[out(R,u)^int(0 in R) for u in K]
    Ps=[(1-w)/2 for w in ratios]
    return Q,N,rhs,Ps,r

def direct(R,n,rows,U,o):
    s=F(0)
    for z in range(1<<n):
        s+=(1-2*out(R,z))*prod((u if odd(z&w)^a else F(1))
                              for w,u,a in zip(rows,U,o))
    return s/(1<<n)

def prob(P,s):
    return prod((p if s>>i&1 else 1-p) for i,p in enumerate(P))

def exact_dual(Q,H,b,P):
    S=affine(zip(H,b),len(P))
    if S is None:return F(0)
    y,B=S
    return sum((1-2*out(Q,x^y))*prob(P,x^y) for x in space(B))

def choose(H,ratios,bar=None,cap=None):
    cols=[sum(((p>>j)&1)<<i for i,p in enumerate(H)) for j in range(len(ratios))]
    Z=[];M=[]
    for i in sorted(range(len(cols)),key=lambda j:(ratios[j],j)):
        if bar is not None and 0<ratios[i]<bar:continue
        if cap is not None and len(Z)>=cap:break
        if rank(M+[cols[i]])>len(M):
            Z.append(i);M.append(cols[i])
    return Z

def absorb(Q,H,b,P,pivots):
    J=len(P)
    r=len(pivots)
    remaining=[i for i in range(J) if i not in pivots]
    Z=[1<<j for j in remaining]
    A=[sum(((h>>j)&1)<<i for i,h in enumerate(H)) for j in pivots]
    m=len(Z)
    output=[set() for p in P]
    qps=[P[j] for j in remaining]
    for k,j in enumerate(remaining):output[j]={1<<k}
    U=F(1)
    for k,j in enumerate(pivots):
        row,_=affine(((a,int(t==k)) for t,a in enumerate(A)),len(H))
        u=xor(H[i] for i in ix(row))
        c=xor(b[i] for i in ix(row))
        output[j]={1<<i for i,p in enumerate(remaining) if u>>p&1}
        if c:output[j].add(0)
        U*=1-P[j]
    eq=[]
    for h,s in zip(H,b):
        r0=set()
        for j in ix(h):r0^=output[j]
        if s:r0^={0}
        eq.append((sum(t for t in r0 if t),int(0 in r0)))
    residual=affine(eq,m)
    assert residual is not None
    b0,B=residual
    # Canonical independent equations for the residual affine space.
    _,HH=affine(((u,0) for u in B),m)
    assert len(HH)==rank(H)-r
    phase=subst(Q,output)
    idx=m
    for j in pivots:
        p=(1-P[j]/(1-P[j]))/2
        assert 0<=p<=F(1,3)
        if p:
            phase^=mul({1<<idx},output[j]);idx+=1;qps.append(p)
    for row in HH:
        re=lin(row)
        if odd(row&b0):re^={0}
        phase^=mul({1<<idx},re);idx+=1;qps.append(F(1,2))
    assert max((t.bit_count() for t in phase),default=0)<=2
    return U,phase,qps

def weighted_value(Q,ps):
    T=[(1,{0:(1-p,0),1:(p,0)}) for p in ps]
    (x,y),rs=dynamic(T,list(Q))
    assert not y
    return x,max(rs,default=0)

def bounded_contraction(Q,ps,eps,scale):
    if scale<=eps:return F(0),True
    T=[(1,{0:(1-p,0),1:(p,0)}) for p in ps]
    lam=min((min(p,1-p) for p in ps),default=F(1,2))
    # Deterministic atoms have been substituted before this call.
    assert lam>0
    _,rs=cuts(T,list(Q))
    if (1-2*lam**2)**max(rs,default=0) <= (eps/scale)**2:
        return F(0),True
    (x,y),_=dynamic(T,list(Q))
    assert not y
    return scale*x,False

def exact_tests():
    rng=Random(388);stats=Counter()
    for t in range(350):
        n,J=rng.randrange(1,8),rng.randrange(1,8)
        R=sample_poly(n,rng)
        rows=[rng.randrange(1,1<<n) for j in range(J)]
        ratios=[rng.choice((F(0),F(1,2),F(1,4),F(1,8))) for _ in range(J)]
        ori=[rng.randrange(2) for j in range(J)]
        Q,H,b,P,r=dual(R,n,rows,ratios,ori)
        x=direct(R,n,rows,ratios,ori)
        y=exact_dual(Q,H,b,P)
        assert x==y/(1<<(r//2))
        sol=affine(zip(H,b),J)
        if sol is None:
            assert x==0;stats['unsatisfiable']+=1
            continue
        stats['consistent']+=1
        if x==0:stats['cancellation']+=1
        h=rank(H);k=rank(rows)
        assert 0<=k-h<=r
        B=choose(H,ratios)
        assert len(B)==h
        assert abs(x)<=prod(1-P[j] for j in B)/(1<<(r//2))
        assert F(3,4)**h/(1<<(r//2))<=F(3,4)**k
        for pivots in ([],B,choose(H,ratios,F(1,4),rng.randrange(J+1))):
            u,p,ps=absorb(Q,H,b,P,pivots)
            z,_=weighted_value(p,ps)
            assert u*z==y
            s=u/(1<<(r//2))
            err=F(1,64)
            check,_=bounded_contraction(p,ps,err,s)
            assert abs(check-x)<=err
        stats['tests']+=1
    assert stats['consistent'] and stats['unsatisfiable'] and stats['cancellation']
    return 350,sorted(stats.items())

def h4_fixture():
    for J in (1,2,8,32,128):
        # Local raw path sum H^4 on the zero-to-zero entry.
        assert sum(1-2*(y*(x^z)) for x in range(2) for y in range(2)
                for z in range(2))==4
        rows=[1<<j for j in range(J)]
        Q,H,b,P,r=dual(set(),J,rows,[F(0)]*J,[0]*J)
        assert not r and rank(H)==J and 2**J*exact_dual(Q,H,b,P)==1
        Z=choose(H,[F(0)]*J)
        U,Q2,ps=absorb(Q,H,b,P,Z)
        assert 2**J*U==1 and not ps and not Q2
    return True

def large_rank():
    L=[]
    for m in (2,5,16,48):
        n=2*m
        A={(3<<(2*j)) for j in range(m)}
        rows=[1,2]+[1<<(2*j) for j in range(1,m)]
        U=[F(1,2)]*(m+1)
        Q,H,b,P,r=dual(A,n,rows,U,[0]*(m+1))
        assert r==n and not H and rank(rows)==m+1
        assert Q=={3} and all(p==F(1,4) for p in P)
        u,ph,P2=absorb(Q,H,b,P,[])
        ans,w=weighted_value(ph,P2)
        assert ans==F(7,8) and w==1 and u==1
        if m>=2:assert (1<<m)*F(3,4)**(m+1)>1
        # The rank paid dual has normalized physical scale exactly one.
        assert (1<<m)*F(1,1<<(r//2))==1
        L.append((m,m+1,w,ans))
    r=128
    p=[F(1,4)]*(2*r)
    q={(1<<i)|(1<<(r+i)) for i in range(r)}
    assert bounded_contraction(q,p,F(1,1024),F(1))==(F(0),True)
    assert F(7,8)**r<=F(1,1024)
    return L

if __name__=="__main__":
    print("exact direct, primal/dual, and partial pivots:",exact_tests())
    print("H^4 physical path normalization:",h4_fixture())
    print("large exact counts with paid signed weighted contraction:",large_rank())
    print("primal/dual Gaussian blocks: exact PASS")
