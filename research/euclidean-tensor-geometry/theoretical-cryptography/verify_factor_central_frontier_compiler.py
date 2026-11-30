
"""Exact nonlocal central-flag compiler with a bounded live frontier."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import sys

import numpy as np


def popbits(x):
    while x:
        q=x&-x;yield q.bit_length()-1;x^=q


def normal_mul(L,v):
    return sum(((r&v).bit_count()&1)<<i for i,r in enumerate(L))


def trans_mul(L,v):
    x=0
    for i in popbits(v):x^=L[i]
    return x


def inverse(L):
    a=list(L);n=len(a);b=[1<<i for i in range(n)]
    for j in range(n):
        k=next(i for i in range(j,n) if a[i]>>j&1)
        a[j],a[k]=a[k],a[j];b[j],b[k]=b[k],b[j]
        for i in range(n):
            if i!=j and a[i]>>j&1:a[i]^=a[j];b[i]^=b[j]
    assert a==[1<<x for x in range(n)]
    return b


def label_rank(labels,n):
    def basis(A):
        D={}
        for x in A:
            while x:
                t=x.bit_length()-1
                if t not in D:D[t]=x;break
                x^=D[t]
        return tuple(D.values())
    V=basis(a|(b<<n) for a,b in labels)
    m=(1<<n)-1
    def sym(u,v):return ((((u>>n)&v&m)^((v>>n)&u&m)).bit_count()&1)
    r=len(basis(sum(sym(u,v)<<i for i,v in enumerate(V)) for u in V))
    return len(V),r//2,len(V)-r


def example(k,r,seed):
    n=k+r;R=Random(seed)
    fact=lambda i,x:((1<<i,0) if x else (0,1<<i))
    G=[]
    for j in range(r-1):
        i=j%k;f=(j+1)%k
        G.append((fact(k+j,0),fact(k+j+1,0),fact(i,j%2)))
        G.append((fact(k+j+1,0),fact(i,(j+1)%2),fact(f,(j+1)%2)))
        if j%7==0:
            G.append(tuple(fact(i,(i+j)%2) for i in range(k)))
    assert k==3
    obs=(0,1)
    L=[1<<i for i in range(n)]
    for _ in range(10*n):
        i=R.randrange(1,n);j=R.randrange(n-1)
        if j>=i:j+=1
        L[i]^=L[j]
    I=inverse(L)
    enc=lambda a,b:(normal_mul(L,a),trans_mul(I,b))
    P=[tuple(enc(*q) for q in z) for z in G]
    assert enc(*obs)==obs # physical single-wire Z_0
    assert all(not ((a&b).bit_count()&1) for z in P for a,b in z)
    assert all((a&v^b&u).bit_count()%2==0 for g in P for (a,b),(u,v) in combinations(g,2))
    assert all(label_rank(g,n)==(3,0,3) for g in P)
    return L,P,obs


def solve(L,gates,obs,k):
    n=len(L);I=inverse(L);q=1<<k;low=q-1
    def dec(a,b):
        x,y=normal_mul(I,a),trans_mul(L,b)
        assert x<=low
        return (x,y&low,y>>k)
    edges=[tuple(dec(*v) for v in g) for g in gates]
    O=dec(*obs)
    first={};last={}
    for j,ee in enumerate(edges+[(O,)]):
        for a,b,z in ee:
            for s in popbits(z):
                first.setdefault(s,j)
                last[s]=j
    outs={}
    ins={}
    for w,j in first.items():ins.setdefault(j,[]).append(w)
    for w,j in last.items():outs.setdefault(j,[]).append(w)
    ws=0;active=0
    for j in range(len(edges)+1):
        active+=len(ins.get(j,()));ws=max(ws,active);active-=len(outs.get(j,()))
    assert not active
    eye=np.eye(q,dtype=object);op={}
    def pauli(a,b):
        if (a,b) not in op:
            M=np.zeros((q,q),dtype=object)
            for x in range(q):M[x^a,x]=(-1)**(x&b).bit_count()
            op[a,b]=M
        return op[a,b]
    states={0:np.ones((q,q),dtype=object)};den=k;cost=0
    for j,E in enumerate(edges+[()]):
        for w in ins.get(j,()):
            states.update({p|(1<<w):v for p,v in states.items()});den+=1
        assert len(states)<=1<<ws
        if j==len(edges):break
        D={}
        for p,v in states.items():
            U=eye
            for a,b,z in E:U=U@(eye-(-1)**(z&p).bit_count()*pauli(a,b))
            A=4*eye-U
            D[p]=A@v@A.T;cost+=1
        states=D;den+=4
        for z in outs.get(j,()):
            Fd={}
            for p,v in states.items():
                x=p&~(1<<z)
                if x in Fd:Fd[x]=Fd[x]+v
                else:Fd[x]=v
            states=Fd
    assert sum(int(v.trace()) for v in states.values())==1<<den
    a,b,z=O
    return F(sum((-1)**(z&p).bit_count()*int((pauli(a,b)@v).trace()) for p,v in states.items()),1<<den),ws,cost


def direct(gates,obs,n):
    N=1<<n;A=np.ones(N,dtype=object);E=np.arange(N)
    def pauli(z,P):
        a,b=P;sign=np.array([(-1)**(int(x)&b).bit_count() for x in E],dtype=np.int64)
        return (z*sign)[E^a]
    d=n
    for g in gates:
        V=A
        for z in g:V=V-pauli(V,z)
        A=4*A-V;d+=4
    return F(int(A@pauli(A,obs)),1<<d)


def verify_examples():
    for r in (3,4,5):
        for seed in range(8):
            n=3+r
            L,P,O=example(3,r,92177+seed)
            assert solve(L,P,O,3)[0]==direct(P,O,n)
    r=96;n=r+3
    L,P,O=example(3,r,92177)
    b,w,cost=solve(L,P,O,3)
    dim,k,center=label_rank([v for g in P for v in g]+[O],n)
    assert w==2 and k==3 and abs(b)<=1
    max_weight=max((a|b).bit_count() for g in P for a,b in g)
    print('large nonlocal exact: n, gates, k, center, frontier, updates, max Pauli weight',
          n,len(P),k,center,w,cost,max_weight)
    print('physical single-bit bias',b,'approx',float(b),'exact numerator/denominator bits',
          b.numerator.bit_length(),b.denominator.bit_length())
    return 24


if __name__=='__main__':
    if not __debug__ or sys.argv[1:]:raise RuntimeError('No flags.')
    print('Independent dense exact scrambled checks:',verify_examples())
