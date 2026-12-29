#!/usr/bin/env python3
"""Finite arithmetic for the short geometric counting proof; no solver required."""
from itertools import combinations
from math import comb
A=range(1,8)
def ip(i,j):return (i&j).bit_count()%2
B=[{i for i in A if ip(i,j)} for j in A]
assert all(len(t)==4 for t in B)
assert all(sum({i,j}<=t for t in B)==2 for i,j in combinations(A,2))
assert 7*comb(4,2)==2*comb(7,2)
lit=7*(14-4);blind=99-14-lit
assert (lit,blind)==(70,15)
assert 7*2==14 and 7+blind==22
# Sum(d-4)^2 = sum d^2 -8 sum d +16n.
stubs=22*14;wedges=2*comb(22,2)
assert stubs+2*wedges-8*stubs+16*(99-22)==0
n=0
for m in range(1,36):
 for blindP in range(min(m,15)+1):
  for blindR in range(16-blindP):
   if m-blindP!=m+15-blindR:continue
   assert (blindP,blindR)==(0,15)
   n+=1
 assert m+22-7==m+15
assert n==35 and [m for m in range(1,8) if 2*m<14]==list(range(1,7))
print('PASS: 21 full same-shore pairs; 70 bright / 15 blind; exact 22-set outside variance 0; unique exterior split at every 1≤m≤35.')
