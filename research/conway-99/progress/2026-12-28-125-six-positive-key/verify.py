#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import combinations
from math import comb
# Equalities: total; six mask degrees; fifteen codegrees; field sum,
# six field-neighbor row sums; number of distinct seventh positives.
prices=[
 [1764]+[1306]*6+[-10894]*15+[2673]+[-1650]*6+[-4356],
 [64,420,420,80,80,80,80,-512]+[-1112]*8+[-1512]*6+[612,-272,-272,-952,-952,-952,-952,0],
 [4,12,12,12,12,0,0,-26,-26,-26,-50,-50,-26,-26,-50,-50,-26,-50,-50,-50,-50,-66,21,-14,-14,-14,-14,-42,-42,0]]
def check():
 for j in range(1,10):
  for r in range(3):
   if not 14<=2*j+2*r<=18:continue
   for e in range(101):
    q=j-8;n=116-29*j+2*j*j-14*e-4*r
    assert n<0 or 0<n<14 and q==0 or q!=0 and n<max(11*abs(q),21 if abs(q)==1 else 0)
    assert 116-29*j+2*j*j-14*101-4*r<0
 for e,m,den,p,q,beta,R,ws in zip(range(3),(14,2,2),(33,34,7),(10,15,3),(10,10,2),(3,4,1),(F(106,11),F(132,17),F(6)),prices):
  u=[p if i<2*e else q for i in range(6)]; E={(2*i,2*i+1)for i in range(e)};pairs=list(combinations(range(6),2))
  G=[[23 if i==j else 2-7*(tuple(sorted((i,j)))in E) for j in range(6)]+[-11]for i in range(6)]+[[-11]*6+[99]]
  cu=u+[beta]; yy=[9]*6+[-11]
  assert all(sum(G[i][j]*cu[j]for j in range(7))==den*yy[i]for i in range(7))
  assert 25-F(sum(a*b for a,b in zip(cu,yy)),den)==R
  assert all(3*u[i]-sum(u[j]for j in range(6)if tuple(sorted((i,j)))in E)+beta==den for i in range(6))
  rhs=[93]+[14-int(i<2*e)for i in range(6)]+[2-(a in E)for a in pairs]+[-17*m]+[m*(-6-int(i<2*e))for i in range(6)]+[m]
  assert len(rhs)==len(ws)==30
  def dot(a,b):return sum(x*y for x,y in zip(a,b))
  cols=0;small=None
  for mask in range(64):
   v=[(mask>>i)&1 for i in range(6)];h=sum(v)
   if h>4:continue
   for s in (0,1):
    if s and (h>1 or any(v[:2*e])):continue
    for n in range(m-s+1):
     if (h==0 and n>0) or (h==1 and n>13) or (h==4 and n!=m):continue
     f=s-n;col=[1]+v+[v[i]*v[j]for i,j in pairs]+[f]+[f*t for t in v]+[s]
     cost=(den*f-m*(beta-dot(v,u)))**2; slack=cost-dot(col,ws)
     assert slack>=0
     cols+=1;small=slack if small is None else min(small,slack)
  low=F(dot(rhs,ws),den*den);cap=m*m*R-10*m*(m-1)
  assert low>cap and small==0
  print(f'SHARED edges={e}, fields={m}, exact types={cols}, lower={low}, upper={cap}, strict gap={low-cap}')
 print('PASS all six-positive capacities: independent <=13, one edge <=1, two edges <=1')
if __name__=='__main__':check()
