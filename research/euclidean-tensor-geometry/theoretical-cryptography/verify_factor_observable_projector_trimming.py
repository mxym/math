
from random import Random
from fractions import Fraction as F
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings
from verify_factor_two_inverse_flag_decoder import update
def eliminate(R,C,n,j,g,neg=None):
    L=(1<<n)-1
    G=sum(1<<w for w in g)
    p=G if neg is None else neg
    if j&1:R=((R&L)<<n)|(R>>n)
    s=((R&L)&G)!=0
    if not np.any(s):return True,0
    Q=R[s];a=C[s]*(1-2*(np.bitwise_count((Q>>n)&p)&1).astype(np.int64))
    V=Q&~(G<<n)
    t=np.argsort(V,kind='stable')
    T=V[t];W=np.r_[0,np.flatnonzero(T[1:]!=T[:-1])+1]
    C2=np.add.reduceat(a[t],W)
    return bool(np.all(C2==0)),int(np.max(np.abs(C2)))
def scan(n,M,d,budget=5):
    R=np.array([1<<(n+n//2)],dtype=np.int64);A=np.array([1],dtype=np.int64)
    cover=[0,0];history=[];size=[]
    for j in range(d-1,max(0,d-budget)-1,-1):
        K=[]
        for g in M[j%len(M)]:
            z,w=eliminate(R,A,n,j,g)
            if not z:K.append(g);cover[j&1]|=sum(1<<v for v in g)
        history.append((j,len(K),len(R),tuple(v.bit_count() for v in cover)))
        if all(v==(1<<n)-1 for v in cover):return j,history
        for g in K:R,A=update(R,A,n,j,g)
    return None,history

def toys():
    n=4;t,u,v,w=range(n)
    # O=X_t times the H_u-conjugate of CZ_uv. Its global X_u
    # contributions cancel precisely in the v=0 projector block.
    P=np.array([1,1|(1<<u),1|(1<<(n+v)),1|(1<<u)|(1<<(n+v))],dtype=np.int64)
    A=np.array([1,1,1,-1],dtype=np.int64)
    z=(1<<u)|(1<<w)
    assert any(q>>u&1 for q in P)
    assert eliminate(P,A,n,0,(u,v,w),z)==(True,0)
    assert eliminate(P,A,n,0,(u,v,w),z|(1<<v))==(False,2)
    # A genuinely state-specific two-bank trim, independent of the above.
    n=9;N=1<<n;X=np.arange(N,dtype=np.int64);g=(0,3,6)
    W=np.ones(N,dtype=np.int64)
    for m in (7,7<<3,7<<6):W[(X&m)==m]*=-1
    gm=sum(1<<j for j in g)
    B=[X[(X&gm)==0]|sum(1<<j for b,j in enumerate(g) if s>>b&1) for s in range(8)]
    sg=[(-1)**s.bit_count() for s in range(8)]
    b=sum(q*W[a] for q,a in zip(sg,B))
    Y=W*4
    for q,a in zip(sg,B):Y[a]-=q*b
    assert not np.array_equal(Y,4*W) and not np.array_equal(Y,-4*W)
    M,K=np.stack([W[a] for a in B]),np.stack([Y[a] for a in B])
    assert np.array_equal(K@K.T,16*(M@M.T))
    z,_=eliminate(np.array([1<<n]),np.array([1]),n,1,g)
    assert not z
    return 2


def controls():
    r=Random(1991407);count=0;n=6;N=1<<n
    X=np.arange(N,dtype=np.int64);L=(1<<n)-1
    for mode in (0,1):
        for _ in range(12):
            g=tuple(r.sample(range(n),3));S=sum(1<<j for j in g)
            if not mode:K=np.diag(((X&S)==S).astype(np.int64))
            else:
                d=X[:,None]^X[None,:]
                K=np.where(d&~S,0,1-2*(np.bitwise_count(d&S)&1).astype(np.int64))
            B={}
            for l in range(35):
                a,b=(r.randrange(N) for j in range(2))
                if not ((a&b).bit_count()&1):B[a|(b<<n)]=r.randrange(1,12)*r.choice((-1,1))
            O=np.zeros((N,N),dtype=np.int64)
            for p,c in B.items():
                a,b=p&L,p>>n
                O[X^a,X]+=c*(1-2*(np.bitwise_count(X&b)&1).astype(np.int64))
            P,Q=np.array(list(B),dtype=np.int64),np.array(list(B.values()),dtype=np.int64)
            z,_=eliminate(P,Q,n,mode,g)
            assert z==np.array_equal(O@K,K@O)
            count+=1
    return count


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d,final_support in ((15,16,159137),(18,10,210985)):
        M=matchings(n);J,T=scan(n,M,d)
        assert J==d-5 and len(T)==5
        assert [v[1] for v in T]==[1,2,3,n//3,n//3]
        assert T[-1][2]==final_support and T[-1][3]==(n,n)
        print(n,d,'bank, kept projectors, observable support, covered (Z,X)',T,flush=True)
    print('Exact distinction and known-input pruning controls:',toys(),flush=True)
    if sys.argv[1:]:print('Independent dense commutator checks:',controls(),flush=True)
