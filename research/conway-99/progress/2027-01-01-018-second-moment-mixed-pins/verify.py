"""Exact arithmetic, no optimization library or numerical tolerances."""
from fractions import Fraction as Q
from itertools import product
from math import comb
if not __debug__:
    raise RuntimeError("assertions required")
def energy(m,n):
    return 18*m+16*comb(m,2)+4*(n//2)
def cost(n,total,a,b):
    u,v=divmod(total,n)
    return (n-v)*(a*u-b)**2+v*(a*(u+1)-b)**2
assert energy(9,9)==754
assert 92-Q(22**2,99)==Q(784,9)
assert 28**2*754 + 81**2*Q(784,9)-2*28*81*252 == 19600
fixed=3*(252-243-18)**2+(-252+243-18)**2
assert fixed==972
front=[];outside=[]
for b,c,e in product(range(4),range(2),range(2)):
    x=6-2*b-3*c
    d=6-b-3*c-3*e
    if c+e>1 or min(d,x)<0:continue
    t=36-2*d-3*e
    z=81-t-d-e
    assert z>=46 and t>=24
    f=18**2*x+63**2*b+144**2*c+cost(14-x-b-c,36,28,99)
    g=18*100+(z-18)*324+t*49+d*16+e
    front.append(f);outside.append(fixed+f+g)
assert min(front)==6786 and min(outside)==21056
assert fixed+6786+1800+28*324+24*49==19806>19600
assert 9*energy(8,8)-84*64==96
assert 64+35>96 and 2*64>96
# Delete the pins and inspect the 3 by 3 shared board.
shapes=set()
for a in product((0,1),repeat=9):
    r=[sum(a[3*i:3*i+3])for i in range(3)]
    c=[sum(a[i::3])for i in range(3)]
    if r.count(3)>1 or c.count(3)>1:continue
    if sum(a)>=7:shapes.add((tuple(sorted(r)),tuple(sorted(c))))
assert shapes=={((2,2,3),(2,2,3))}
A={t:cost(16,64-2*t,3,8)+cost(2,t,3,16)for t in range(8,17)}
assert list(A.values())==[48,39,30,39,48,75,102,147,192]
possible=[]
for n,t,u in product(range(9),A,A):
    cap=9*energy(8,n)-84*64
    if t+u>=16+n and A[t]+A[u]<=cap:possible.append((n,t,u,cap))
assert possible==[(8,12,12,96)]
assert 2*A[12]+9*(12-8)>96
print("PASS mixed residuals: 19806 > 19600; only (8,12,12,96) before blind-site charge")
