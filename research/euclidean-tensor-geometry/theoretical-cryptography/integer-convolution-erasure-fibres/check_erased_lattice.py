#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

def rank(A,n):
    A=[list(map(Q,row)) for row in A]; k=0
    for j in range(n):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k];a=A[k][j]; A[k]=[x/a for x in A[k]]
        for i in range(k+1,len(A)):
            a=A[i][j];A[i]=[x-a*y for x,y in zip(A[i],A[k])]
        k+=1
    return k

def forward(g,u,n):
    a=u[:n];h=u[n:]
    b=tuple((h[t] if t<n else 0)+sum(k*a[t-j] for j,k in enumerate(g) if 0<=t-j<n)
            for t in range(n+len(g)-1))
    return a+b
def inverse(g,y,n):
    a=y[:n];b=y[n:]
    v=[v-sum(k*a[t-j] for j,k in enumerate(g) if 0<=t-j<n) for t,v in enumerate(b)]
    if any(v[n:]):return None
    return a+tuple(v[:n])

rank_tests=panels=counts=checks=0
for n,g in ((1,(0,1,1)),(2,(1,-1)),(2,(1,0,1)),(3,(-1,1))):
    d=2*n; N=d+len(g)-1
    cols=[forward(g,tuple(int(k==j) for k in range(d)),n) for j in range(d)]
    rows=list(zip(*cols)); assert rank(rows,d)==d
    box=list(product((-1,0,1),repeat=d))
    mapping={forward(g,x,n):x for x in box}
    assert len(mapping)==len(box)
    lo=[min(y[j] for y in mapping) for j in range(N)]
    hi=[max(y[j] for y in mapping) for j in range(N)]
    rnd=Random(91*n); pilots=[forward(g,x,n) for x in rnd.sample(box,min(13,len(box)))]
    for k in range(3):
        for E in combinations(range(N),k):
            C=[i for i in range(N) if i not in E]
            assert d-rank([rows[j] for j in C],d)<=k
            rank_tests+=1
            for y0 in pilots:
                brute=[x for y,x in mapping.items() if all(y[j]==y0[j] for j in C)]
                param=[]
                for vals in product(*(range(lo[i],hi[i]+1) for i in E)):
                    y=list(y0)
                    for j,a in zip(E,vals):y[j]=a
                    x=inverse(g,tuple(y),n)
                    if x is not None and all(-1<=c<=1 for c in x):
                        assert forward(g,x,n)==tuple(y)
                        param.append(x)
                assert sorted(brute)==sorted(param)
                counts+=len(param);panels+=1
                if param:
                    for j in range(d):
                        for u in (-1,0,1):
                            assert sum(x[j]<=u for x in param)==sum(x[j]<=u for x in brute)
                            checks+=1

rnd=Random(32812); rectangular=0
for _ in range(60):
    n=rnd.randrange(1,4);d=n*2;D=2;N=(n+D)*3
    F=[[[rnd.randrange(-2,3) for b in range(2)] for a in range(3)] for j in range(D+1)]
    rows=[[F[t-s][a][b] if 0<=t-s<=D else 0 for s in range(n) for b in range(2)]
          for t in range(n+D) for a in range(3)]
    if rank(rows,d)!=d:continue
    for e in range(6):
        erased=set(rnd.sample(range(N),e))
        assert d-rank([v for j,v in enumerate(rows) if j not in erased],d)<=e
        rectangular+=1
print("nullity checks / exact padded completion panels / points / lex prefix checks:",rank_tests+rectangular,panels,counts,checks)
