
"""Exact dense support of true complete-bank transfer blocks."""
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def fwt(n,A):
    T=A.copy();w=T.shape[-1]
    for j in range(n):
        B=T.reshape(-1,2,1<<j,w);x,y=B[:,0].copy(),B[:,1].copy()
        B[:,0]=x+y;B[:,1]=x-y
    return T


def diag(n,G):
    X=np.arange(1<<n,dtype=np.int64);A=np.ones(len(X),dtype=np.int64)
    for g in G:
        q=sum(1<<w for w in g)
        A[(X&q)==q]*=-1
    return A


def whole(n,D,a,b):
    # Physical block transfer in the moving frame, scaled 2^(n r).
    A=np.eye(1<<n,dtype=np.int64);r=0
    for j in range(a,b):
        q=diag(n,D[j])[:,None]
        if j%2:A=fwt(n,q*fwt(n,A));r+=1
        else:A*=q
    return A,r


def local(n,D,a,b):
    # Independent full signed local reflection implementation, scaled 4^(mr).
    T=np.eye(1<<n,dtype=np.int64);X=np.arange(len(T),dtype=np.int64)
    for j in range(a,b):
        if not j%2:T*=diag(n,D[j])[:,None];continue
        for g in D[j]:
            q=sum(1<<w for w in g)
            W=X[(X&q)==0]
            V=[W|sum(1<<w for i,w in enumerate(g) if k>>i&1) for k in range(8)]
            eps=[(-1)**k.bit_count() for k in range(8)]
            y=sum(s*T[v] for s,v in zip(eps,V))
            T*=4
            for s,v in zip(eps,V):T[v]-=s*y
    return T


def tests(reps=30):
    R=Random(467158);cnt=0;N=0
    for i in range(reps):
        n=(3,6,9)[i%3];m=n//3;r=2+R.randrange(5)
        D=[]
        for j in range(r):
            u=R.sample(range(n),n)
            D.append([tuple(u[i:i+3]) for i in range(0,n,3)])
        # Both start parities, both end parities, no need for pair-linearity.
        a=R.randrange(r);c=a+1+R.randrange(r-a)
        for j,k in ((0,r),(a,c),(a,a+1)):
            T,r=whole(n,D,j,k)
            M=local(n,D,j,k)
            assert np.array_equal(T,M*(1<<(m*r)))
            if r:
                d=1<<(m*(2*r-1))
                assert np.all(T%(2*d)==d)
                assert np.all(M%(2<<(m*(r-1)))==1<<(m*(r-1)))
                cnt+=1;N+=T.size
            else:
                assert np.count_nonzero(T-np.diag(np.diag(T)))==0
    return reps,cnt,N


def true_gate_table(n,d):
    M=matchings(n)
    G=[M[j%len(M)] for j in range(d)]
    for J in G:
        assert all(len(g)==len(set(g))==3 for g in J)
        assert sorted(v for g in J for v in g)==list(range(n))
    p=d-3;m=n//3
    return p,m*(p//2+1),m*(d//2+1),n


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d in ((15,16),(18,10)):
        print(n,d,'prefix length, exact matrix denominator exponents prefix/full, shift rank:',
              true_gate_table(n,d),flush=True)
    if sys.argv[1:]:print('Independent exact complete block tests:',tests())
