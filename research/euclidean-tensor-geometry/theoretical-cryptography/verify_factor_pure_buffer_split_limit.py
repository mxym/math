
"""Archimedean obstruction to splitting the true prefix through a pure buffer."""
from fractions import Fraction as F
from random import Random
import sys

import numpy as np
from verify_factor_nonflat_matching_gram import matchings
from verify_factor_two_inverse_flag_decoder import update


def mask(G):return sum(1<<w for w in G)


def plan(n,M):
    t=n//2
    A=next(g for g in M[0] if t in g)
    u=min(set(next(g for g in M[1] if t in g))-{t})
    C=next(g for g in M[0] if u in g)
    assert not set(A)&set(C)
    return A,C


def physical_correlator(n,M,a,b):
    """No large state: restrict the X-chart truth table to the actual support."""
    assert not ((a&b).bit_count()&1)
    G=[mask(h) for h in M[1] if mask(h)&b]
    S=a|b
    for m in G:S|=m
    A=[]
    for W in M[0]:
        cell=mask(W);outer=cell&~S;flip=cell&b
        sub=lambda x:sum(((x>>w)&1)<<j for j,w in enumerate(W))
        def q(x):
            j=sub(x)
            return 6 if j==0 else -2*(-1)**j.bit_count()
        y=cell&S;T={}
        while True:
            z=outer;e=0
            while True:
                e+=q(y|z)*q((y^flip)|z)
                if z==0:break
                z=(z-1)&outer
            T[y]=e
            if y==0:break
            y=(y-1)&(cell&S)
        A.append((cell,T))
    x=S;tot=0
    while True:
        j=(a&x).bit_count()+sum(((x&h)==h)+(((x^b)&h)==h) for h in G)
        w=(-1)**j
        for c,C in A:w*=C[x&c]
        tot+=w
        if not x:break
        x=(x-1)&S
    return F(tot,1<<(2*n)),S.bit_count()


def independent_paulis(n,M,a,b):
    # Different chart and arithmetic: signed true R adjoint first, then
    # direct tensor product Pauli moments of the original cubic-phase state.
    R=np.array([a|(b<<n)],dtype=np.int64)
    C=np.array([1],dtype=np.int64)
    for G in M[1]:R,C=update(R,C,n,1,G)
    T={}
    for p in range(8):
        for q in range(8):
            T[p,q]=sum((-1)**(int(x==7)+int(x^p==7)+(x&q).bit_count()) for x in range(8))
    z=0
    for r,v in zip(map(int,R),map(int,C)):
        p=r&((1<<n)-1);q=r>>n
        for g in M[0]:
            i=sum(((p>>w)&1)<<s for s,w in enumerate(g))
            j=sum(((q>>w)&1)<<s for s,w in enumerate(g))
            v*=T[i,j]
        z+=v
    return F(z,1<<(n+len(M[1])))


def theorem(n,M):
    A,C=plan(n,M)
    if n==15:
        P=(0,1<<11)
        Q=(mask((1,6,8)),mask((6,8)))
        trial=F(3,100)
        expected=(F(0),F(-25,64),F(-23,256))
    else:
        P=(mask((9,10,17)),mask((9,17)))
        Q=(0,1<<5)
        trial=F(28,1000)
        expected=(F(-13,32),F(0),F(-21,256))
    assert (P[0]|P[1])&~mask(A)==0 and (Q[0]|Q[1])&~mask(C)==0
    conv=(P[0]|Q[0],P[1]|Q[1])
    output=tuple(physical_correlator(n,M,*r) for r in (P,Q,conv))
    assert tuple(v for v,s in output)==expected
    assert tuple(independent_paulis(n,M,*r) for r in (P,Q,conv))==expected
    a,b,c=expected;gap=abs(c-a*b)
    assert gap>2*trial*(1+abs(a)+abs(b))+4*trial**2
    return A,C,(max(s for v,s in output)),expected,trial


def independent_small(rounds=24):
    R=Random(226426);N=512;n=9;X=np.arange(N,dtype=np.int64)
    def H(T):
        A=T.copy()
        for w in range(n):
            B=A.reshape(-1,2,1<<w);x,y=B[:,0,:].copy(),B[:,1,:].copy()
            B[:,0,:]=x+y;B[:,1,:]=x-y
        return A
    G=[[],[]]
    for u in range(3):
        G[0].append([3*u+v for v in range(3)])
        G[1].append([3*v+u for v in range(3)])
    s=0
    for _ in range(rounds):
        L=R.sample(range(9),9)
        M=[[[L[z] for z in g] for g in B] for B in G]
        A=np.ones(N,dtype=np.int64)
        for g in M[0]:
            c=mask(g);A[(X&c)==c]*=-1
        A=H(A)
        for g in M[1]:
            c=mask(g);A[(X&c)==c]*=-1
        A=H(A)
        Z=int(A@A);assert Z==1<<(3*n)
        for __ in range(10):
            a=R.randrange(N);b=R.randrange(N)
            if (a&b).bit_count()%2:continue
            V=np.array([(-1)**(b&int(x)).bit_count() for x in X])
            c=F(int((V*A)@A[X^a]),Z)
            assert c==physical_correlator(n,M,a,b)[0]==independent_paulis(n,M,a,b)
            s+=1
    return rounds,s


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--test']):raise RuntimeError('Invalid flags.')
    for n,d in ((15,16),(18,10)):
        M=matchings(n)
        A,C,s,V,lb=theorem(n,M)
        print(n,d,'parties',A,C,'active signed sum wires',s,'means joint',tuple(map(str,V)),
              'trace distance >',str(lb),flush=True)
    if sys.argv[1:]:print('Independent exact integer tests:',independent_small())
