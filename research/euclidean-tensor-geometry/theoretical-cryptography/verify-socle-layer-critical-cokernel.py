#!/usr/bin/env python3
"""Exact finite checks for socle-layer-critical-cokernel.md; stdlib only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from random import Random


def conditional_off_marks():
    total = 0
    # Three sources with a cycle of nonzero J-valued edges. Row assigned to
    # source's own left test is forbidden in its cross marks.
    for t in (1,2):
        r = 1 << t
        for src in range(3):
            seq = [u for u in product(range(r), repeat=3) if u[src]==0]
            table = Counter()
            # Enumerate every pair of right row images before imposing the
            # right equations. The second basis is independently permuted.
            for x,y in product(product(range(r),repeat=3),repeat=2):
                if x[src] or y[src]:
                    continue
                perm = lambda z: z if t==1 else ((z&1)<<1)|(z>>1)
                if any((a^perm(b)) for a,b in zip(x,y)):
                    continue
                marked = tuple((i+1, perm(y[i])) for i in range(3) if i!=src)
                table[marked] += 1
            assert len(table)==r**2 and set(table.values())=={1}
            total += len(seq)
    # Source with three parallel directions and diagonal row relation
    # x0+x1+x2=0; first target has disjoint coordinate rows and two
    # independent J-directions, second target only a line in J.
    table = Counter()
    relations = [(a,b,a^b) for a,b in product(range(2),repeat=2)]
    for A,B,C,D in product(relations,repeat=4):
        table[(A[1]^(B[2]<<1),C[2]^D[1])] += 1
    assert len(table)==8 and set(table.values())=={32}
    return total+sum(table.values())


def schur_checks():
    rng=Random(871)
    cases=0
    for name in ('Z8','square-zero-2'):
        if name=='Z8':
            add=lambda a,b:(a+b)%8
            neg=lambda a:(-a)%8
            mul=lambda a,b:(a*b)%8
            m=[0,2,4,6]
            J=[0,4]
            units=[1,3,5,7]
        else:
            add=lambda a,b:a^b
            neg=lambda a:a
            mul=lambda a,b: ((a&b)&1)^((a&1)*(b&6))^((b&1)*(a&6))
            m=J=[0,2,4,6]
            units=[1,3,5,7]
        sub=lambda a,b:add(a,neg(b))
        inv=lambda a:next(b for b in units if mul(a,b)==1)
        plus=lambda values: __import__('functools').reduce(add,values,0)
        for _ in range(1700):
            # Chunk 0 indexes (pivot 0, small 2), chunk 1 indexes (pivot 1, small 3).
            X = [[rng.choice(J) for _ in range(4)] for _ in range(4)]
            local=[]
            for i in range(2):
                a,b,c,d=rng.choice(units),*(rng.choice(m) for _ in range(3))
                X[i][i],X[i][i+2],X[i+2][i],X[i+2][i+2]=a,b,c,d
                local.append(sub(d,mul(c,mul(inv(a),b))))
            a,b,c,d=X[0][0],X[0][1],X[1][0],X[1][1]
            det=sub(mul(a,d),mul(b,c))
            inverse=[[mul(inv(det),v) for v in row] for row in ((d,neg(b)),(neg(c),a))]
            S=[[sub(X[i+2][j+2],plus(
                 mul(X[i+2][k],mul(inverse[k][l],X[l][j+2]))
                 for k,l in product(range(2),repeat=2))) for j in range(2)] for i in range(2)]
            assert S==[[local[0],X[2][3]],[X[3][2],local[1]]]
            cases+=1
    return cases


def module_moments():
    # H=Z4; marks as generators 1,2,4 with 4 representing the zero group.
    n=4
    sizes=(n,n//2,n-n//2)
    ntested=0
    results=[]
    for a in (0,2,1):
        c1=Counter()
        c2=Counter()
        powers=Counter()
        for u in product(range(4),repeat=n):
            for v in product(range(4),repeat=n):
                f,g=gcd(4,*u),gcd(4,*v)
                if gcd(f,g)!=1:
                    continue
                k=gcd(4,*((x+a*y)%4 for x,y in zip(v,u)))
                c1[f,g,k]+=1
                c2[f,gcd(g,a*f,4)]+=1
                powers[f,g]+=1
                ntested+=1
        # Conditional target kill probabilities are |image|^{-columns}.
        er=sum(Q(w,(4//f)**sizes[0]*(4//g)**sizes[1]*(4//k)**sizes[2])
               for (f,g,k),w in c1.items())
        ed=sum(Q(w,(4//f)**n*(4//g)**n) for (f,g),w in c2.items())
        # Direct ideal constraint aH_1 subset H_2 for all onto marks.
        good=[(f,g) for f,g in product((1,2,4),repeat=2) if gcd(f,g)==1 and (a*f)%g==0]
        expected=len(good)
        assert expected=={0:5,2:4,1:3}[a]
        assert abs(er-expected)<1 and abs(ed-expected)<1
        # Exact contribution of all boundary (not strict) marks tends to their count.
        count=0
        for f,g in good:
            assert c1[f,g,g]>=powers[f,g]*(1-Q(1,2**(n-1)))
            count+=Q(c1[f,g,g],(4//f)**n*(4//g)**n)
        assert count<=expected and expected-count<1
        results.append((str(er),str(ed),expected))
    return ntested,results


if __name__=='__main__':
    print("PASS exact generic conditional off tests:",conditional_off_marks())
    print("PASS exact local Schur tests:",schur_checks())
    print("PASS marked module moment fixtures:",module_moments())
