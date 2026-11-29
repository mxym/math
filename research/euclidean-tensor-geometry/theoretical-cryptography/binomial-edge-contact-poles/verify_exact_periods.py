#!/usr/bin/env python3
"""Unweighted all-denominator family: integer upper and forest-mixture lower."""
from itertools import product
from fractions import Fraction as Q


def model(k):
    A=[]
    for i in range(k):
        A.extend([(0,i),(1,i),(2,i)])
    for i in range(k-1):
        A.extend([(3,i),(4,i),(5,i),(6,i)])
    d={v:i for i,v in enumerate(A)}
    E=[]
    def e(t,i,u,j):
        E.append(tuple(sorted((d[t,i],d[u,j]))))
    for i in range(k):
        e(0,i,1,i); e(1,i,2,i); e(2,i,0,(i+1)%k)
    for i in range(k-1):
        e(1,i,3,i); e(3,i,4,i); e(4,i,0,i+1)
        e(3,i,5,i); e(4,i,6,i)
    return A,tuple(E)


def forest(n,order,values):
    c=list(range(n))
    def root(v):
        while c[v]!=v:
            c[v]=c[c[v]]
            v=c[v]
        return v
    out=0
    num=0
    for t,(u,v) in sorted(zip(values,order),reverse=True):
        if t<=0:
            break
        i,j=root(u),root(v)
        if i!=j:
            c[i]=j
            out+=t
            num+=1
    return out,num


def integer_candidate(A,k,N):
    out=[]
    for typ,i in A:
        lo=i*N//k
        nxt=(i+1)*N//k
        out.append((lo,N-nxt,0,nxt,N-nxt,0,0)[typ])
    return tuple(out)


def f(A,E,N,a):
    return 2*sum(a)+forest(len(A),E,[N-a[u]-a[v] for u,v in E])[0]


panels=cases=0
for k in range(2,43):
    V,E=model(k)
    num=[0]*len(E)
    for j in range(k):
        F=tuple(e for i,e in enumerate(E) if (
              (i<3*k and (i%3!=0 or i!=3*j)) or
              (i>=3*k and ((i-3*k)%5 in (3,4)
                 or ((i-3*k)%5 in (0,2) and j==k-1)
                 or ((i-3*k)%5==1 and j!=k-1)))))
        assert forest(len(V),F,(1,)*len(F))[1]==len(F)
        D=set(F)
        for i,e in enumerate(E):
            num[i]+=e in D
    assert sum(num)==k*(6*k-3)-1
    for j in range(len(V)):
        assert sum(num[i] for i,e in enumerate(E) if j in e)<=2*k
    # Coefficient upper bounds are integer, but the lower support bound
    # delivered by the forest mixture is N * (6*k-3-1/k).
    for N in range(1,127):
        target=(6*k-3)*N-N//k
        assert target-1 < N*Q(sum(num),k) <= target
        assert f(V,E,N,integer_candidate(V,k,N))==target
        cases+=1
    if k==2:
        assert min(f(V,E,1,a) for a in product(range(2),repeat=len(V)))==f(V,E,1,integer_candidate(V,k,1))
        panels+=1
print("exact period family:",41,"denominators;",cases,"integer depths;",
      panels,"full small-envelope checks")
