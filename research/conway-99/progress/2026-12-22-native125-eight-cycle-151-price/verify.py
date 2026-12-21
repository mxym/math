#!/usr/bin/env python3
"""Exact signed-phase table and legal rung-factor counts for 125 eight-cycles."""
from itertools import product,combinations
from collections import defaultdict
mx={};eq=defaultdict(set)
for a in product((-1,0,1),repeat=8):
 d=[-a[i]-a[(i+1)%8] for i in range(8)]
 if min(d)<0:continue
 m=sum(d[::2]);assert m==sum(d[1::2])
 p=a.count(1);t=sum(d[i]*(d[(i+3)%8]+d[(i+5)%8]) for i in (0,2,4,6))
 mx[m]=max(mx.get(m,-1000),t-p)
 assert t-p<=m*(m-1)
 if t-p==m*(m-1):eq[m].add((p,d.count(2),t))
assert [mx[i] for i in range(9)]==[0,0,2,5,8,13,18,24,32]
assert dict(eq)=={0:{(0,0,0)},1:{(0,0,0),(1,0,1)},2:{(0,0,2),(1,0,3),(2,1,4)}}
def factors(t):
 e=set()
 for j in range(4):
  e.add((2*j,2*j+1))
  for k in (0,1):e.add(tuple(sorted((2*j+k,2*((j+1)%4)+(k^(t if j==3 else 0))))))
 pm=[];good=[]
 for M in combinations(sorted(e),4):
  if len({v for ab in M for v in ab})!=8:continue
  pm.append(M)
  for S,T in combinations(M,2):
   R={(v,w) for v in S for w in T if tuple(sorted((v,w))) in e}
   if R and not(len(R)==2 and len({v for v,w in R})==len({w for v,w in R})==2):break
  else:good.append(frozenset(M))
 if t==0:assert len(set.union(*(set(v) for v in good)))==12 and sum(map(len,good))==12
 else:assert good==[frozenset((2*i,2*i+1) for i in range(4))]
 return len(pm),len(good)
assert factors(0)==(9,3) and factors(1)==(7,1)
assert 2*28-12-8*3==20 and 8*4*2-8*(7-4)==40
assert 8*(14-3)-2*20==48 and 83-48-20==15
assert 99+21*8+2*8**2-14*12-2*88==51
print("PASS: all 6561 signed words; exact per-m maxima and equality classes; 9/3 and 7/1 matching/factor counts; charge-one norm 51.")
