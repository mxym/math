#!/usr/bin/env python3
"""Finite support checks accompanying the theoretical root-cap upper bound."""
from itertools import combinations,product
from math import comb
def solve():
 e=frozenset((i,j) for i,j in combinations(range(6),2) if (i^1)!=j)
 def d(q):return tuple(sum(i in v for v in q) for i in range(6))
 def pf(q):return d(q)==(1,)*6
 qs=list(map(frozenset,(q for q in combinations(e,6) if d(q)==(2,)*6)))
 assert len(e)==12 and len(qs)==20 and all(e-q in qs for q in qs)
 good=lambda a,b:all(pf(t)for t in(a&b,a-b,b-a,e-(a|b)))
 count=0
 for a,b,c in product(qs,repeat=3):
  if not good(a,b)or not good(a,c)or c in (b,e-b):continue
  count+=1
  assert sorted((len(a&b&c),len(e-(a|b|c))))==[0,3]
 assert count==96,count
 assert (2**2+6*2**2+12+24,2+6*2+6+12)==(64,32)
 assert 25+64-2*32==25 and 25+64//4-32==9
 for a,b,c in product((1,2),repeat=3):
  if (a,b)==(1,1):assert 9-a-b-c>4
  if (a,b)==(2,2):assert 9-a-b-c<=4
 for r in (14,16):
  for t in (14,16):
   assert (2*r-t)//2>4
 assert 4*99*comb(7,3)==13860 and 15029-13860==1169
 print('PASS 20 tip choices, 10 reflection orbits, 96 oriented double-Fano incidence patterns each force three same-shore common sites; cap 13860, complementary demand 1169.')
if __name__=='__main__':solve()
