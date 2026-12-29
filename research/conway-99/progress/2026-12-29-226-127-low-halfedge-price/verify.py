from itertools import combinations,product
from math import comb
from fractions import Fraction as Q
profiles=set(); n=0
for B in combinations(range(10),5):
 m=sum(2*a in B and 2*a+1 in B for a in range(5))
 for flip,other in product(range(2),repeat=2):
  b=[int((a in B)^flip) for a in range(10)]+[other,1-other]
  ds=[b[i]+b[i+1] for i in range(0,12,2)]
  assert (ds.count(0),ds.count(1),ds.count(2))==(m,6-2*m,m)
  profiles.add(tuple(i for i in range(12) if ds[i//2]==1))
  n+=1
for P,R in product(profiles,repeat=2):
 m=max((12-len(P))//4,(12-len(R))//4)
 # Any matching bijection can use no more than the smaller endpoint count.
 assert min(len(P),len(R)) ==12-4*m
for a,b,c,d in product(range(6),repeat=4):
 A=a+b+c+d;E=b+2*c+3*d
 for n1 in range(c+1):
  for z0,j in product(range(5),repeat=2):
   assert 37*(b+2*(c-n1)-z0-2*j)-d==224*A-75*E-74*n1-37*z0-224*a-112*b-74*j
for k,h in product(range(19),(1,4,8,12)):
 assert (k+h-1)//h>=Q(k,h)>=Q(k,12)
print('PASS',n,'oriented wing signs and',len(profiles)**2,'wing mixed-seat pairs; exact low-to-low identity and all four multiplicity weights')
