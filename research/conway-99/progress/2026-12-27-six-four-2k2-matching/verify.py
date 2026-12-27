#!/usr/bin/env python3
from itertools import product
from math import comb
def cost(n,s):
 a,b=divmod(s,n)
 return (n-b)*comb(a,2)+b*comb(a+1,2)
assert (cost(8,20),cost(4,10))==(16,8)
assert cost(8,20)+cost(4,10)>2*comb(5,2)
assert max(3*l+(18-3*l)//2 for l in range(5))==15
assert all(sum(x*x-x for x in t)==2*(1+t.count(0)) for t in product(range(3),repeat=4) if sum(t)==5)
assert [(a,b) for a,b in product(range(2),repeat=2) if 8+a+b<=8]==[(0,0)]
print("PASS five simultaneous roots impossible; separated triple <=15; 016 edge <=2; actual 222 inverse")
