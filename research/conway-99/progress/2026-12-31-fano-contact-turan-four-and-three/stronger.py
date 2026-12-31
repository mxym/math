"""The strengthening for n>=14. Also compile and run satellites.cpp."""
from math import comb
if not __debug__:raise RuntimeError("assertions required")
def tau(n,b):
    q,r=divmod(n,b)
    return b*comb(q,2)+q*r
def T(n):return (n*n+3)//6-n
assert (pow(3,3,7)*(3+16))%7==2
assert (-4*pow(3*(3+16),-1,7))%7==3
c=[];d=[];e=[]
for n in range(35):
    r=n-4
    c.append(min([tau(n,3)]+[2*r-t+max(c[r],comb(max(0,t-3),2))for t in range(min(20,r)+1)]))
    r=n-5
    d.append(min([c[n]]+[2*r-t+max(d[r],tau(t,2)) for t in range(min(5,r)+1)]))
    r=n-6
    e.append(min(d[n],2*r+e[r]) if r>=0 else d[n])
    assert e[n]>=T(n)
    if n>=14:assert e[n]==T(n)>tau(n,4)
for label,a in zip(('K5-free','K6-free','all'),(c,d,e)):print(label,*a)
# For r>=29 each of the following inequalities then holds by linearity.
for k,cut in [(4,20),(5,5),(6,0)]:
    assert 2*k<=12 and 2*k*29+k*k-6*k<=6*(2*29-cut)
    for a in range(6):
        assert T(a+k)-T(a)<=-(-(2*k*a+k*k-6*k)//6)
print('PASS n>=14: m1+m2 >= floor((n^2+3)/6)-n')
