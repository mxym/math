#!/usr/bin/env python3
"""Check the exact arithmetic and palettes in the mixed-moment proof."""
from fractions import Fraction
n=2048
assert 44*32*n-(45**2-1)*32**2==811008
assert Fraction(704*(n//2)-811008,16*n)==Fraction(-11,4)
assert Fraction(-704*(n//2),16*n)==-22
palette=(-15,-11,-7,-3,1,5,9,13)
box={b:[a for a in palette if a-b in palette and a+b in palette]
     for b in (0,4,8,12)}
assert box=={0:list(palette),4:[-11,-7,-3,1,5,9],8:[-7,-3,1,5],12:[-3,1]}
for rank, sign, lo, hi in [
 (2,0,-Fraction(1,2),Fraction(3,2)),(2,1,-Fraction(1,2),Fraction(3,2)),
 (2,-1,-Fraction(1,2),Fraction(3,2)),(4,1,-Fraction(6,4),Fraction(10,4)),
 (4,-1,-Fraction(6,4),Fraction(10,4))]:
 k=Fraction(sign,2**(rank//2))
 if sign>=0: assert -1-4*k<lo
 else: assert -Fraction(11,4)-22*k>hi
assert 2*15*7<368-15 and 2*7*15<368-15
assert Fraction(5085696,13824)>367 and Fraction(5085696,13824)<=368
print('Exact exterior moments, signed palette, rank contradictions and conditional counts verified.')
