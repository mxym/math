#!/usr/bin/env python3
"""Exact real LP vertices versus doubled, integer valuation optimization."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def linear(rows,k):
    A=[[Q(t) for t in r] for r in rows]
    for i in range(k):
        j=next((j for j in range(i,k) if A[j][i]), None)
        if j is None:
            return None
        A[i],A[j]=A[j],A[i]
        t=A[i][i]
        A[i]=[x/t for x in A[i]]
        for j in range(k):
            if j!=i and A[j][i]:
                t=A[j][i]
                A[j]=[u-t*v for u,v in zip(A[j],A[i])]
    return tuple(A[i][-1] for i in range(k))


def partner_rows(n,E,m):
    k=len(E)
    out=[]
    for j in range(k):
        out.append(tuple(-int(i==j) for i in range(k))+(0,))
        out.append(tuple(int(i==j) for i in range(k))+(m-1,))
    for v in range(n):
        iv=tuple(int(v in e) for e in E)
        if sum(iv)*(m-1)>m:
            out.append(iv+(m,))
    for mask in range(1,1<<n):
        C=tuple(int((mask>>u&1) and (mask>>v&1)) for u,v in E)
        room=mask.bit_count()-1
        if sum(C)>room and m*(room+1)>2*room*(m-1):
            out.append(C+(room*(m-1),))
    return tuple(dict.fromkeys(out))


def vertices(n,E,m):
    rows=partner_rows(n,E,m)
    k=len(E)
    out=set()
    for active in combinations(rows,k):
        x=linear(active,k)
        if x is not None and all(sum(a*b for a,b in zip(r,x))<=r[-1] for r in rows):
            out.add(x)
    return sorted(out)


def min_contact(n,E,m,b):
    K=max(b,default=0)
    def one(a):
        cap=0
        owners=list(range(n))
        for v,(i,j) in sorted([(v-a[i]-a[j],(i,j)) for v,(i,j) in zip(b,E)],reverse=True):
            if v<=0:
                break
            x,y=owners[i],owners[j]
            if x!=y:
                cap+=v
                for k in range(n):
                    if owners[k]==y:
                        owners[k]=x
        return m*sum(a)+(m-1)*cap
    return min(one(a) for a in product(range(K+1),repeat=n))



rng=Random(500081)
fixtures=[
 (3,((0,1),(0,2),(1,2))),
 (4,((0,1),(0,2),(1,2),(0,3),(1,3))),
 (4,((0,1),(0,2),(1,2),(0,3),(1,3),(2,3))),
 (4,((0,1),(1,2),(2,3),(0,3))),
 (4,((0,1),(0,2),(0,3))),
 (5,((0,1),(1,2),(2,3),(0,3),(0,4)))
]
tests=0
vtotal=0
for m in (3,4,5):
    for n,E in fixtures:
        V=vertices(n,E,m)
        vtotal+=len(V)
        choices=list(dict.fromkeys([(0,)*len(E),(1,)*len(E),(2,)*len(E)]
                      + [tuple(rng.randrange(3) for j in E) for i in range(22)]))
        for b in choices:
            h=max(sum(a*z for a,z in zip(b,x)) for x in V)
            assert min_contact(n,E,m,tuple(2*a for a in b))==2*h
            tests+=1
# Two vertex-disjoint tight triangles occur together: an upper certificate is
# the total degree bound of 18 divided by two.
# Each triangle uses x=(2 on the edge opposite the bridge, 1 on the others).
E=((0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(0,3))
assert min_contact(6,E,3,(2,)*len(E))==18
print("doubled contact:",len(fixtures)*3,"LP panels;",vtotal,"rational vertices;",tests,
      "weighted exact cases; two-tight-triangle uniform check: 18")
