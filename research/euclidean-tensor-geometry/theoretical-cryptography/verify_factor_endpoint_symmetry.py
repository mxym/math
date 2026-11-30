"""Endpoint-only symmetry obstruction for the frozen repeating CCZ/H banks."""
from random import Random
from time import perf_counter
import sys
import numpy as np
from verify_factor_nonflat_matching_gram import matchings, phase
from verify_factor_packed_readout import fwht_inplace
if not __debug__:raise RuntimeError("Use ordinary Python mode.")
P=2147483647

def period(v,diag,n,adj=False,x_basis=False):
    y=v.copy()
    for sign in (reversed(diag) if adj else diag):
        if adj ^ x_basis:
            fwht_inplace(y,n);y*=sign
        else:
            y*=sign;fwht_inplace(y,n)
        y%=P
    return y

def labels(vec,projective):
    N=len(vec[0]);key=np.zeros(N,dtype=np.uint64);first=np.zeros(N,dtype=np.int64)
    if projective:
        for v in vec:
            z=first==0;first[z]=v[z]
        neg=first>P//2
    else:
        neg=np.zeros(N,dtype=bool)
    for v in vec:
        z=np.where(neg,(P-v)%P,v).astype(np.uint64)
        key*=np.uint64(0xa0761d6478bd642f);key+=z
        key^=key>>np.uint64(29)
    _,i,c=np.unique(key,return_inverse=True,return_counts=True)
    return len(c),c[i],first!=0 if projective else np.ones(N,dtype=bool)

def plan(n):
    N=1<<n;xi=np.arange(N,dtype=np.int32)
    diag=[phase(xi,bank).astype(np.int8) for bank in matchings(n)]
    f=b=np.ones(N,dtype=np.int64);v=[];xf=[]
    e0=np.zeros(N,dtype=np.int64);e0[0]=1
    for _ in range(2):
        f=period(f,diag,n);b=period(b,diag,n,adj=True)
        v.extend((f,b));xf.extend((fwht_inplace(f.copy(),n)%P,
                                  fwht_inplace(b.copy(),n)%P))
    # These four Fourier samples use an irrelevant common multiplier N
    # compared with starting with |0> in that basis; N is odd-modulus invertible.
    c1=labels(v[:2],False)[0];c2=labels(v,False)[0]
    x=[e0]+xf
    x1=labels(x[:3],True)[0];x2,c,cover=labels(x,True)
    h=int(np.flatnonzero((xi!=0)&(c==1)&cover)[0])
    anchor=np.zeros(N,dtype=np.int64);anchor[h]=1
    x.append(period(anchor,diag,n,x_basis=True))
    w,_,cover=labels(x,True)
    return c1,c2,x1,x2,h,w,int(np.count_nonzero(cover))

def self_test():
    rng=Random(897101)
    for n in (3,6):
        N=1<<n
        W=np.array([[(-1)**((i&j).bit_count()&1) for j in range(N)] for i in range(N)],
                    dtype=np.int64)
        for _ in range(8):
            M=[]
            for k in range(3):
                C=rng.sample(range(n),n);M.append([tuple(C[j:j+3]) for j in range(0,n,3)])
            X=np.arange(N);g=[phase(X,m).astype(np.int8) for m in M]
            T=W*g[0]
            for d in g[1:]:T=W@(d[:,None]*T)
            a=np.array([rng.randrange(0,100) for j in range(N)],dtype=np.int64)
            for adj in (False,True):
                Q=T.T if adj else T
                assert np.array_equal(period(a,g,n,adj=adj),Q@a%P)
                assert np.array_equal(period(W@a%P,g,n,adj=adj,x_basis=True),W@((Q@a)%P)%P)
    # Sign normalization identifies signed copies but must not merge this
    # explicit family of unrelated pairs.
    a=np.array([0,0,42,P-42,42,42],dtype=np.int64)
    b=np.array([17,P-17,9,P-9,0,42],dtype=np.int64)
    t,c,z=labels([a,b],True)
    assert t==4 and list(c)==[2,2,2,2,1,1] and z.all()

def show(n):
    t=perf_counter();x=plan(n)
    assert x==( {15:2579,18:11385}[n],1<<n,{15:232,18:1530}[n],
                (1<<n)-{15:3,18:6}[n],1,1<<n,1<<n )
    print(n,'computational labels (one/two)',x[:2],'Fourier labels (one/two)',
          x[2:4],'anchor / final Fourier labels / coverage',x[4:],
          'diagnostic seconds',perf_counter()-t,flush=True)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'])
    if sys.argv[1:]:self_test()
    for n in (15,18):show(n)
