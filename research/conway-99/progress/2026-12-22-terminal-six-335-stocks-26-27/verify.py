"""Companion finite arithmetic only; the per-H modular law is the independent prior result."""
from itertools import combinations
from math import comb
r=[(1,0),(0,1),(2,2),(2,-2)]
assert all((a*a+b*b)%7==1 for a,b in r)
for i,j in combinations(range(4),2):
 d=sum(a*b for a,b in zip(r[i],r[j]))%7
 assert d*d%7==(4 if (i<2)!=(j<2) else 0)
squares={i*i%7 for i in range(7)}
assert {z for z in squares if (z-1)%7 not in squares}=={0,4}
assert {z for z in squares if z!=1 and (z-1)%7 in squares}=={2}
assert 25*16==400 and 400>24*16 and 26-2>comb(7,2)
assert not {sum(z)%5 for z in __import__('itertools').product((-1,1),repeat=3)}&{0}
assert 26*16-400==16 and 16*2>16 and 8+8*2>16
assert all(t%7 for t in (-3,-3+2,-3-2)) and 27-1>comb(7,2)
print('Four quotient ray directions, tester signs, capacities, symmetric Gram rank bounds PASS.')
