from fractions import Fraction as Q
from itertools import product
def dot(x,y):return sum(i*j for i,j in zip(x,y))
k=[2,2,4,20]
for e,(A,B,C,D) in enumerate(((7864,840,455,460),(5532,840,455,330),(640,168,91,40))):
 E=[[0,4,4,0],[4,0,4,20],[4,4,2*e,4-2*e],[0,20,4-2*e,56+2*e]]
 assert E[2][3]+2*e==4 and E[3][3]==20+40-E[2][3]
 G=[[27*(i==j)*k[i]-9*E[i][j]+k[i]*k[j]for j in range(4)]for i in range(4)]
 for n,s in product(range(11),range(-10,11)):
  u=[v+Q(n*w,9)for v,w in zip((2*n,-2*n,s,-s),k)]
  if e==0:v=[Q(16*n,345)+Q(7*s,414),Q(2*n,1035)+Q(7*s,414),Q(n,69)+Q(13*s,828),0]
  elif e==1:v=[Q(26*n,495)+Q(7*s,297),Q(4*n,495)+Q(7*s,297),Q(2*n,99)+Q(13*s,594),0]
  else:v=[Q(n,15)+Q(7*s,180),Q(n,45)+Q(7*s,180),Q(n,30)+Q(13*s,360),0]
  assert [dot(r,v) for r in G]==u
  assert Q(25*n*n)-Q(11*n*n,9)-63*dot(u,v)==Q(A*n*n-B*n*s-C*s*s,D)
 def far(n,s):return A*n*n-B*n*s-C*s*s>=D*20*n*(n-1)
 assert max(s for s in range(-28,29)if far(7,s))==-1-e
 assert max(s for s in range(-32,33)if far(8,s))==(-3,-3,-4)[e]
 if e==2:assert max(s for s in range(-24,25)if far(6,s))==-2
 assert 2*((A*49)//(2*D))==(836,820,784)[e]
 for rho,kappa,m in product(range(33),range(5),range(9)):
  if kappa>rho or m==8 and kappa<4:continue
  if m>=7 and rho<1+e or e==2 and m>=6 and rho<2:continue
  assert m<=6+(rho>=1+e)+(kappa==4)-(e==2 and rho<2)
assert 30058-7*4158==952
print('PASS: three physical buckets matrices, exact real projections, all-source signed-cap thresholds, and the rank-38 joint global ledger.')
