"""Exact endpoint audit for the combined occupancy and projection slack."""
from math import comb
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run without -O")


def dist72(x):
    r = x % 72
    return min(r, 72-r)


def projection_bound(f):
    # At most one of the 99 counts is nonzero mod 8.
    s = (14*f) % 8
    assert s in (0, 2, 4, 6)
    return Q(84*dist72(14*f)**2 + 14*dist72(14*f-9*s)**2
             + dist72(14*f+27*s)**2, 63)


def cap(f, n):
    t = 190-12*n  # largest counterexample at this n
    p = comb(f, 2)
    # Smallest h allowed by the two disjoint-source counts and original price.
    h = max(0, p - ((2399*t + 18600*f + 30223*n - 1049215)//292))
    return 972*f - 20*f*f + 36*t - 72*h


cells = {(f,n): cap(f,n) for f in range(55) for n in range(16)
         if cap(f,n)>=0}
assert cells == {(48,0):0, (49,0):184, (50,0):184, (51,0):144,
                 (49,1):40, (50,1):112, (51,1):72, (50,2):40, (51,2):0}
assert min(t*(8-t) for t in (1,3,5,7))*8*9 > max(cells.values())
assert 2*min(t*(8-t) for t in (2,4,6))*9 > max(cells.values())
for f in sorted({f for f,n in cells}):
    ceiling = max(b for (x,n),b in cells.items() if x==f)
    s = 14*f % 8
    assert projection_bound(f)+9*s*(8-s) > ceiling
    print(f, s, ceiling, projection_bound(f))

# Second derivation: loop through the possible heavy-pair counts directly.
# For fixed h,d, the greatest admissible a maximizes R, minimizes M, and
# keeps 9M+R fixed. We can test the necessary bounds with that a.
seen = set()
for n in range(16):
    t = 190 - 12*n
    for f in range(55):
        p = comb(f,2)
        for h in range(p+1):
            if 2399*t+18600*f+30223*n < 1049215+292*(p-h):
                continue
            for d in range(min(h,t//2)+1):
                a = min(t-2*d,p-h)
                b,c = p-h-a,h-d
                m = 8*(14*f)-(14*f+2*(a+2*b+4*(c+d)))
                r = 70*f+2*(7*a-2*b-20*c+16*d)
                assert 9*m+r == 972*f-20*f*f+36*(a+2*d)-72*h
                if min(m,r)<0:
                    continue
                assert 9*m+r <= 184 and (f,n) in cells
                assert projection_bound(f) > r
                seen.add((f,n))
assert seen
print("PASS: all rank-38 portfolios require T+12N >= 191")
