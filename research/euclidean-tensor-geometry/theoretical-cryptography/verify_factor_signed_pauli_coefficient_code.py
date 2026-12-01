
"""Exact real bias from a bounded-width signed Pauli coefficient code."""
from fractions import Fraction as F
from random import Random
import sys

import numpy as np


def bits(x):
    while x:
        y=x&-x;yield y.bit_length()-1;x^=y


def invert(L):
    A=list(L);n=len(A);B=[1<<j for j in range(n)]
    for j in range(n):
        k=next(k for k in range(j,n) if A[k]>>j&1)
        A[j],A[k]=A[k],A[j];B[j],B[k]=B[k],B[j]
        for k in range(n):
            if j!=k and A[k]>>j&1:A[k]^=A[j];B[k]^=B[j]
    assert A==[1<<j for j in range(n)]
    return B


def mul(A,b):return sum(((a&b).bit_count()&1)<<j for j,a in enumerate(A))
def tmul(A,b):
    u=0
    for i in bits(b):u^=A[i]
    return u


def physical(m,seed):
    n=2*m+1;t=n-1
    R=Random(seed);L=[1<<j for j in range(n)]
    for _ in range(10*n):
        j=R.randrange(n-1);i=R.randrange(n-1)
        if i>=j:i+=1
        L[j]^=L[i]
    inv=invert(L);G=[]
    for i in range(m):
        for mode in (0,1):
            G.append(tuple((mul(L,1<<v),0) if mode else (0,tmul(inv,1<<v))
                           for v in range(2*i,2*i+3)))
    O=(0,1<<t);assert tmul(inv,1<<t)==1<<t
    return G,O,L


def compile_word(G,O,L):
    n=len(L);assert n%2;inv=invert(L);m=n//2;t=n-1
    # Check the supplied binary coordinate chart against the physical labels.
    for j,g in enumerate(G):
        k=j//2;mode=j%2
        E=tuple((1<<i,0) if mode else (0,1<<i) for i in range(2*k,2*k+3))
        assert tuple((mul(inv,a),tmul(L,b)) for a,b in g)==E
    assert (mul(inv,O[0]),tmul(L,O[1]))==(0,1<<t)
    # Operator product in its true left-to-right order:
    # U^T O U, with variables independently attached to each occurrence.
    Fw=[[] for i in range(n)]
    for side,sites in ((0,range(m)),(1,range(m-1,-1,-1))):
        if side:Fw[t].append((-1,0,0)) # fixed central readout Z
        for j in sites:
            for mode in ((0,1) if side==0 else (1,0)):
                for k in range(3):
                    Fw[2*j+k].append((j,2*side+mode,mode))
    def gate(w,Ls,Rs):
        phase=parity=0
        for j,i,a in Fw[w]:
            s=1 if j<0 else (((Ls if j==w//2-1 else Rs)>>i)&1)
            if a:phase^=(parity&s)
            else:parity^=s
        return 0 if parity else (-1)**phase
    def local_weight(l,m,r):
        q=(-1)**(l.bit_count()+m.bit_count()+r.bit_count())
        for j in range(4):
            if not ((l|m|r)>>j&1):q*=-3
        return q
    S=np.zeros((16,16),dtype=object)
    # One sum for the internal wire, then weighted boundary-matrix transfer.
    for j in range(m):
        W=[gate(2*j+1,0,q) for q in range(16)]
        for l in range(16):
            for r in range(16):
                S[l,r]=sum(W[q]*local_weight(l,q,r) for q in range(16))
        if j==0:
            A=np.array([gate(0,0,l) for l in range(16)],dtype=object)@S
        else:
            B=np.array([[gate(2*j,l,r) for r in range(16)] for l in range(16)],dtype=object)
            A=A@B@S
    Q=sum(int(A[r])*gate(2*m,r,0) for r in range(16))
    return F(Q,1<<(4*len(G)))


def independent(G,O,n):
    N=1<<n;X=np.arange(N);T=np.ones(N,dtype=object)
    def step(T,a,b):
        signs=np.array([(-1)**(int(x)&b).bit_count() for x in X],dtype=np.int64)
        return (T*signs)[X^a]
    for g in G:
        Q=T
        for a,b in g:Q=Q-step(Q,a,b)
        T=4*T-Q
    return F(int(T@step(T,*O)),1<<(n+4*len(G)))


def verify():
    for m in (1,2,3,4):
        for s in range(5):
            G,O,L=physical(m,774551+s)
            assert compile_word(G,O,L)==independent(G,O,2*m+1)
    m=49;n=2*m+1
    G,O,L=physical(m,774551)
    x=compile_word(G,O,L)
    assert x!=0 and abs(x)<=1
    print('Nonlocal chain, wires / true cubic reflections / max Pauli factor weight:',
          n,len(G),max((a|b).bit_count() for g in G for a,b in g))
    print('Exact signed physical bias:',x,'approx',float(x))
    return 20


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('Invalid flags.')
    print('Independent dense controls:',verify())
