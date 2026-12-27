#!/usr/bin/env python3
from itertools import product
out=set()
for bits in product(range(2), repeat=9):
 A=[sum(bits[3*i:3*i+3]) for i in range(3)]
 B=[sum(bits[i::3]) for i in range(3)]
 if max(A+B)>2:continue
 x,y=sorted([A.count(2),B.count(2)],reverse=True)
 if x==0:continue
 e=sum(A)
 for s in range(26,39,2):
  m=(30+2*(x+y)-s)//2
  if 4*m>=12+7*e-10*(x+y) and s>=20*x-2*x*x:out.add((e,x,y,s))
assert sorted(out)==[(3,1,1,26),(4,2,2,32),(4,2,2,34),(4,2,2,36),(4,2,2,38),(5,2,2,32),(5,2,2,34)]
for s,pm in [(34,2),(36,3),(38,4)]:
 j=s//2-4
 assert (128-29*j+2*j*j-11*(j-8))//14==pm
 if s<38:assert s-6-22==2*(2+j-12)
assert 13**2-19*13+95==17
assert max(i for i in range(1,13) if 36*i*i<=12*(6*i+2*i*(i-1)))==4
print('PASS 512 core boards, seven boxes, 228/230 normalized unit defects, four-source inverse')
