"""Exhaust all feasible two-diagonal integer occupancies at the relaxed level."""
from itertools import product
from math import comb, ceil
from fractions import Fraction as F
checked=0
for u,v,w,x,d,e in product(range(3),range(3),range(3),range(3),range(3),range(3)):
 # u,v two orientations on one positive pair, w,x on the other.
 if d+e>3 or (d==2 and u+v>0) or (e==2 and w+x>0):continue
 a=u+v+w+x;b=d+e;k=a+b
 assert k<=10 and comb(k,4)>=k-3 and 4*(k//4)>=k-3
 if max(u,v,w,x)<=1:assert k<=6
 T=comb(a,4)+(a if b==3 else 0)
 assert T>=a-3 and T>=a+3*b-9
 assert comb(k,4)>=T
 checked+=1
assert checked>0
rates=[]
for n,expect in [(457,8173),(500,7710),(550,7172),(636,6246),(637,6235)]:
 m=ceil(F(42437446-34901*n,3241));assert m==expect
 rates.append((n,m,max(0,m-6237),max(0,ceil(F(m-6237,4)))))
assert rates[1][2:]==(1473,369) and rates[2][2:]==(935,234)
print("PASS",checked,"two-diagonal census profiles; (N,G-L22,quartets,mother-disjoint):",rates)
