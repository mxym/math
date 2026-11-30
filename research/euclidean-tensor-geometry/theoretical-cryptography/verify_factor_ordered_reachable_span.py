
"""Chronological gate-optional reachable linear-space lower certificate."""
from math import comb
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def mask0(n,w):
    """Bitset of all coordinate labels for which data bit w is zero."""
    N=1<<n;step=1<<w;low=(1<<step)-1
    return low*(((1<<N)-1)//((1<<(2*step))-1))


def overwritten(n,G):
    """Union of coordinate directions using actual time order, not amplitudes."""
    dual=[mask0(n,w) for w in range(n)]
    shifts=[1<<w for w in range(n)]
    # First bank only has Z-axis projectors; select its full cover.
    assert len(G[0])*3==n and len({w for g in G[0] for w in g})==n
    S=1;counts=[1]
    for j,B in enumerate(G[1:],1):
        for g in B:
            T=S
            for w in g:T=(T|(T>>shifts[w]))&dual[w]
            if j%2:T<<=sum(shifts[w] for w in g)
            S|=T
        counts.append(S.bit_count())
    return S,counts


def multiply(u,v):
    a,b=u;c,d=v
    return a*c+2*b*d,a*d+b*c


def power(a,k):
    w=(1,0)
    for _ in range(k):w=multiply(w,a)
    return w


def sign(a,b):
    if not a:return (b>0)-(b<0)
    if not b:return (a>0)-(a<0)
    if a*b>0:return 1 if a>0 else -1
    aa=a*a;bb=2*b*b
    assert aa!=bb
    return (1 if aa>bb else -1)*(1 if a>0 else -1)


def rank_bound(n,reached):
    # If normalized product directions are all retained in squared norm
    # >=1599/1600, test the sharp Ky Fan upper on their larger product ensemble.
    T=1599*reached;B=1600*(1<<n)
    K=[multiply(power((2,1),n-j),power((2,-1),j)) for j in range(n+1)]
    C=[comb(n,j) for j in range(n+1)]
    def good(r):
        a=b=0
        for h,(x,y) in zip(C,K):
            z=min(r,h);r-=z;a+=z*x;b+=z*y
            if not r:break
        return sign(B*a-T*(1<<(2*n)),B*b)>=0
    l,h=0,1<<n
    while h-l>1:
        m=(l+h)//2
        if good(m):h=m
        else:l=m
    assert not good(l) and good(h)
    return h


def independent(n,G):
    # Reproduce the full gate-optional span on small words, not the
    # monotone overwrite update. Gate-optional vectors are exact mod p.
    N=1<<n;X=np.arange(N,dtype=np.int64);p=65521
    V=np.ones((1,N),dtype=np.int64)
    for j,B in enumerate(G):
        for g in B:
            U=V.copy()
            m=sum(1<<v for v in g)
            if j%2:
                origin=X[(X&m)==0]
                fibers=[origin|sum(1<<v for z,v in enumerate(g) if k>>z&1) for k in range(8)]
                signs=[(-1)**k.bit_count() for k in range(8)]
                s=sum(q*V[:,rs] for q,rs in zip(signs,fibers))*pow(4,-1,p)%p
                for q,rs in zip(signs,fibers):U[:,rs]=(V[:,rs]-q*s)%p
            else:U[:,(X&m)==m]=-V[:,(X&m)==m]%p
            V=np.concatenate((V,U),axis=0)
    def rank(V):
        k=0
        W=V.copy()%p
        for j in range(N):
            good=np.flatnonzero(W[k:,j])
            if not len(good):continue
            r=k+int(good[0]);W[[r,k]]=W[[k,r]]
            z=W[k]*pow(int(W[k,j]),-1,p)%p
            W[k+1:]=(W[k+1:]-z*W[k+1:,j,None])%p
            k+=1
            if k==len(W):break
        return k
    b,C=overwritten(n,G)
    full=rank(V)
    assert b.bit_count()<=full
    R=Random(2366)
    chosen=[x for x in range(N) if (b>>x)&1]
    # Each certified product direction is an *actual* linear combination
    # in the labelled-gate span, also verified by modular span inclusion.
    U=[]
    for a in R.sample(chosen,min(len(chosen),20)):
        B=np.where((X&(((1<<n)-1)^a))==(((1<<n)-1)^a),
                  1-2*(np.bitwise_count(X&a)&1).astype(np.int64),0)
        U.append(B)
    assert rank(np.concatenate((V,np.array(U)),axis=0))==full
    return len(U)


def check():
    R=Random(94845)
    count=0
    for _ in range(24):
        n=6;G=[]
        for j in range(R.randrange(2,5)):
            B=R.sample(range(n),n);G.append([tuple(B[:3]),tuple(B[3:])])
        S,C=overwritten(n,G)
        # Literal label reachability independent of the bitset logic.
        V={0}
        for j,B in enumerate(G[1:],1):
            for g in B:
                m=sum(1<<w for w in g)
                V|={(s&~m)|(m if j&1 else 0) for s in V}
        assert S==sum(1<<x for x in V)
        count+=independent(n,G)
    return 24,count


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d,at_cut,end,total in ((15,16,31394,31771,32768),(18,10,174329,239141,262144)):
        M=matchings(n);B=[M[i%len(M)] for i in range(d)]
        S,C=overwritten(n,B)
        j=d-3
        assert C[j-1]==at_cut and C[-1]==end and S.bit_count()==end
        assert at_cut>total//2
        print(n,d,'cut',j,'exact independent directions at cut and end',at_cut,end,
              'space size',total,'uniform-history retention rank lower (at cut, end)',
              (rank_bound(n,at_cut),rank_bound(n,end)),flush=True)
    if sys.argv[1:]:print('Independent exact gate-span controls (words,directions)',check())
