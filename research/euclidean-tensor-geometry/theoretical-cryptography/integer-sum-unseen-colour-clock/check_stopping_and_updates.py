"""Exact finite no-singleton and fibre persistence checks."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb


def stop_panels():
    cases=0
    for j in range(1,8):
        for m in range(1,8):
            for tau in (Q(1,2),Q(1,5),Q(1,11)):
                z=(1-tau)**j
                p=j*tau*(1-tau)**(j-1)
                v=sum(comb(j,k)*tau**k*(1-tau)**(j-k) for k in range(2,j+1))
                assert z+p+v==1
                # DP counts all no-singleton arrays, distinguishing an
                # array of only empty rows from those with a seen column.
                empty, seen=Q(1),Q(0)
                for _ in range(m):
                    empty,seen=empty*z,seen*(1-p)+empty*v
                assert seen==(1-p)**m-(1-tau)**(m*j)
                assert seen <= m*comb(j,2)*tau*tau*(1-p)**(m-1)
                cases+=1
    return cases


def obs(row,x):
    return tuple(sum(w*a[i] for w,a in zip(row,x)) for i in range(len(x[0])))


def dp_vectors():
    panels=[
        (((0,),(2,),(3,),(0,)), lambda a:0),
        (((0,0),(1,0),(0,1),(1,1)), lambda a:a[1]),
        (((0,0),(1,1),(1,-1),(0,0)), lambda a:0),
        (((0,0),(1,0),(0,1),(0,1)), lambda a:a[1]),
    ]
    start=steps=blocked=0
    for x, tag in panels:
        n=len(x)
        M=list(product((0,1),repeat=n))
        words=[y for y in sorted(set(permutations(x))) if tuple(map(tag,y))==tuple(map(tag,x))]
        for a,b in product(M,repeat=2):
            U={i for i in range(n) if not (a[i] or b[i])}
            F={y for y in words if obs(a,x)==obs(a,y) and obs(b,x)==obs(b,y)}
            base={y for y in words if all(y[i]==x[i] for i in range(n) if i not in U)}
            assert base <= F
            if F!=base:
                continue
            start+=1
            for c in M:
                W={i for i in U if c[i]}
                F1={y for y in F if obs(c,x)==obs(c,y)}
                B1={y for y in words if all(y[i]==x[i] for i in range(n)
                                          if i not in U-W)}
                assert B1 <= F1
                if len(W)<=1:
                    assert F1==B1
                    # Row complement does not change same-type collisions.
                    rev=tuple(1-i for i in c)
                    assert F1=={y for y in F if obs(rev,x)==obs(rev,y)}
                    steps+=1
                elif F1!=B1:
                    blocked+=1
    assert blocked>0
    return start,steps,blocked


if __name__ == "__main__":
    print("exact no-singleton probability panels:", stop_panels())
    print("initial isolated fibres / single-hit updates / double-hit exceptions:", *dp_vectors())
