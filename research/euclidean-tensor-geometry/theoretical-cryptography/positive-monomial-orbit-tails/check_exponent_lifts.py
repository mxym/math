#!/usr/bin/env python3
"""Exact reversible arithmetic tests for positive monomial and linear orbits."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mv(A,v):
    return tuple(dot(row,v) for row in A)


def tensor(a,b):
    return tuple(x*y for x in a for y in b)


def tests_positive_lift():
    panels=steps=zeros=0
    rng=Random(2531)
    for d in range(1,5):
        for _ in range(65):
            A=[[rng.randrange(-3,4) for _ in range(d)] for __ in range(d)]
            v=[rng.randrange(-3,4) for _ in range(d)]
            ell=[rng.randrange(-3,4) for _ in range(d)]
            C=[row+[val,0] for row,val in zip(A,v)]+[[0]*(d+2),ell+[1,0]]
            p=[[1+max(x,0) for x in row] for row in C]
            m=[[1+max(-x,0) for x in row] for row in C]
            B=[a+b for a,b in zip(p,m)]+[a+b for a,b in zip(m,p)]
            assert min(map(min,B))>=1
            x=tuple([1]*d+[2,2]+[1]*(d+2))
            start=[F(1,2**n) for n in x]
            assert set(start)<={F(1,2),F(1,4)}
            vn=v
            for n in range(10):
                seen=x[d+1]-x[2*d+3]
                exp=1 if n<2 else dot(ell,vn)
                assert seen==exp
                if n>=2:
                    vn=mv(A,vn)
                if n<=1:  # Keep one actual rational point replay small.
                    assert (F(1,2)**x[d+1] == F(1,2)**x[2*d+3])==(exp==0)
                steps+=1
                zeros+= seen==0
                x=mv(B,x)
            panels+=1
    return panels,steps,zeros


def gcd_free(A):
    D=[{a:1} if a>1 else {} for a in A]
    S=set(A)-{1}
    steps=0
    while True:
        pair=next(((a,b,gcd(a,b)) for a in S for b in S if a<b and gcd(a,b)>1),None)
        if pair is None:
            break
        a,b,g=pair
        S.remove(a);S.remove(b)
        S.update((g,a//g,b//g));S.discard(1)
        for row in D:
            va=row.pop(a,0);vb=row.pop(b,0)
            for q,w in ((g,va+vb),(a//g,va),(b//g,vb)):
                if q>1 and w:
                    row[q]=row.get(q,0)+w
        steps+=1
    assert all(gcd(a,b)==1 for a in S for b in S if a<b)
    for a,row in zip(A,D):
        ans=1
        for q,w in row.items():
            ans*=q**w
        assert ans==a
    return sorted(S),D,steps


def tests_gcd_tensor():
    panels=slices=split=0
    rng=Random(41)
    for sx in range(1,5):
        for _ in range(55):
            A=[rng.randrange(1,740) for _ in range(2*sx+2)]
            Q,D,t=gcd_free(A)
            Y=[F(A[2*i],A[2*i+1]) for i in range(sx+1)]
            v=[tuple(D[2*i].get(q,0)-D[2*i+1].get(q,0) for i in range(sx+1)) for q in Q]
            B=[[rng.randrange(-2,3) for i in range(sx)] for j in range(sx)]
            C=[row+[0] for row in B]+[[0]*sx+[1]]
            u=tuple(rng.randrange(-2,3) for _ in range(sx))+(1,)
            vv=[z[:-1]+(-z[-1],) for z in v]
            V=tuple(sum(tensor(x,x)[i] for x in vv) for i in range((sx+1)**2))
            M=tuple(tensor(a,b) for a in C for b in C)
            x=tuple(Y[:-1])
            for n in range(4):
                dif=tuple(dot(u,w) for w in vv)
                assert dot(tensor(u,u),V)==sum(y*y for y in dif)
                y=F(1)
                for a,e in zip(x,u):
                    y*=a**e
                assert (y==Y[-1]) == (not any(dif))
                xl=[]
                for row in B:
                    y=F(1)
                    for a,e in zip(x,row):
                        y*=a**e
                    xl.append(y)
                x=tuple(xl)
                V=mv(M,V)
                vv=[mv(C,w) for w in vv]
                slices+=1
            panels+=1;split+=t
    return panels,split,slices



def tests_periodic_cnf():
    from itertools import product
    from math import lcm
    p=(2,3,5,7)
    P=lcm(*p)
    rng=Random(96)
    panels=[(((0,0),),((0,1),)),(((0,0),(1,1),(3,0)),)]
    for t in range(38):
        panels.append(tuple(tuple((j,rng.randrange(2))
                            for j in rng.sample(range(4),rng.randrange(1,4)))
                            for _ in range(rng.randrange(1,9))))
    truepanels=residues=rows=0
    def false(clause,x):return int(all(x[j]!=b for j,b in clause))
    for clauses in panels:
        clock=[]
        for clause in clauses:
            q=lcm(*(p[j] for j,b in clause))
            z=tuple(false(clause,[int(n%r!=0) for r in p]) for n in range(q))
            clock.append(z);rows+=q
        initial=tuple(clock)
        satisfying=any(not sum(false(c,x) for c in clauses)
                       for x in product(range(2),repeat=4))
        seen=[]
        for n in range(2*P):
            x=[int(n%r!=0) for r in p]
            seen.append(sum(c[0] for c in clock))
            assert seen[-1]==sum(false(c,x) for c in clauses)
            clock=[c[1:]+c[:1] for c in clock]
        assert tuple(clock)==initial and seen[:P]==seen[P:]
        assert (0 in seen)==satisfying
        truepanels+=satisfying;residues+=2*P
    return len(panels),truepanels,residues,rows

if __name__=="__main__":
    print("Strictly positive two-value lifts / recurrence times / exact zero times:",*tests_positive_lift())
    print("Gcd-free panels / exact splits / tensor sum-square evaluations:",*tests_gcd_tensor())

    print("Boolean panels / satisfiable / periodic residues / permutation-state rows:",*tests_periodic_cnf())
