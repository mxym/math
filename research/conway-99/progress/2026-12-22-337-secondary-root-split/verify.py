"""Finite integer verification for weighted valuable pairs in a one-flip pool."""
from math import lcm,comb

def admissible(x,y,a,b,c):
    if (x<2 and a) or (y<2 and b) or (x*y==0 and c):
        return False
    if a+b+c<x+y-5:
        return False
    dx=max(1,x*(x-1));dy=max(1,y*(y-1));dm=max(1,x*y)
    d=lcm(dx,dy,dm)
    def tot(k,h):
        return a*k*(k-1)*(d//dx)+b*h*(h-1)*(d//dy)+c*k*h*(d//dm)
    for k in range(max(0,5-y),min(x,5)+1):
        if tot(k,5-k)<(9,2,0)[min(k,5-k)]*d:
            return False
    return x<3 or y<3 or tot(3,3)>=3*d

minima=[0,0,0,0,0,0,2,4,6,11,16]
for n,m in enumerate(minima):
    def possible(w):
        return any(admissible(x,n-x,a,b,w-a-b) for x in range(n//2+1)
                   for a in range(w+1) for b in range(w-a+1))
    assert not any(possible(w) for w in range(m))
    assert possible(m) and m>=2*n-10
# For n>=10 use 16*binom(n,2)/binom(10,2), growing by at least two each step.
assert minima[10]>=2*10-10 and minima[10]*10>=2*comb(10,2)
assert 4*99381-10*27720==120324
print('Verified exact relaxed minima:',minima)
