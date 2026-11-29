"""Exact finite-clock buffer checks for FactorSpectralMomentsClockBlindness.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

if not __debug__:
    raise RuntimeError("run in normal Python mode, not with -O")


def pop(o,x,v):
    if v:
        z=o.get(x,F(0))+v
        if z:
            o[x]=z
        else:
            o.pop(x,None)


def mat_entries(M,mask,twist,phase):
    # The work sector is a fixed eigenvector of the sole nontrivial
    # signed clock edge. The clock terms are the positive edge Laplacians.
    ns=mask.bit_count()
    diag=2*F(ns,M*M)
    off={}
    for j in range(M):
        k=(j+1)%M
        if ((mask>>j)&1)!=((mask>>k)&1):
            diag+=1
            z=mask^(1<<j)^(1<<k)
            pop(off,z,F(-phase if j==twist else -1))
    pop(off,mask,diag)
    return off


def apply(M,u,twist,phase):
    ans={}
    for mask,x in u.items():
        for q,z in mat_entries(M,mask,twist,phase).items():
            pop(ans,q,x*z)
    return ans


def dot(a,b):
    return sum(x*b.get(i,F(0)) for i,x in a.items())


def make_state(M,supp):
    # Rational stereo factors; all excited clock sites lie in supp.
    a=[F(1)]*M
    b=[F(0)]*M
    for p,i in enumerate(supp):
        t=F((p+1),8*M)
        a[i]=(1-t*t)/(1+t*t)
        b[i]=2*t/(1+t*t)
    u={}
    for pattern in product((0,1),repeat=len(supp)):
        v=F(1)
        t=0
        w=dict(zip(supp,pattern))
        for j in range(M):
            if w.get(j,0):
                v*=b[j]
                t|=1<<j
            else:
                v*=a[j]
        u[t]=v
    assert dot(u,u)==1 and sum(p*p for p in b)<=1
    return u


def dc(i,j,M):
    x=abs(i-j)
    return min(x,M-x)


def powers(M,twist,B,u):
    p=q=u
    dist=2*B+M
    exact=[]
    tests=0
    for d in range(dist+1):
        if d<=B:
            assert p==q
            tests+=1
        m0,m1=dot(u,p),dot(u,q)
        if d<=2*B:
            assert m0==m1
            tests+=1
        if m0!=m1:
            exact.append(d)
        p=apply(M,p,twist,1)
        q=apply(M,q,twist,-1)
    return tests,exact


def allchecks():
    checked=check_block=matched=discrep=fact=0
    for M,B in ((10,1),(11,2),(12,2),(13,2),(14,3),(15,3),(16,3)):
        r=M-3
        active=range(r,M)
        supp=sorted({B+1,r-B-2,r-B-3})
        if not all(min(dc(s,a,M) for a in active)>=B for s in supp):
            raise AssertionError("fixture has insufficient vacuum buffer")
        # There are no occupied sites in the internal signed edge's support
        # in the first B input-from-vacuum power paths.
        twist=r+1
        assert all(min(dc(s,twist,M),dc(s,twist+1,M))>=B+1 for s in supp)
        u=make_state(M,supp)
        h,when=powers(M,twist,B,u)
        checked+=1
        matched+=h
        assert when and when[0]>2*B
        discrep+=1
        for m in range(len(supp)+1):
            um={q:w for q,w in u.items() if q.bit_count()==m}
            if um:
                p,q=um,um
                for j in range(B+1):
                    assert p==q
                    check_block+=1
                    p=apply(M,p,twist,1)
                    q=apply(M,q,twist,-1)
            Fm=sum(w*w*comb(q.bit_count(),m) for q,w in u.items())
            assert Fm<=F(1,factorial(m))
            fact+=1
    return checked,matched,check_block,discrep,fact


def row_checks():
    ct=0
    for M in (5,8,10,12):
        for z in range(1<<M):
            for phase in (-1,1):
                b=mat_entries(M,z,M-2,phase)
                c=z.bit_count()
                assert all(i.bit_count()==c for i in b)
                assert sum(abs(v) for v in b.values())<=5*c
                ct+=1
    return ct


if __name__=="__main__":
    print("clock fixtures, matched, sector powers, late differences, occupation moments:",*allchecks())
    print("fixed-count row sums:",row_checks())
    print("PASS")
