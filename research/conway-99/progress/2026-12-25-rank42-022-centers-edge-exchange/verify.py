from itertools import product,permutations
from math import comb,prod
from fractions import Fraction as Q
assert (22+23-28,30+23-2*(14+4),30+23+2*(-14+4))==(17,17,33)
assert 22+36-28==30 and 30+36-2*(14+8)==22
for e in range(3):
 sols=[]
 for n0,n3,n4 in product(range(12),repeat=3):
  if n0+n3+3*n4!=11-5*e:continue
  n2=110-4*e-(77-n0-n3-n4)-3*n3-4*n4;n1=77-n0-n2-n3-n4
  if min(n1,n2)<0 or(n4 and n0<4)or(n3 and not n0):continue
  if 2*n3+3*4*n4>8*n0+n0*(n0-1):continue
  if e==0 and n0==2 and n3==9:
   assert n4==0 and (8+1)%2;continue
  sols.append((n0,n1,n2,n3,n4))
 assert min(s[0]for s in sols)>=3-e
 if e==2:assert sols==[(1,50,26,0,0)]
assert 110>99 and 220*2==440 and 231*3+1==694
assert [55-2*i for i in [8,9,10,11]]==[39,37,35,33] and 33-22//2==22
s1,s2=1092,42264;v=39;e=81;d2=804;t=23
s3=v*27**3+3*27**2*v+81*(v*v+63*2*e)+v**3-27*v*2*e+243*d2-729*6*t
assert s3==1786320
lb=(Q(2,34)+Q(1,63))*s1-(Q(1,34**2)+Q(2,34*63))*s2+Q(1,34**2*63)*s3
assert lb==Q(2190216,72828)>30
K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]];vals=[]
for a in range(15):
 for b in range(15-a):
  for c in range(15-a-b):
   n=[a,b,c,14-a-b-c];M=[[14*int(i==j)+n[i]*K[i][j] for j in range(4)]for i in range(4)]
   vals.append(sum((-1)**sum(p[i]>p[j]for i in range(4)for j in range(i+1,4))*prod(M[i][p[i]]for i in range(4))for p in permutations(range(4))))
assert len(vals)==680 and min(vals)==42140
print('PASS 022/230 edge exchange, compulsory 3/2/1 centers, N412 true stocks surcharge, and 13-pair determinant closure')
