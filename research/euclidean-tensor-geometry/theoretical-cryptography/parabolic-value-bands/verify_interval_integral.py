"""Independent exact rational interval arrangement integrator."""
from fractions import Fraction as F
from itertools import combinations


def value(line,x):
    return line[0]+line[1]*x


def covers(intervals,pt,x):
    return any(value(lo,x) <= pt <= value(hi,x) for lo,hi in intervals)


def layer_area(bands, left, right, M, K):
    # Input has fixed active affine section branches on (left,right).
    total=F(0)
    for r in range(M):
        for q in range(M):
            current=bands(r,q)
            if not current:
                continue
            older=[]
            for k in range(1,K+1):
                for lo,hi in bands((r-k)%M,(q+2*r*k-k*k)%M):
                    older.append(((lo[0],lo[1]-2*k),(hi[0],hi[1]-2*k)))
            lines={l for pair in current+older for l in pair}
            cuts={left,right}
            for p,s in combinations(lines,2):
                if p[1]!=s[1]:
                    x=F(s[0]-p[0],p[1]-s[1])
                    if left<x<right:
                        cuts.add(x)
            cuts=sorted(cuts)
            for a,b in zip(cuts,cuts[1:]):
                mid=(a+b)/2
                at=sorted(lines,key=lambda l:value(l,mid))
                for lo,hi in zip(at,at[1:]):
                    height=(value(lo,mid)+value(hi,mid))/2
                    if covers(current,height,mid) and not covers(older,height,mid):
                        total += ((hi[0]-lo[0])*(b-a)
                                  +(hi[1]-lo[1])*(b*b-a*a)/2)
    return total/(M*M)


def triangle(m):
    def f(r,q):
        return [((0,0),(m,-m))] if q==0 else []
    return f


def mixed(first):
    def f(r,q):
        intervals=[]
        if first and q%2==0:
            intervals.append(((-2,2),(2,-2)))
        if first and (q-r-1)%2==0:
            intervals.append(((0,-3),(0,-1)))
        if (q-3*r)%4==0:
            intervals.append(((0,1),(0,3) if first else (4,-1)))
        return intervals
    return f


for M,expected in [(1,F(1,3)),(3,F(86,315))]:
    assert layer_area(triangle(M),F(0),F(1),M,16)==expected
C=layer_area(mixed(True),F(0),F(1),4,16)+layer_area(mixed(False),F(1),F(2),4,16)
assert C==layer_area(mixed(True),F(0),F(1),4,24)+layer_area(mixed(False),F(1),F(2),4,24)


def raw(n):
    a={i*i+2*(u-v) for i in range(n+1)
       for u in range(n-i+1) for v in range(n-i-u+1)}
    off=2
    b={(u+v)**2+1-3*u-v for u in range(n-off+1)
       for v in range(n-off-u+1)}
    c={(2*u+v)**2+2*u+3*v for u in range(n+1) for v in range(n-u+1)}
    return len(a|b|c)


for n in (30,60,90,150,210,270):
    assert abs(raw(n)-C*n*n)<15*n
print("exact finite arrangements C=1/3, 86/315, %s; two cutoffs and six mixed raw-sector error checks PASS"%C)
