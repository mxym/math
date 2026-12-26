"""Integer checks of the cross-edge and exception ledgers. Zhang, Yongxian."""
from math import comb

def minpairs(s,m):
    q,r=divmod(m,s)
    return s*comb(q,2)+r*q
def bound(n):
    best=0
    for a in range(1,n+1):
        for b in range(1,n+1-a):
            for t in range(a*b+1):
                if minpairs(a,t)<=2*comb(b,2) and minpairs(b,t)<=2*comb(a,2):
                    best=max(best,t)
    return best
assert (bound(11),bound(12),bound(13))==(18,22,24)
q,r=divmod(303*56,693)
assert (q,r)==(24,336)
W4=(693-r)*q*(q-8)+r*(q+1)*(q+1-8)
assert W4==4*69972
assert max(n for n in range(461) if comb(n,2)+2*n<=460)==28
assert 69972-22*28*73==25004
print("PASS: ranged two-walk caps 18/22/24; 69,972 signed shared-edge units; at least 25,004 outside the exceptional 7-angle sector.")