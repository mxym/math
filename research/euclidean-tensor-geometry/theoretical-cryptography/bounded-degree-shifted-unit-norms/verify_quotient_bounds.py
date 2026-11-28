"""Independent finite-lattice analogue, with torsion and signed generators."""
from collections import deque
from itertools import combinations, product
from fractions import Fraction
from math import gcd

def det(cols):
    a,b,c = cols
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
          - a[1]*(b[0]*c[2]-b[2]*c[0])
          + a[2]*(b[0]*c[1]-b[1]*c[0]))
groups, state_total=0,0
g0=((1,1,0),(1,-1,1),(-2,1,-1),(1,-2,2),(0,0,-1),(-1,2,0))
for a,b,w in product(range(2,7), range(2,7), range(1,5)):
    for x,y in combinations(g0,2):
        P=((a,0,0),(0,b,0),(0,0,w))
        I=0
        for cols in combinations(P+(x,y),3):
            I=gcd(I,abs(det(cols)))
        count=(a*b*w)//I
        init=(0,0,0)
        Q=deque([init])
        seen={init}
        while Q:
            h=Q.popleft()
            for g in (x,y):
                u=tuple((hh+gg)%mm for hh,gg,mm in zip(h,g,(a,b,w)))
                fc=tuple(Fraction(hh+gg,mm) for hh,gg,mm in zip(h,g,(a,b,w)))
                assert tuple(v-v.__floor__() for v in fc)==tuple(Fraction(uu,mm) for uu,mm in zip(u,(a,b,w)))
                if u not in seen:
                    Q.append(u); seen.add(u)
        assert len(seen)==count
        groups+=1; state_total+=count
print("PASS:",groups,"finite quotients,",state_total,"states agree with the independent minors formula")
