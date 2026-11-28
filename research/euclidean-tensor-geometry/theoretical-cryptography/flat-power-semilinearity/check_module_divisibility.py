#!/usr/bin/env python3
"""Compare vector equality, polynomial-module divisibility and derivatives."""
from itertools import permutations
from random import Random

def trim(f):
    while f and not f[-1]:
        f.pop()
    return f

def add(f,g):
    n=max(len(f),len(g))
    return trim([(f[i] if i<len(f) else 0)+(g[i] if i<len(g) else 0)
                 for i in range(n)])

def scale(f,a):
    return trim([a*x for x in f])

def multiply(f,g):
    if not f or not g: return []
    h=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j]+=x*y
    return trim(h)

def det(A):
    h=[]
    for perm in permutations(range(len(A))):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(len(A)) for j in range(i+1,len(A)))
        term=[sign]
        for i,j in enumerate(perm):
            term=multiply(term,A[i][j])
        h=add(h,term)
    return h

def adjoint(A):
    return [[scale(det([[A[i][j] for j in range(len(A)) if j!=r]
                         for i in range(len(A)) if i!=c]),(-1)**(r+c))
             for c in range(len(A))] for r in range(len(A))]

def mod(f,p):
    r=list(f)
    while len(r)>=len(p):
        c=r[-1]
        r=add(r,[0]*(len(r)-len(p))+scale(p,-c))
    return r

def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

def advance(A,e,v):
    for _ in range(e):
        v=mv(A,v)
    return v

def sumvec(vectors,n):
    out=[0]*n
    for v in vectors:
        out=[x+y for x,y in zip(out,v)]
    return tuple(out)

def derive(f):
    return [i*f[i] for i in range(1,len(f))]

def main():
    rng=Random(821)
    cases=zeros=deriv=counter=0
    matrices=[((2,),),((2,1),(0,2)),((2,1,0),(0,2,1),(0,0,2)),
              ((-3,1),(0,2)),
              ((0,0,0,-1),(1,0,0,1),(0,1,0,1),(0,0,1,1))]
    for A in matrices:
        n=len(A)
        B=[[[-A[i][j],1] if i==j else trim([-A[i][j]])
            for j in range(n)] for i in range(n)]
        p=det(B)
        adj=adjoint(B)
        for trial in range(140):
            ts=[(rng.randrange(9),tuple(rng.randrange(-3,4) for _ in range(n)))
                for _ in range(rng.randrange(1,7))]
            if trial%3==0:
                r=sumvec((advance(A,e,v) for e,v in ts),n)
                ts.append((0,tuple(-a for a in r)))
            zero=sumvec((advance(A,e,v) for e,v in ts),n)==(0,)*n
            allrem=[]
            for row in adj:
                f=[]
                for e,v in ts:
                    for a,g in zip(v,row):
                        f=add(f,[0]*e+scale(g,a))
                r=mod(f,p)
                allrem.append(r)
                if A[0][0]==2 and all(A[i][i]==2 for i in range(n)):
                    cur=f
                    ds=[]
                    for _ in range(n):
                        ds.append(mod(cur,[-2,1]))
                        cur=derive(cur)
                    assert (not r)==(not any(ds))
                    deriv+=1
            assert zero==(not any(allrem))
            cases+=1
            zeros+=zero
    A=((2,1),(0,2))
    assert mv(A,(0,1))!=(0,2) and mv(A,(0,1))[1]==2
    counter+=1
    p=[1,-1,-1,-1,1]
    T=matrices[-1]
    for j in range(4):
        e=tuple(int(i==j) for i in range(4))
        assert sumvec((tuple(k*a for a in advance(T,t,e))
                       for t,k in enumerate(p)),4)==(0,0,0,0)
        counter+=1
    print("module vector panels / full zero / derivative panels / named cases:",
          cases,zeros,deriv,counter)

if __name__=="__main__":
    main()
