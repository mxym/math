
"""Large-block low-rank correction screen via exact kernel affinity."""
from fractions import Fraction as F
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def masks(B):
    return [sum(1<<w for w in g) for g in B]


def affinity(n,A,B):
    rows=[(0,1)]
    for g in masks(A)+masks(B):
        rows.extend([(m|g,2*v) for m,v in rows])
    return F(sum(v*(1<<(n-m.bit_count())) for m,v in rows),1<<(4*(n//3)))


def certify(n,A,B):
    h=affinity(n,A,B)
    eps=F(1,41)
    # Uniform bias from a possibly nonunitary replacement.
    assert eps*(2+eps)<F(1,20)
    t=(1<<n)*(2*(1-h)-eps**2)/(4-eps**2)
    assert t>F(1<<n,64)
    return h,(t.numerator+t.denominator-1)//t.denominator


def law(n,B):
    X=np.arange(1<<n,dtype=np.int64)
    y=np.ones(len(X),dtype=np.int64)
    for g in masks(B):y*=np.where((X&g)==0,3,1)
    return y


def sign(n,B):
    X=np.arange(1<<n,dtype=np.int64)
    y=np.ones(len(X),dtype=np.int64)
    for g in masks(B):y[(X&g)==g]*=-1
    return y


def fw(n,T):
    U=T.copy()
    for j in range(n):
        y=U.reshape(-1,2,1<<j,U.shape[-1])
        a,b=y[:,0].copy(),y[:,1].copy()
        y[:,0]=a+b;y[:,1]=a-b
    return U


def rf(n,B,T):
    A=fw(n,sign(n,B)[:,None]*fw(n,T))
    d=1<<(n//3)
    # Return integer matrix with an added factor 4^(n/3).
    assert not np.any(A%d)
    return A//d


def controls():
    n=9;N=1<<n;m=n//3
    X=np.arange(N,dtype=np.int64)
    R=[(3*i,3*i+1,3*i+2) for i in range(3)]
    C=[(i,i+3,i+6) for i in range(3)]
    rng=Random(897770)
    cnt=0
    for _ in range(8):
        L=rng.sample(range(n),n)
        A,B=[[tuple(L[x] for x in g) for g in H] for H in (R,C)]
        f,g=law(n,A),law(n,B)
        a=int(f@g);assert F(a,1<<(4*m))==affinity(n,A,B)
        assert a==max(int(f@g[X^q]) for q in X)
        U=rf(n,A,np.eye(N,dtype=np.int64))
        choices=np.array([rng.choice((-1,1)) for _ in X],dtype=np.int64)
        U=rf(n,B,choices[:,None]*U)
        assert int(np.max(np.abs(U)))<=a
        # The bound includes all normalized arbitrary intervening diagonal
        # signs; a repeated matching without a separator genuinely can idle.
        T=rf(n,A,rf(n,A,np.eye(N,dtype=np.int64)))
        assert np.array_equal(T,(1<<(4*m))*np.eye(N,dtype=np.int64))
        cnt+=n>0
    return cnt


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d,h0,q0 in ((15,16,F(11239,16384),7),(18,10,F(83269,131072),3)):
        M=matchings(n);q=((d//2)-2)|1
        assert q==q0 and q+3<d
        A,B=M[q%len(M)],M[(q+2)%len(M)]
        assert all(len(set(a)&set(b))<=1 for a in A for b in B)
        h,r=certify(n,A,B)
        assert h==h0
        print(n,d,'central banks starting 0-based',q,'exact affinity',str(h),
              'min rank necessary',r,'of',1<<n,flush=True)
    if sys.argv[1:]:print('Independent exact shift and complete block matrices:',controls(),flush=True)
