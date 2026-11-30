
"""Exact one-use encoded idle and spectral no-go for repeatable minimal banks."""
from fractions import Fraction
from random import Random
import sys

import numpy as np

N=512
ROW=tuple(tuple(3*x+y for y in range(3)) for x in range(3))
COL=tuple(tuple(3*x+y for x in range(3)) for y in range(3))


def negative(B):
    masks=[sum(1<<w for w in g) for g in B]
    return np.array([x for x in range(N) if sum((x&m)==m for m in masks)%2],dtype=np.int64)


def gram(row,col):
    C=1-2*(np.bitwise_count(row[:,None]&col)&1).astype(np.int64)
    return C@C.T


def rref(A,p):
    S=A.copy()%p
    m,n=S.shape
    rank=0;I=[]
    for j in range(n):
        Q=np.flatnonzero(S[rank:,j])
        if not len(Q):continue
        q=rank+int(Q[0]);S[[rank,q]]=S[[q,rank]]
        S[rank]=S[rank]*pow(int(S[rank,j]),-1,p)%p
        which=np.arange(m)!=rank
        S[which]=(S[which]-S[which,j,None]*S[rank])%p
        I.append(j);rank+=1
        if rank==m:break
    return S,I


def proof_on_banks(A,B,keep_vector=False):
    i,j=negative(A),negative(B)
    assert len(i)==len(j)==148
    Q=gram(i,j)
    p=13;r=4
    assert r not in (0,N%p)
    E=Q-r*np.eye(len(i),dtype=np.int64)
    Z,I=rref(E,p)
    assert len(I)==147
    t,=set(range(len(i)))-set(I)
    v=np.zeros(len(i),dtype=np.int64)
    v[t]=1
    for l,k in enumerate(I):v[k]=-Z[l,t]%p
    assert not ((E@v)%p).any()
    mass=int(np.sum(v))%p;squared=int(v@v)%p
    assert mass and squared
    assert len(rref(E+1,p)[1])==148
    if keep_vector:
        assert (mass,squared)==(4,8)
    return (p,r,len(I),mass,squared)


def FWT(a):
    s=a.copy()
    for j in range(9):
        A=s.reshape((-1,2,1<<j))
        x,y=A[:,0,:].copy(),A[:,1,:].copy()
        A[:,0,:]=x+y;A[:,1,:]=x-y
    return s


def independent_gram_and_short_idle():
    i,j=negative(ROW),negative(COL)
    S=np.eye(N,dtype=np.int64)[i]
    X=FWT(S);Q1=np.zeros_like(X);Q1[:,j]=X[:,j]
    assert np.array_equal(FWT(Q1)[:,i],gram(i,j))
    # Scaled signed full-bank operations on explicit integer product vectors.
    def U(a):
        b=a.copy();b[i]=-b[i]
        c=FWT(b);c[j]=-c[j]
        return FWT(c)
    def product(zeros,ones):
        a=sum(1<<w for w in zeros);b=sum(1<<w for w in ones)
        assert not a&b
        e=np.arange(N,dtype=np.int64)
        return ((e&a)==0).astype(np.int64)*((e&b)==b).astype(np.int64)
    plus=product([0,4,8],[])-product([1,5,6],[])
    minus=product([3,7],[0,1,2])-product([4,8],[0,1,2])
    assert np.any(plus) and np.any(minus)
    assert not sum(plus) and not sum(minus) and int(plus@minus)==0
    assert np.array_equal(U(plus),N*plus)
    assert np.array_equal(U(minus),-N*minus)
    one=np.ones(N,dtype=np.int64)
    c=Fraction(int(one@U(one)),N*N)
    assert c==Fraction(27,64)
    assert (1+c)/2==Fraction(91,128) and (1-c)/2==Fraction(37,128)
    return str(c),(int(plus@plus),int(minus@minus))


def relabel_checks(trials=12):
    R=Random(191206)
    for _ in range(trials):
        P=R.sample(range(9),9)
        A,B=[tuple(tuple(P[v] for v in g) for g in M) for M in (ROW,COL)]
        assert all(len(set(a)&set(b))==1 for a in A for b in B)
        proof_on_banks(A,B)
    return trials


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('No flags.')
    print('Exact simple visible principal-angle certificate:',proof_on_banks(ROW,COL,True))
    print('Independent Walsh-Gram and exact one-use idle (overlap, witness norms^2):',
          independent_gram_and_short_idle())
    print('Independent wire relabelings:',relabel_checks())
