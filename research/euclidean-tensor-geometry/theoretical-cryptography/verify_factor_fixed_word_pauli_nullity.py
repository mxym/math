
"""Gate-only exact Pauli-nullity certificate for a single complete-bank word."""
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def masks(G):
    return tuple(sum(1<<w for w in g) for g in G)


def mod16_magnitude(n,program,uniform_x,y):
    l=len(program)-1+bool(uniform_x)
    if l==0:return 1
    F=masks(program[l-1]);b=l*(n//3)
    if l==1:b+=sum(bool(y&m) for m in F)
    else:b+=sum((y&m)==m for m in F)
    return 1+8*(b&1)


def witness(n,program,uniform_x,shift):
    """At most four local labels can distinguish any specific nonzero translation."""
    l=len(program)-1+bool(uniform_x)
    assert l>0 and shift
    G=next(g for g in program[l-1] if any((shift>>w)&1 for w in g))
    a=next(w for w in G if (shift>>w)&1);u,v=[w for w in G if w!=a]
    L=(0,1<<u,1<<v,(1<<u)|(1<<v))
    f=lambda x:mod16_magnitude(n,program,uniform_x,x)
    out=[x for x in L if f(x)!=f(x^shift)]
    assert len(out)&1
    return out[0]


def full(n,program):
    X=np.arange(1<<n,dtype=np.int64);T=np.ones(len(X),dtype=np.int64)
    for j,G in enumerate(program):
        if j:T=fw(n,T)
        for m in masks(G):T[(X&m)==m]*=-1
    return T


def fw(n,T):
    V=T.copy()
    for w in range(n):
        A=V.reshape(-1,2,1<<w);x,y=A[:,0,:].copy(),A[:,1,:].copy()
        A[:,0,:]=x+y;A[:,1,:]=x-y
    return V


def controls():
    R=Random(1122312);k=0;sweeps=0
    for j in range(32):
        n=(9,12,15)[j%3];d=1+R.randrange(6)
        X=np.arange(1<<n,dtype=np.int64)
        T=R.sample(range(n),n);G=[tuple(T[i:i+3]) for i in range(0,n,3)]
        B=[G]
        m=n//3
        for _ in range(1,d):
            U=R.sample(G,m);U=[R.sample(g,3) for g in U]
            G=[tuple(U[(i-r)%m][r] for r in range(3)) for i in range(m)]
            assert all(len(set(g)&set(h))<=1 for g in B[-1] for h in G)
            B.append(G)
        V=full(n,B)
        for mode,U in enumerate((V,fw(n,V))):
            l=d-1+mode;den=1<<(m*l)
            assert np.all(U%den==0)
            W=(U//den)&15
            Z=(W*W)&15
            Ys=range(1<<n) if n==9 else R.sample(range(1<<n),220)
            for x in Ys:
                assert int(Z[x])==mod16_magnitude(n,B,mode,x)
                k+=1
            if l:
                shifts=range(1,1<<n) if n==9 else R.sample(range(1,1<<n),96)
                for a in shifts:
                    y=witness(n,B,mode,a)
                    assert Z[y]!=Z[y^a]
                    sweeps+=1
    return 32,k,sweeps


def brute_paulicontrol():
    # Independent literal Pauli eigen-relation scan in a small one-bank case.
    n=6;N=1<<n
    V=full(n,[[(0,1,2),(3,4,5)]])
    X=np.arange(N,dtype=np.int64);good=[]
    for a in range(N):
        for b in range(N):
            S=(1-2*(np.bitwise_count(X&b)&1).astype(np.int64))*V[X^a]
            if np.array_equal(S,V) or np.array_equal(S,-V):good.append((a,b))
    assert good==[(0,0)]
    return N*N


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d in ((15,16),(18,10)):
        M=matchings(n);W=[M[j%len(M)] for j in range(d)]
        assert all(len(set(g)&set(h))<=1 for A,B in zip(W,W[1:]) for g in A for h in B)
        j=d-3
        S=W[:j]
        Y=[witness(n,S,True,1<<i) for i in range(n)]
        print(n,d,'prefix banks',j,'Pauli stabilizer nullity',n,
              'single-X-shift sample witnesses',Y,flush=True)
    if sys.argv[1:]:
        print('Independent integer controls (words, magnitudes, shift witnesses):',controls())
        print('Literal full small Pauli candidate checks:',brute_paulicontrol())
