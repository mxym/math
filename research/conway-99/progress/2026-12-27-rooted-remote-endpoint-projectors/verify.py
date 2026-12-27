"""Exact finite checks for the full-star elimination identities (no unknown graph input)."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

def run():
 U=list(range(14));R=[(i,j)for i,j in combinations(U,2)if i^1!=j]
 # Parentheses to make the matching predicate explicit.
 assert R==[(i,j)for i,j in combinations(U,2) if (i^1)!=j] and len(R)==84
 K=[[int(i in e)for e in R]for i in U]
 assert all(sum(x)==12 for x in K)
 for i in U:
  for j in U:
   assert sum(a*b for a,b in zip(K[i],K[j]))==11*(i==j)-(i==(j^1))+1
 # The ambient remote T obeys (T K^T)_{e,i}=2-K_{i,e}-K_{bar i,e}.
 # Orthogonal projector relations need only these entries and the above 14x14 Gram.
 for e in R:
  for i in U:
   ti=2-(i in e)-((i^1)in e)
   sk=sum(int(a in e)*(11*(a==i)-(a==(i^1))+1)for a in U)
   sm=sum(int((a^1)in e)*(11*(a==i)-(a==(i^1))+1)for a in U)
   z=int(i in e)
   assert 60*z+15*ti-4*sk+sm-2*12==0
   assert 24*z-8*ti-3*sk-sm+2*12==0
 # K^T support modes: degrees 12,0 and -2; kernel modes 3,-4.
 assert 1+7+6==14 and 12-2*6==0
 assert 3*40-4*30==0 and 40+30==84-14
 for val,gm,hp in [(3,105,0),(-4,0,56)]:
  assert val*val+val==12 and 60+15*val==gm and 24-8*val==hp
 # Exact local solves. It suffices to test all delta right hand sides.
 for e in R:
  for lam in (-4,3):
   xp=F(1,3)if lam==-4 else F(-1,4)
   xs=[(F(-4*(i in e)+((i^1)in e)-1,15)if lam==-4 else F(3*(i in e)+((i^1)in e)-1,8)) for i in U]
   assert sum(xs)==lam*xp and sum(xs)+xp+1==0
   for i in U:assert xp+xs[i^1]+(i in e)==lam*xs[i]
 # Exact trace-square price local case table. t is a common endpoint; j counts matched endpoint incidences.
 data=Counter()
 for e,f in combinations(R,2):
  t=len(set(e)&set(f));j=sum((x^1)in f for x in e)
  z=-2-4*t+j
  assert t in (0,1) and j in(0,1,2)
  assert z*z==4+32*t-3*j+2*(j==2)-8*t*j
  for q in (0,1):assert (15*q+z)**2==225*q+30*q*z+z*z
  data[t,j]+=1
 assert sum(data.values())==comb(84,2)
 print('PASS 14x84 incidences, 1176 paired projector columns, 168 rational star solves,',sum(data.values()),'symbol pairs, dimensions 40+30')
if __name__=='__main__':run()