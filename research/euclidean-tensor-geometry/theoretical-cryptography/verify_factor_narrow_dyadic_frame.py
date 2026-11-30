"""Exact dyadic alternating-frame simulator with bounded live state storage."""
from fractions import Fraction as F
from time import perf_counter
from random import Random
from statistics import median
import gc, sys, tracemalloc
import numpy as np
from verify_factor_nonflat_matching_gram import matchings
from verify_factor_paired_suffix_sectors import refexact
from verify_factor_two_bank_readout_cone import baseline
from verify_factor_alternating_fourier_frame import run as fast
if not __debug__:raise RuntimeError("Use ordinary Python mode.")

class Words:
    def __init__(self,N,bits):
        self.bits=bits
        self.data=np.ones(N,dtype=({32:np.int32,40:np.uint32,64:np.int64}[bits]))
        self.high=np.zeros(N,dtype=np.int8) if bits==40 else None
        # Even the wider comparison never stores integers beyond this
        # cap; this makes all eight-cell reconstruction safe in int64.
        self.cap=1<<min(bits-1,43)
        self.peak=1
    def view_bytes(self):
        return self.data.nbytes+(0 if self.high is None else self.high.nbytes)
    def get(self,I):
        a=self.data[I].astype(np.int64)
        if self.high is not None:a+=self.high[I].astype(np.int64)<<32
        return a
    def low(self,I):
        return (self.data[I]&3).astype(np.int16)
    def put(self,I,val):
        w=max(int(val.max()),-int(val.min()))
        if w>=self.cap:raise OverflowError((self.bits,w))
        self.peak=max(w,self.peak)
        self.data[I]=val
        if self.high is not None:self.high[I]=val>>32
    def flip(self,I):
        if self.high is None:self.data[I]=-self.data[I]
        else:
            low=self.data[I];hi=self.high[I].astype(np.int16)
            self.data[I]=-low
            self.high[I]=-hi-(low!=0)

def deposit(n,wires,B):
    g=sorted(wires);N=1<<(n-len(g))
    for i in range(0,N,B):
        x=np.arange(i,min(i+B,N),dtype=np.int32)
        for w in g:
            b=x & ((1<<w)-1)
            x=b|((x^b)<<1)
        yield x

def masks(g):
    return [sum(1<<w for i,w in enumerate(g) if j>>i&1) for j in range(1<<len(g))]

def signs(j):
    return j.bit_count()&1

def shift_amount(Z,n,g,B):
    # First scan uses only two low bits of each stored amplitude because
    # the choice of shared denominator only depends on the sums modulo 4.
    steps=masks(g);bad=0
    for x in deposit(n,g,B):
        z=Z.low(x)
        for j,y in enumerate(steps[1:],1):
            a=Z.low(x|y)
            if signs(j):z-=a
            else:z+=a
        bad|=int(np.bitwise_or.reduce(z))&3
        if bad&1:return 0
    return 1 if bad else 2

def rank_one(Z,n,g,B):
    dv=shift_amount(Z,n,g,B);sc=2-dv
    steps=masks(g)
    for x in deposit(n,g,B):
        S=[x|y for y in steps];A=[Z.get(i) for i in S]
        z=A[0].copy()
        for i,a in enumerate(A[1:],1):
            if signs(i):z-=a
            else:z+=a
        if dv:
            assert not np.any(z&((1<<dv)-1));z>>=dv
        for i,(p,a) in enumerate(zip(S,A)):
            if sc:a<<=sc
            if signs(i):a+=z
            else:a-=z
            Z.put(p,a)
    return sc

def sumprod(a,b):
    # Signed base-2^22 limbs; each inner product uses at most 2^11
    # terms and all caller amplitudes have absolute value <2^45.
    assert len(a)==len(b) and len(a)<=2048
    s=22;mask=(1<<s)-1
    al=a&mask;ah=a>>s;bl=b&mask;bh=b>>s
    return int(al@bl)+((int(al@bh)+int(ah@bl))<<s)+(int(ah@bh)<<(2*s))

def terminal(Z,n,d,M,h,B):
    t=n//2;a,b=[i for i in next(g for g in M[(d-1)%len(M)] if t in g) if i!=t]
    it,ia,ib=[1<<x for x in (t,a,b)]
    L=0
    if (d-1)&1:
        for x in deposit(n,(t,),B):
            c,s=Z.get(x),Z.get(x|it)
            L+=sumprod(c,c)-sumprod(s,s)
        Q=0
        for x in deposit(n,(t,a,b),B):
            def proj(x):return (Z.get(x)-Z.get(x|ia))-(Z.get(x|ib)-Z.get(x|ia|ib))
            c,s=proj(x),proj(x|it)
            Q+=sumprod(c,c)-sumprod(s,s)
        return F(2*L-Q,1<<(n+2*h+1))
    for x in deposit(n,(t,),B):
        c,s=Z.get(x),Z.get(x|it)
        c[(x&(ia|ib))==(ia|ib)]*=-1
        L+=sumprod(c,s)
    return F(L,1<<(n+2*h-1))


