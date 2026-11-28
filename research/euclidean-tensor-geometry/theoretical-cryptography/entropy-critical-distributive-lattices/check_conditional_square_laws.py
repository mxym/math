"""Check upper-set probability factorization and an independent torsion boundary."""
from collections import Counter
from itertools import combinations, product
from random import Random
from math import gcd,prod


def component(w):
    if w==1:return (0,1)
    N=1<<w
    t=[(2*N*N+i)*i for i in range(N)]
    tau=[tuple(pow(x,a) for a in range(1,w+1)) for x in t]
    assert len({t[i]+t[j] for i,j in combinations(range(N),2)})==N*(N-1)//2
    lines=[]
    for i,j in combinations(range(N),2):
        v=tuple(x-y for x,y in zip(tau[i],tau[j]))
        g=gcd(*v)
        lines.append(tuple(x//g for x in v))
    assert len(set(lines))==len(lines)
    return tuple(tau)


def build(seed,weight):
    rand=Random(seed)
    k=len(weight)
    P={(i,j) for i,j in combinations(range(k),2) if rand.randrange(2)}
    for h in range(k):
        P|={(i,j) for i,t in tuple(P) for s,j in tuple(P) if t==s}
    T=[component(w) for w in weight]
    grid=list(product(*(range(2**w) for w in weight)))
    D=[]
    for digit in grid:
        row=[]
        for i in range(k):
            d=1+sum(digit[j] for j in range(i) if (j,i) in P)
            tab=T[i][digit[i]]
            row.append(tuple(d*x for x in tab) if isinstance(tab,tuple) else (d*tab,))
        D.append(tuple(row))
    assert len(set(D))==len(D)
    U=[]
    for s in product((0,1),repeat=k):
        if all(not s[j] or s[i] for i,j in P):
            U.append(frozenset(i for i in range(k) if s[i]))
    return grid,D,U,P


def upper_square():
    panels=squares=atoms=0
    for seed in range(30):
        w=(1,1,2,1) if seed%2 else (2,1,1,2)
        idx,rows,upper,P=build(seed,w)
        tags=lambda B,row:tuple(row[i] for i in sorted(B))
        for U in upper:
            seen=Counter(tags(U,x) for x in rows)
            assert len(seen)==prod(2**w[i] for i in U) and len(set(seen.values()))==1
        for U,V in product(upper,repeat=2):
            p=Counter(tags(U,x) for x in rows)
            q=Counter(tags(V,x) for x in rows)
            b=Counter(tags(U&V,x) for x in rows)
            C=Counter((tags(U,x),tags(V,x),tags(U&V,x)) for x in rows)
            for (u,v,c),z in C.items():assert z*b[c]==p[u]*q[v]
            # No missing conditional product cells: count all compatible marginal pairs.
            for c,total in b.items():
                u={tags(U,x) for x in rows if tags(U&V,x)==c}
                v={tags(V,x) for x in rows if tags(U&V,x)==c}
                assert all((i,j,c) in C for i,j in product(u,v))
            squares+=1;atoms+=len(C)
        panels+=1
    return panels,squares,atoms


def finite_field():
    grids=lines=0
    for p in (2,3,5,7,11,13):
        S=list(product(range(p),repeat=2))
        for a,b in [(1,j) for j in range(p)]+[(0,1)]:
            sizes=Counter((b*x-a*y)%p for x,y in S)
            assert len(sizes)==p and set(sizes.values())=={p}
            lines+=1
        # These three lines form the M_3 and are all saturated.
        grids+=1
    return grids,lines


if __name__=="__main__":
    print("weighted law panels / conditional independence squares / joint records:",*upper_square())
    print("finite-field square panels / all critical lines:",*finite_field())
