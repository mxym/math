"""Exact support-station tester. Rows of one same-sign shore have size twelve."""
from itertools import product
def vals(a,b,K,qq):
 # half-sign sums: parity of number of plus entries is a mod 2
 # (10 in balanced patterns, 9/11 in nonbalanced patterns).
 return {R for d in range((a+b)%2,21,2) for e in (0,1)
         for R in [18*d-172-21*qq-72*e-12*K] if R*R<=(23-12*a)*(23-12*b)}
assert [vals(0,0,0,s) for s in (1,-1)]==[{-13,23},{-7}]
assert [vals(0,1,0,s) for s in (1,-1)]==[{5},{11}]
assert [vals(1,1,0,s) for s in (1,-1)]==[set(),{-7}]
assert [vals(1,1,1,s) for s in (1,-1)]==[{11},set()]
assert [vals(1,1,-1,s) for s in (1,-1)]==[{-1},{5}]
assert 3*23+6*(-13)<0
def possible(m,h):
 # m pairs of unbalanced rows of opposite signs on own shore, h pairs on other shore
 balanced=12-2*m
 if m and 5*balanced+10*m!=11*(12-2*h)-14*h:return False
 if not balanced:return True
 # each nonempty equal residual class must satisfy the same zero row-sum.
 size=2-m+h
 return size>0 and balanced in (size,2*size)
assert not any(possible(m,h)and possible(h,m) for m,h in product(range(7),repeat=2))
from fractions import Fraction as F
from math import ceil
assert ceil((F(843941271446,71287623)+1772*F(11867800,213862869))/F(21418957,720077))==402
print("PASS all pair types and both twelve-point shores; five orthogonal fourfold groups impossible; scoped L024>=402.")
