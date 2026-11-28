#!/usr/bin/env python3
"""Compare cost-filtered true generators with raw small-tree dynamic sets."""
from itertools import product
from math import gcd, prod
from random import Random


def egcd(a,b):
    s,t,u,v=1,0,0,1
    while b:
        q=a//b
        a,b=b,a-q*b
        s,u=u,s-q*u
        t,v=v,t-q*v
    return (a,s,t) if a>0 else (-a,-s,-t)


def lattice(m,e,vecs):
    rows=[list(v) for v in vecs]+[[m*(i==j) for j in range(e)] for i in range(e)]
    for i in range(e):
        j=next(j for j in range(i,len(rows)) if rows[j][i])
        rows[i],rows[j]=rows[j],rows[i]
        for j in range(i+1,len(rows)):
            b=rows[j][i]
            if not b:
                continue
            a=rows[i][i]
            g,p,q=egcd(a,b)
            x,y=rows[i],rows[j]
            rows[i]=[p*u+q*v for u,v in zip(x,y)]
            rows[j]=[-(b//g)*u+(a//g)*v for u,v in zip(x,y)]
        if rows[i][i]<0:
            rows[i]=[-x for x in rows[i]]
    return rows[:e]


def member(v,H):
    z=list(v)
    for i,h in enumerate(H):
        k,r=divmod(z[i],h[i])
        if r:
            return False
        z=[a-k*b for a,b in zip(z,h)]
    return not any(z)


def filtration(entries,m,e):
    kept=[]
    H=lattice(m,e,[])
    for key,v,q in sorted(entries):
        if not member(v,H):
            kept.append((key,v,q))
            H=lattice(m,e,[x[1] for x in kept])
    return kept


def tensor(x,y,m):
    return tuple(a*b % m for a,b in product(x,y))


def apply(tab,x,m):
    return tuple(sum(a*b for a,b in zip(row,x)) % m for row in tab)


def greedy(A,m,d):
    kept=[]
    H=lattice(m,d,[])
    while True:
        options=[]
        for i,(rank,c,tab) in enumerate(A):
            cur=[((0,0),(1,),())]
            for j in range(rank):
                upcoming=[
                    ((q[0]+k[0],q[1]+k[1]),tensor(a,b,m),q0+(n,))
                    for q,a,q0 in cur
                    for n,(k,b,_) in enumerate(kept)]
                cur=filtration(upcoming,m,d**(j+1))
            for key,vec,pointers in cur:
                w=apply(tab,vec,m)
                if not member(w,H):
                    options.append(((key[0]+c,key[1]+1),w,(i,pointers)))
        if not options:
            return kept
        x=min(options)
        if kept:
            assert kept[-1][0]<=x[0]
        kept.append(x)
        H=lattice(m,d,[z[1] for z in kept])


def compositions(n,k):
    if not k:
        if not n:
            yield ()
        return
    for x in range(1,n-k+2):
        for y in compositions(n-x,k-1):
            yield (x,)+y


def raw(A,m,nmax):
    # Bottom-up exact node counts; no span use in enumerating genuine states.
    out=[set() for i in range(nmax+1)]
    for n in range(1,nmax+1):
        for k,c,tab in A:
            for parts in compositions(n-1,k):
                for children in product(*(out[p] for p in parts)):
                    cost=c+sum(ck for ck,cv in children)
                    if cost>nmax:
                        continue
                    d=len(tab)
                    # Direct multilinear polynomial, rather than a filtered prefix.
                    uv=tuple(sum(t*prod(v[j] for (_,v),j in zip(children,I))
                                 for t,I in zip(tab[i],product(range(d),repeat=k))) % m
                             for i in range(d))
                    out[n].add((cost,uv))
    return [((c,n),v) for n,bank in enumerate(out) for c,v in bank]


def brute_span(vectors,m,d):
    seen={tuple(0 for _ in range(d))}
    for v in vectors:
        if v not in seen:
            seen={tuple((a+j*b)%m for a,b in zip(w,v))
                  for w in seen for j in range(m)}
    return seen


def test():
    rng=Random(8055509)
    checks=0
    dag_nodes=0
    witness_checks=0
    tested_rank4=0
    for m in (2,4,6,8,9):
        for zero_cost in (False,True):
            for trial in range(8):
                d=2
                ranks=[0,0,1,2,3+trial%2]
                A=[(k,0 if zero_cost else rng.randint(1,3),
                    tuple(tuple(rng.randrange(m) for _ in range(d**k)) for _ in range(d)))
                   for k in ranks]
                kept=greedy(A,m,d)
                true=raw(A,m,7)
                true_keys=sorted({k for k,v in true})
                for key in true_keys:
                    W=[v for k,v in true if k<=key]
                    V=[v for k,v,_ in kept if k<=key]
                    assert brute_span(W,m,d)==brute_span(V,m,d)
                    def rid(v):
                        return v[0]+2*v[1]
                    assert gcd(m,*(rid(v) for v in W))==gcd(m,*(rid(v) for v in V))
                    checks+=1
                for D in (q for q in range(2,m+1) if m%q==0):
                    cost_raw=min((key for key,(x,y) in true if (x+2*y)%D),default=None)
                    cost_dag=min((key for key,(x,y),_ in kept
                                  if (key[1] if zero_cost else key[0])<=7 and (x+2*y)%D),default=None)
                    assert cost_raw==cost_dag
                    witness_checks+=1
                for idx,(key,v,(sig,P)) in enumerate(kept):
                    k,c,tab=A[sig]
                    assert len(P)==k and all(p<idx for p in P)
                    assert key==(sum(kept[p][0][0] for p in P)+c,
                                 sum(kept[p][0][1] for p in P)+1)
                    dag_nodes+=1
                tested_rank4+=ranks[-1]==4
    A=[(0,0,((4,),)), (0,17,((2,),)), (0,2**80+5,((1,),))]
    out=greedy(A,8,1)
    assert [k[0] for k,_,_ in out]==[0,17,2**80+5]
    print(f"raw weighted filtration cuts {checks}; rank-four models {tested_rank4}")
    print(f"validated actual DAG nodes {dag_nodes}; earliest scalar failures {witness_checks}; rank-one composite jumps {len(out)}")


if __name__=="__main__":
    test()
