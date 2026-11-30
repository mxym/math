
"""Readout-conditioned forward lumpability: certified exterior-bit obstruction."""
from fractions import Fraction as F
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings,phase
from verify_factor_two_bank_readout_cone import plan_cut
from verify_factor_two_inverse_flag_decoder import update
from verify_factor_optimal_four_axis_detector import plan


def previous_crossing(n,M,d):
    _,H,W,_,_=plan(n,M,d)
    read=set(W)
    candidates=[(w,tuple(sorted(set(g)-{w}))) for g in M[(d-4)%len(M)]
                for w in g if w not in read and set(g)-{w}<=read]
    w,C=min(candidates)
    assert w not in read and set(C)<=read
    return w,C,W


def suffix_paulis(n,M,d):
    t,g,h=plan_cut(n,M,d);Z=1<<(t+n)
    def C(g):
        u,v,w=g;i,j=1<<v,1<<w
        return [((1<<u)|(b<<n),c) for b,c in ((0,1),(i,1),(j,1),(i|j,-1))]
    A,B=C(g),C(h)
    R,S=np.array([(Z,4)]+[(Z^v,2*s) for v,s in A+B]+[(Z^u^v,-s*t) for u,s in A for v,t in B],
                 dtype=np.int64).T
    den=8
    for G in M[(d-3)%len(M)]:
        R,S=update(R,S,n,d-3,G);den*=2
    return dict(zip(map(int,R),map(int,S))),den


def difference(n,SS,C):
    """Exact O minus CZ_{C} O CZ_{C}, labels in X^a Z^b convention."""
    a,b=(1<<w for w in C)
    D=dict(SS)
    for i,s in SS.items():
        u=bool(i&a);v=bool(i&b)
        new=i^((((b if u else 0)|(a if v else 0)))<<n)
        D[new]=D.get(new,0)+s*(1 if u and v else -1)
    return {i:s for i,s in D.items() if s!=0}


def witness(n,M,d):
    w,C,W=previous_crossing(n,M,d)
    S,den=suffix_paulis(n,M,d)
    assert sum(a*a for a in S.values())==den*den
    D=difference(n,S,C)
    guard=1<<w
    assert not any(p&(guard|(guard<<n)) for p in D)
    # The square of the minimax radius is at least one quarter
    # the normalized Hilbert-Schmidt norm squared of the delta observable.
    lb=F(sum(a*a for a in D.values()),4*den*den)
    assert lb>F(1,400) and lb<=1
    return w,C,W,D,den,lb


def controls(n,d):
    M=matchings(n)
    w,C,W,D,den,lb=witness(n,M,d)
    v=len(W)
    Z={u:i for i,u in enumerate(W)}
    X=np.arange(1<<v,dtype=np.int64)
    p=65521
    bit=lambda a:sum(1<<Z[u] for u in W if a>>u&1)
    masks={}
    for j in range(d-3,d):
        G=[tuple(Z[u] for u in g) for g in M[j%len(M)] if set(g).issubset(Z)]
        masks[j]=phase(X,G).astype(np.int64)
    def H(x):
        T=x.copy()
        for j in range(v):
            B=T.reshape(-1,2,1<<j);a,b=B[:,0,:].copy(),B[:,1,:].copy()
            B[:,0,:]=(a+b)%p;B[:,1,:]=(a-b)%p
        return T
    def apply(x,j):
        if not j%2:return x*masks[j]%p
        return H(H(x)*masks[j]%p)*pow(1<<v,-1,p)%p
    def adj(x):
        for j in range(d-3,d):x=apply(x,j)
        x=np.where(X&(1<<Z[n//2]),-x,x)%p
        for j in range(d-1,d-4,-1):x=apply(x,j)
        return x
    two=sum(1<<Z[i] for i in C)
    sign=np.where((X&two)==two,-1,1)
    M0=(1<<n)-1
    G=[]
    for j,a in D.items():
        s,b=bit(j&M0),bit(j>>n)
        signs=1-2*(np.bitwise_count(X&b)&1).astype(np.int64)
        G.append((s,signs,a))
    R=Random(81057+n)
    for _ in range(12):
        x=np.array([R.randrange(p) for z in X],dtype=np.int64)
        y=np.zeros(len(X),dtype=np.int64)
        for j,z,a in G:y[X^j]=(y[X^j]+a*z*x)%p
        assert np.array_equal(y,den*(adj(x)-sign*adj(sign*x))%p)
    return 12


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d,q,expected in ((15,16,3,F(45,256)),(18,10,4,F(39,256))):
        M=matchings(n);w,C,W,D,den,b=witness(n,M,d)
        assert w==q and b==expected
        print(n,d,'forgotten wire',w,'true gate partners',C,'witness suffix wires',len(W),
              'radius squared >=',b,'(delta count, denominator)',(len(D),den),flush=True)
        if sys.argv[1:]==['--test']:print('Independent exact modular delta checks:',controls(n,d))
