from itertools import combinations
from math import comb
E0={tuple(sorted(e))for e in (*combinations(range(3),2),*combinations(range(3,6),2),*((i,3+i)for i in range(3)),*((i,6+i)for i in range(3)),*((3+i,6+i)for i in range(3)))}
assert len(E0)==15
edges=list(combinations(range(6,9),2))
for m in range(8):
 E=E0|{e for i,e in enumerate(edges)if (m>>i)&1}
 deg=[sum(i in t for t in E)for i in range(9)]
 q=[4-d for d in deg];ne=m.bit_count();assert q[:6]==[0]*6 and 7*sum(q)==14*(3-ne)
 if ne==2:
  a,b=[i for i,x in enumerate(q)if x==1];c=next(i for i in (6,7,8)if q[i]==0)
  assert tuple(sorted((a,c)))in E and tuple(sorted((b,c)))in E
assert 7*comb(4,2)==2*comb(7,2) and 99*84//4==2079
assert 23+28-2*7*2==23 and [46-2*x for x in (2,-5)]==[42,56]
for P0 in range(7):
 for P1 in range(0,9,2):
  for G in range(5):
   P=P0+P1+6*G;s1=3*P0+2*P1;s2=(3*P-s1)//2;s0=2079-s2-s1
   assert 5*P+P0+2*s0==4158+12*G
assert [(4158+12*g)//5 for g in (134,130)]==[1153,1143]
assert [693+3*g for g in (134,130)]==[1095,1083]
print('PASS all eight cap patterns, square budget, paired field cost and stock identities.')
