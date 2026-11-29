#!/usr/bin/env python3
"""Literal nested partitions, mass identities and color-restricted factors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import prod

rng=Random(109157)
panels=layers=puretests=weighttests=bounded=0
for q in (3,4):
    for n in (4,5,6,7):
        for _ in range(12):
            pop=tuple(range(q))
            I=set(rng.sample(list(range(1,q)),rng.randint(1,q-1)))
            L=[None,{(j,) for j in pop if j not in I}]
            R=[None,{(j,) for j in I}]
            d=rng.randint(21,40)
            ints=[rng.randint(1,4) for _ in range(q-1)]
            weights=[Q(d-sum(ints),d)]+[Q(x,d) for x in ints]
            b=sum(weights[j] for j in pop if j not in I)
            norm=lambda X,j:sum((prod(weights[c] for c in w) for w in X),Q(0))/b**j
            alive=set(I); A=[None,Q(1)]; B=[None,norm(R[1],1)]
            for j in range(2,n+1):
                parts=[u+v for k in range(1,j) for u,v in product(L[k],R[j-k])]
                W=set(parts)
                assert len(parts)==len(W) and all(w[-1] in I for w in W)
                lookup={w[-1] for w in W if sum(c!=0 for c in w)==1}
                assert lookup==alive
                assert all((0,)*(j-1)+(i,) in W for i in alive)
                puretests+=len(I); layers+=1
                if j<n:
                    take={w for w in sorted(W) if rng.randrange(4)==0}
                    L.append(take);R.append(W-take)
                    alive-=set(w[-1] for w in take if sum(x!=0 for x in w)==1)
                else:
                    L.append(set());R.append(W)
                A.append(norm(L[j],j));B.append(norm(R[j],j))
                assert A[j]+B[j]==sum(A[k]*B[j-k] for k in range(1,j))
                for i in I:
                    left=norm({w for w in W if w[-1]==i},j)
                    right=sum(A[k]*norm({w for w in R[j-k] if w[-1]==i},j-k) for k in range(1,j))
                    assert left==right
                    weighttests+=1
                star=lambda X:{w for w in X if sum(x!=0 for x in w)>1}
                lhs=norm(star(W),j)
                rhs=norm(star(R[j-1]),j-1)+sum(weights[i] for i in pop if i not in I and i!=0)/b*B[j-1]
                rhs+=sum(A[k]*B[j-k] for k in range(2,j))
                assert lhs<=rhs
                bounded+=1
            for r in range(1,n):
                assert {w[:r] for w in W}.isdisjoint(w[-r:] for w in W)
            aa=[Q(0)]+[A[j]*b**j for j in range(1,n)]
            bb=[Q(0)]+[B[j]*b**j for j in range(1,n)]
            mu=B[n]*b**n
            for j in range(1,2*n-1):
                mult=sum(aa[i]*bb[j-i] for i in range(1,n) if 1<=j-i<n)
                xx=mult-(aa[j]+bb[j] if j<n else 0)
                want=(-1 if j==1 else mu if j==n else mult if j>n else 0)
                assert xx==want
            panels+=1
print(f"Literal partition panels / validated stages / pure-color checks: {panels} / {layers} / {puretests}")
print(f"Color-terminal exact recurrences / non-pure transfer bounds: {weighttests} / {bounded}")
