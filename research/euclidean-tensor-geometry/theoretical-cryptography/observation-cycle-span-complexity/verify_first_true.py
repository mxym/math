#!/usr/bin/env python3
"""Exact canonical-cycle counting in bounded-degree simple graphs."""
from fractions import Fraction as F
from itertools import product
from random import Random


def rank(cols,n):
    rows=[list(map(F,row)) for row in cols]
    p=0
    for j in range(n):
        k=next((i for i in range(p,len(rows)) if rows[i][j]),None)
        if k is not None:
            rows[k],rows[p]=rows[p],rows[k]
            for i in range(p+1,len(rows)):
                if rows[i][j]:
                    q=rows[i][j]/rows[p][j]
                    rows[i]=[u-q*v for u,v in zip(rows[i],rows[p])]
            p+=1
    return p


def gadget(n,clauses):
    def vec(i,bit):
        return tuple(bit if j==0 else int(j==i+1) for j in range(n+1))
    stages=[[[vec(i,a)] for a in (0,1)] for i in range(n)]
    for C in clauses:
        stages.append([[vec(i,1-a) for i,a in C[:j]]+[vec(*C[j])] for j in range(len(C))])
    m=len(stages)
    N=m
    E=[]
    for i,choices in enumerate(stages):
        for p in choices:
            p=p if len(p)>=2 else p*2
            s=i
            for j,z in enumerate(p):
                t=(i+1)%m if j+1==len(p) else N
                N+= j+1!=len(p)
                E.append((s,t,z))
                s=t
    return N,E


def cycles(N,E):
    used=[[] for _ in range(N)]
    for s,t,z in E:
        used[s].append((t,z))
    def dfs(s,b,A,B):
        for t,z in used[s]:
            if t==b:
                yield B+[z]
            elif t>b and t not in A:
                yield from dfs(t,b,A|{t},B+[z])
    for b in range(N):
        yield from dfs(b,b,{b},[])


def truth(n,C):
    return sum(all(any(bits[i]==a for i,a in cl) for cl in C)
               for bits in product((0,1),repeat=n))


def check(n,cl):
    N,E=gadget(n,cl)
    assert len({(s,t) for s,t,z in E})==len(E)
    assert all(s!=t and 1<=sum(z)<=2 for s,t,z in E)
    for v in range(N):
        assert 1<=sum(s==v for s,t,z in E)<=3
        assert 1<=sum(t==v for s,t,z in E)<=3
    q=rank([z for s,t,z in E],n+1)
    assert q==n+1
    ranks=[rank(c,n+1) for c in cycles(N,E)]
    total=2**n
    for c in cl:
        total*=len(c)
    assert len(ranks)==total and set(ranks)<= {n,n+1}
    bad=ranks.count(n)
    assert bad==truth(n,cl)
    return len(ranks),bad


def main():
    rng=Random(1519)
    cases=[(1,[]),(1,[[(0,1)]]),(1,[[(0,1)],[(0,0)]]),
           (2,[[(0,0),(0,1),(0,1)],[(1,1),(1,1)]])]
    for n in range(1,5):
        for j in range(9):
            cl=[[(rng.randrange(n),rng.randrange(2)) for z in range(rng.randrange(1,4))]
                for _ in range(rng.randrange(1,4))]
            cases.append((n,cl))
    c,b=map(sum,zip(*(check(n,cl) for n,cl in cases)))
    print('{} CNF gadget rings, {} canonical cycles, {} deficient witnesses PASS'
          .format(len(cases),c,b))


if __name__=='__main__':
    main()
