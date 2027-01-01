from math import comb
from fractions import Fraction as Q
def beta(M,L):
    q,r=divmod(M,L)
    return L*q*q+(2*q+1)*r
def cap(n):
    return 15*n+6*comb(n,2)-2*max(n-11,0)+4*(3*n//2)
def proj(n,U,t):
    W=15*n; A=14*t; D=A+2*t*(t-1); V=3*n*t
    assert U*D>A*A and U*V<=A*W
    return Q(D*W*W-2*A*W*V+U*V*V,U*D-A*A)
assert beta(180,50)==660>cap(12)==646
assert [proj(12,57-t,t) for t in (3,4)]==[648,Q(16416,23)]
assert beta(150,46)==498>cap(10)==480
assert proj(10,53,4)>480 # excludes any all-eight triple with four common sites
assert beta(150,47)==486>480
s=[proj(10,47+q,q) for q in (1,2,3)]
assert min(s)>480
def tariff(j,f):return (13929579*j-6954955+748548+29806*(54-f)+6507)//6508
print('PASS three native: F<=11; four native: F<=9.',s,'N=0 tariffs',tariff(3,11),tariff(4,9))
