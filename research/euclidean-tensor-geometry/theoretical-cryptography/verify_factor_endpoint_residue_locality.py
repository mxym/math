
"""Gate-local low three bits of the complete-bank all-plus path numerator."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings


def masks(G):
    return [sum(1<<w for w in g) for g in G]


def oracle_symbols(n,program,full_x):
    """Return mod 8 numerator function on any label; never evolve a state."""
    d=len(program);m=n//3
    l=d-1+bool(full_x)
    C=masks(program[-1]) if not full_x else ()
    if l==0:
        return lambda y:(-1)**sum((y&a)==a for a in C)%8
    final_internal=program[l-1];J=n*(l-1)
    off=int(l>1);A0=m*(3+12*(l-2)) if l>=2 else 0
    B0=m*(1+8*(l-2)) if l>=2 else 0
    scale=pow(3,m*l,8)
    def query(y):
        L=y.bit_count()
        A,B=A0,B0
        for g in final_internal:
            a,b,c=(off+((y>>w)&1) for w in g)
            A+=a*b+a*c+b*c
            B+=a*b*c
        V=J+L
        base=scale*(1+6*J+2*L+4*(V*(V-1)//2-A+B))
        return base*(-1)**sum((y&a)==a for a in C)%8
    return query


def fw(T,n):
    A=T.copy()
    for w in range(n):
        S=A.reshape(-1,2,1<<w);x,y=S[:,0,:].copy(),S[:,1,:].copy()
        S[:,0,:]=x+y;S[:,1,:]=x-y
    return A


def run(n,M):
    X=np.arange(1<<n,dtype=np.int64);T=np.ones(len(X),dtype=np.int64)
    for j,G in enumerate(M):
        if j:T=fw(T,n)
        for b in masks(G):T[(X&b)==b]*=-1
    return T


def small_programs():
    R=Random(403587);cnt=0
    for it in range(36):
        n=(9,12,15)[it%3];m=n//3;d=1+R.randrange(6)
        P=R.sample(range(n),n);G=[tuple(P[k:k+3]) for k in range(0,n,3)]
        M=[G]
        while len(M)<d:
            a=R.sample(G,m);a=[R.sample(q,3) for q in a]
            H=[tuple(a[(i-r)%m][r] for r in range(3)) for i in range(m)]
            assert all(len(set(g)&set(h))<=1 for g in G for h in H)
            M.append(H);G=H
        T=run(n,M)
        for mode,W in enumerate((T,fw(T,n))):
            D=1<<(m*(d-1+mode))
            E=oracle_symbols(n,M,mode)
            # All labels on the 9-wire cases, independent random subset
            # on the two wider controls.
            Q=list(range(1<<n)) if n==9 else R.sample(range(1<<n),250)
            for t in Q:
                assert int(W[t])%D==0 and (int(W[t])//D)%8==E(t)
                cnt+=1
    return 36,cnt


def aff():
    return [[tuple(3*x+y for x in range(3) for y in range(3)
                  if (a*x+b*y)%3==k) for k in range(3)]
            for a,b in ((1,0),(0,1),(1,1),(1,2))]


def exact_pair():
    n=9;d=4;t=4
    p=aff()
    A=[p[j] for j in (2,1,0,1)]
    B=[p[j] for j in (1,3,0,1)]
    X=np.arange(1<<n)
    J,K=run(n,A),run(n,B)
    out=[]
    for mode in (0,1):
        H,L=map(lambda z:fw(z,n),(J,K)) if mode else (J,K)
        e=(d-1+mode)*n//3
        O=oracle_symbols(n,A,mode);D=oracle_symbols(n,B,mode)
        assert np.array_equal((H>>e)&7,(L>>e)&7)
        assert all(O(int(z))==D(int(z))==int(H[z]>>e)&7 for z in X)
    for S in (J,K):
        out.append(F(sum(int(a)*int(b) for a,b in zip(S,S[X^(1<<t)])),1<<(n*d)))
    assert out==[F(-13,512),F(25,128)] and out[1]-out[0]>F(1,10)
    return tuple(map(str,(*out,out[1]-out[0])))


def frozen():
    out=[]
    for n,d in ((15,16),(18,10)):
        M=matchings(n);B=[M[i%len(M)] for i in range(d)]
        assert all(len(set(g)&set(h))<=1 for G,H in zip(B,B[1:]) for g in G for h in H)
        t=n//2;x0=1<<t;g=next(g for g in B[-1] if t in g)
        x1=sum(1<<r for r in g)
        O=oracle_symbols(n,B,True)
        out.append((n,d,(d-1)*n,[O(v) for v in (0,x0,x1,(1<<n)-1)]))
    return out


if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--test"]):raise RuntimeError('Invalid flags.')
    if sys.argv[1:]:print('Independent integer Walsh controls (cases,labels):',small_programs(),flush=True)
    print('Same full residue functions; exact biases and gap:',exact_pair(),flush=True)
    print('Frozen gate-table-only (n,d,J,X residues on 0/t/triple/all):',frozen(),flush=True)