def compiled_pair(n,M,B,Z):
    # Expand only the first odd bank; no full-array gate passes.
    A,Bank=M[:2];m=len(A);N=1<<n
    def parity(x):
        x=x.copy()
        for k in (16,8,4,2,1):x^=x>>k
        return x&1
    def az(x,A):
        out=np.ones(len(x),dtype=np.int64)
        for g in A:
            mask=sum(1<<i for i in g)
            out[(x&mask)==mask]*=-1
        return out
    for start in range(0,N,B):
        X=np.arange(start,min(N,start+B),dtype=np.int32)
        z=(az(X,A)<<m)+((-1)**m)*(1-2*parity(X))
        Z.put(X,z)
    terms=0
    for I in range(1,(1<<m)-1):
        touched={v for i,g in enumerate(Bank) if I>>i&1 for v in g}
        TG=[g for g in A if set(g)&touched];a=len(TG)
        untouched=[g for g in A if not set(g)&touched]
        pins=sorted({w for g in TG for w in g}-touched)
        P=sum(1<<w for w in pins);T=sum(1<<w for w in touched)
        e=m+a-2*I.bit_count();assert e>=1
        z=(-1)**a*(1<<e)
        terms+=1<<(n-len(pins))
        for X in deposit(n,pins,B):
            X=X|P
            x=Z.get(X)+z*(1-2*parity(X&T))*az(X,untouched)
            Z.put(X,x)
    return m,terms

def run(n,M,d,word=None,block=None,use_pair=True):
    assert 3<=n<=18 and n%3==0
    W=word if word is not None else (40 if n==15 else 32)
    B=block if block is not None else (256 if n<=15 else 2048)
    assert 0<B<=2048
    Z=Words(1<<n,W);h=0;sc=[];start=0;info=None
    if d>=3 and use_pair:
        h,j=compiled_pair(n,M,B,Z);start=2;info=(h,j)
    for i in range(start,d-1):
        if i&1:
            ba=[]
            for g in M[i%len(M)]:
                a=rank_one(Z,n,g,B);h+=a;ba.append(a)
            sc.append(ba)
        else:
            for g in M[i%len(M)]:
                m=sum(1<<w for w in g)
                for q in deposit(n,g,B):Z.flip(q|m)
    z=terminal(Z,n,d,M,h,B)
    assert -1<=z<=1
    return z,h,Z.peak.bit_length(),Z.view_bytes(),sc,info

def self_test():
    R=Random(942710);n=6
    for i in range(50):
        M=[]
        for a in range(3):
            v=R.sample(range(n),n);M.append([tuple(v[j:j+3]) for j in range(0,n,3)])
        d=R.randrange(2,14);b=baseline(n,M,d)
        x=run(n,M,d,32,8);y=run(n,M,d,40,8,False);z=run(n,M,d,64,8)
        assert x[:2]==y[:2]==z[:2] and abs(float(x[0])-b)<1e-12
    return 50

def px(method):
    gc.collect()
    tracemalloc.start()
    try:
        v=method();mem=tracemalloc.get_traced_memory()[1]
    finally:tracemalloc.stop()
    return v,mem


def bench(n,d):
    fns=[lambda:run(n,matchings(n),d),lambda:run(n,matchings(n),d,use_pair=False),
         lambda:run(n,matchings(n),d,64),lambda:fast(n,matchings(n),d,True)]
    ts=[[] for i in fns]
    for i in range(9):
        for j in [(i+k)%4 for k in range(4)]:
            t=perf_counter();v=fns[j]();ts[j].append(perf_counter()-t)
            if j<3:assert v[0]==refexact(n)
            else:assert abs(F(v[0])-refexact(n))<=v[1]
    pk=[px(f)[1] for f in fns]
    assert pk[0] < (8<<n)
    print(n,d,'result / power / maxbits / state bytes / shift plans / prefix',run(n,matchings(n),d),
          'packed compiled/uncompiled packed/exact int64/fast float peak MiB',[round(p/(1<<20),6) for p in pk],
          'median ms',[round(1000*median(l),3) for l in ts],flush=True)
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--benchmark'])
    if sys.argv[1:]:print('independent controls',self_test())
    for n,d in ((15,16),(18,10)):
        if sys.argv[1:]:bench(n,d)
        else:print(n,d,run(n,matchings(n),d),flush=True)
