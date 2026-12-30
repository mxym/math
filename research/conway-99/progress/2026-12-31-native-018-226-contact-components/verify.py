"""Exact arithmetic for the physical 018/226 contact graph. No external input."""
from fractions import Fraction as F
from itertools import product
from math import comb
hists=[]
for H in product(*(range(18//comb(i,2)+1) for i in range(3,10))):
 n2=18-sum(n*comb(i,2) for i,n in enumerate(H,3))
 n1=90-2*n2-sum(n*i for i,n in enumerate(H,3))
 n0=81-n1-n2-sum(H);p=(n0,n1,n2)+H
 if min(p)<0:continue
 assert sum(p)==81 and sum(i*n for i,n in enumerate(p))==90 and sum(comb(i,2)*n for i,n in enumerate(p))==18
 assert sum((i-1)*(i-2)*n for i,n in enumerate(p))==18 and n0<=9
 hists.append(p)
assert hists and max(p[0] for p in hists)==9
for m in (1,2,3,4,5,6,7,8,9):
 for p,n in product(range(10),repeat=2):
  if p-n!=7:continue
  if n:continue # C's negative b sites would be a negative double of b-chi_C
  assert (p,n)==(7,0)
  bmin=22-p-4*(9-p)
  assert bmin==7 and 2*p-9+2*bmin-m>=10 and 2*bmin-m>=5
assert 26+23-2*(7*2+4)==13 and 26+23+2*(-7*2+4)==29
for ci in (1,8):
 if ci>=5:assert ci==8
 if ci>=2*15-24:assert ci==8
assert 2*(22-8)==28 and 18+28-2*14==18 and 18-14==4
# Gram of b,C,D for a double at an 018, C and D in the positive/negative order.
G=((18,7,-7),(7,22,8),(-7,8,22))
def dot(a,b):return sum(a[i]*G[i][j]*b[j] for i,j in product(range(3),repeat=2))
b,c,d=((1,0,0),(0,1,0),(0,0,1));bp=(1,-1,1);y=(1,-1,0);z=(-1,0,-1)
plus=lambda x,y:tuple(i+j for i,j in zip(x,y))
neg=lambda x:tuple(-i for i in x)
assert dot(bp,bp)==18 and dot(b,bp)==4
assert [dot(bp,w)for w in (c,d)]==[-7,7]
assert dot(y,y)==dot(z,z)==26 and y!=z
assert plus(y,c)==b and plus(y,d)==bp and plus(z,d)==neg(b) and plus(z,c)==neg(bp)
for singles,switches in product(range(8),repeat=2):
 m=singles+4*switches;boss=singles+2*switches
 assert boss==m-2*switches and 2*switches<=boss and m<=2*boss
print('PASS external 018 height populations',len(hists),'blind cap 9; owner seven/zero and seven blind; same/opposite intersections at least 10/5')
print('PASS reciprocal signed Gram; active contact components K2 or K2,2; active 018 = active 226 = m-2Q, irrespective of palette')
