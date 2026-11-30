#!/usr/bin/env python3
"""Exact finite checks for the announced cycle proposal and weighted envelope."""
from fractions import Fraction as F
from itertools import permutations,product
from collections import Counter
from math import prod


def canon(vertices):
    i = vertices.index(min(vertices))
    return vertices[i:]+vertices[:i]


def arcs(c):
    return tuple(zip(c,c[1:]+c[:1]))


def cycles(n,m):
    out = Counter()
    for k in range(2,min(n,m)+1):
        for rows in permutations(range(n),k):
            for cols in permutations(range(n,n+m),k):
                c = canon(tuple(j for xy in zip(rows,cols) for j in xy))
                out[c] += 1
        perlen = [v for c,v in out.items() if len(c) == 2*k]
        assert all(v == k for v in perlen)
        assert len(perlen) * k == prod(range(n-k+1,n+1))*prod(range(m-k+1,m+1))
    return out


def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)


def prim(k):
    return F(1,2**k)


def check_walks(n,m):
    cs=cycles(n,m)
    N=n+m
    arcs_all = [(i,j) for i in range(N) for j in range(N) if (i<n) != (j<n)]
    weights={(i,j):F(1,3+(i+2*j)%9) for i,j in arcs_all}
    B=tuple(tuple(weights.get((i,j),F(0)) for j in range(N)) for i in range(N))
    powers=[tuple(tuple(F(i==j) for j in range(N)) for i in range(N))]
    for i in range(1,2*min(n,m)+1):
        powers.append(mul(powers[-1],B))
    count=0
    for k in range(4,2*min(n,m)+1,2):
        Lsum = sum(prod(weights[e] for e in arcs(c)) for c in cs if len(c)==k)
        root=tuple(powers[k][i][i] for i in range(N))
        S=sum(root)
        assert Lsum <= S/k
        for i in range(N):
            recursive=sum(prod(B[x][y] for x,y in arcs((i,)+z))
                          for z in product(range(N),repeat=k-1))
            assert recursive==root[i]
        for c in cs:
            if len(c)!=k:
                continue
            w=prod(weights[e] for e in arcs(c))
            assert w<=prim(k)
            for j in range(1,7):
                rate=S/(k*(1-prim(k)))*(k*w/S)*(1-prim(k))*prim(k)**(j-1)
                keep=(w/prim(k))**(j-1)/j
                assert keep<=1 and rate*keep == w**j/j
                count+=1
            coeff=[F(1)]
            for j in range(1,9):
                coeff.append(sum(w**z*coeff[j-z] for z in range(1,j+1))/j)
                assert coeff[j]==w**j
    return count


def all_flows(n,m):
    for raw in product(range(-1,2),repeat=(n-1)*(m-1)):
        block=[list(raw[i*(m-1):(i+1)*(m-1)]) for i in range(n-1)]
        for row in block:
            row.append(-sum(row))
        block.append([-sum(row[j] for row in block) for j in range(m)])
        yield block


def cut(f):
    arcs0={(i,len(f)+j) if x>0 else (len(f)+j,i):abs(x)
           for i,r in enumerate(f) for j,x in enumerate(r) if x}
    seen=Counter()
    while arcs0:
        cur=min(arcs0)[0]
        path=[]
        while cur not in path:
            path.append(cur)
            cur=min(w for v,w in arcs0 if cur==v)
        cyc=canon(tuple(path[path.index(cur):]))
        size=min(arcs0[e] for e in arcs(cyc))
        seen[cyc]+=size
        for e in arcs(cyc):
            arcs0[e]-=size
            if not arcs0[e]:
                del arcs0[e]
    return seen


def check_flow(n,m):
    seen={}
    for X in all_flows(n,m):
        assert all(sum(r)==0 for r in X) and all(sum(r)==0 for r in zip(*X))
        pack=cut(X)
        key=tuple(sorted(pack.items()))
        assert key not in seen
        seen[key]=X
        reconstruct=[[0]*m for _ in range(n)]
        measure=F(1)
        for c,num in pack.items():
            for i,j in arcs(c):
                measure*=F(1,3+(i+2*j)%9)**num
                if i<n:
                    reconstruct[i][j-n]+=num
                else:
                    reconstruct[j][i-n]-=num
        assert reconstruct==X
        E=sum(2*x*x-((i+2*j)%3-1)*x for i,row in enumerate(X) for j,x in enumerate(row))
        W=F(1,29)**E
        assert W<=measure
    return len(seen)


if __name__ == "__main__":
    graphs=((2,2),(2,3),(3,3))
    counts=(sum(check_walks(*g) for g in graphs),sum(check_flow(*g) for g in graphs))
    assert counts == (228,93), counts
    print("PASS cycle envelope: exact Poisson rates and signed flow representatives",counts)
