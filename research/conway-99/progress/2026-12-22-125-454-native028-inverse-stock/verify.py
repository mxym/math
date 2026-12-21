#!/usr/bin/env python3
from math import comb
def L(n,t):
 q,r=divmod(t,n)
 return (n-r)*comb(q,2)+r*comb(q+1,2)
def slack(u,p):
 return p*(p-1)-u-L(4,2*p)-L(10,2*p+2*u)-max(0,2*u-p)
assert [slack(2,p) for p in (3,4)]==[1,4]
assert [slack(3,p) for p in (3,4,5,6)]==[-4,-1,2,7]
for e,c in enumerate([0,0,13,6,8,4]):assert c<=4+4*(5-e)
for k in range(1,5):
 assert k-1<=comb(k,2) and 2*k-3<=comb(k,2)
print('PASS: local positive-edge prices, oriented conversion and fiber lower bounds.')
