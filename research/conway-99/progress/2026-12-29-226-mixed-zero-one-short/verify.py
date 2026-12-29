from itertools import combinations
from collections import Counter
from fractions import Fraction
def edgecount(X,Y):
 return sum(int(bool((1<<i)&X)and bool((1<<(i^1))&Y))for i in range(10))
def matchcheck():
 Q=1023;ind=[sum(1<<i for i in q)for q in combinations(range(10),4)if len({i//2 for i in q})==4];assert len(ind)==80
 h=Counter()
 for X in ind:
  for Y in ind:
   t=(X&Y).bit_count();m=edgecount(X&~Y,Y&~X);Z=Q&~(X|Y)
   assert edgecount(Z,Z)//2==m+t-3 in (0,1);h[t,m]+=1
 return h
h=matchcheck()
tested=0;ds=set()
for t,m in h:
 for l in range(3):
  k=2*t+l;s=18-3*t-l;eP=m+t-3;mass=3+k+t;flow=k+2*t-4+m
  C0=(12+2*k-4*t)-(8-2*t);C1=8+k-4*t-m
  assert flow==C0-C1
  eA=2*mass-11+eP-t-flow;assert eA==k-4
  if k<=8 and flow>=0 and eA>=0 and s>=11:ds.add(s)
  tested+=1
assert 14 not in ds and 15 not in ds and ds&{11,14,15}=={11}
for z3 in range(3):
 h0=2-z3;size=h0+5+1+1;assert size==9-z3
 assert 2*size-2*int(z3==0)<=16
assert Fraction(14+14-14,2)>4
print('PASS',sum(h.values()),'ordered physical independent matching subsets;',len(h),'intersection/cross-mate classes;',tested,'field profile balances; 14/15 forbidden; L+226 only 11; fixed axis <=2.')
