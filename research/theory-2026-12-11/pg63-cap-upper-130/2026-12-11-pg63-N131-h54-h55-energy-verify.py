#!/usr/bin/env python3
from itertools import product
from math import comb
H={54:{0:126,1:144,2:38},55:{0:198,1:110}}
def form(n,co):
 a=[0,0,0]
 for x in product(range(3),repeat=n):
  a[sum(w*y*y for w,y in zip(co,x))%3]+=1
 return [(a[0]-1)//2,a[1]//2,a[2]//2]
rge2_6=[form(6,co) for r in range(2,7) for co in product((1,2),repeat=r)]
rge2_5=[form(5,co) for r in range(2,6) for co in product((1,2),repeat=r)]
assert min(min(u[1:]) for u in rge2_6)==81
assert min(a+2*b for a,b,c in rge2_5)==94
assert sorted(tuple(form(5,co)) for co in ((1,),(2,)))==[(40,0,81),(40,81,0)]
for h,hs in H.items():
 m=131-h;k=56-h
 G={}
 for d in hs:
  t=27+d
  o=[[] for q in range(3)]
  for b in range(t+1):
   for c in range(b%3,t+1,3):
    a=m-b-c
    if 0<=a<=t:
     o[(b+k-d)%3].append((a*a+b*b+c*c-a*b-a*c-b*c,a))
  G[d]=[max(e+3*a for e,a in v) for v in o]
 U=sum(hs[d]*max(G[d]) for d in hs)-3*101*m
 L=(46*(729*m-m*m)//2-112*m*m)//54
 if h==54:
  assert G=={0:[85,76,85],1:[103,85,112],2:[139,112,157]}
  assert (U,L)==(9473,9086) and 58*9>U-L
 else:
  assert G=={0:[94,91,79],1:[127,124,94]}
  assert (U,L)==(9554,9158) and min(3*187,3*106+12*25)>U-L
  assert 198*13+110*43<L
 print('N=131 conditional high-section arithmetic',h,G,U,L,flush=True)
