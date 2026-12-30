from fractions import Fraction as F
from pathlib import Path
import json
def target(rec,PP):
 den,h,k,bd,bnloss,raw,emax,fmax,name,lo,hi=rec
 assert den>0 and all(int(x)==x and x>=0 for x in h)
 tags=[(m,*x)for m in (0,1)for x in PP]
 assert tags==list(map(tuple,raw))
 assert emax==8 and fmax==32
 def orig(q):
  # o,D,g,b0,b1,b2,E,F; vector of original offsets in the 7 resource rows and 3 equalities 
  AA=[-693*q[0],-32*q[1],-q[2]/2]
  BB=[2*q[3],q[4],q[5],q[6],5*q[1],3*q[7],2079*q[0]-28*q[1]]
  return AA,BB
 def expense(m,r,e,z,j,t):
  if name=='M':return m*r
  if name=='X':return m*int(r>0)
  if name in ('M-g/2','M-D5')or name.startswith('Mdiv'):return m*r
  if name=='r2mark':return m*int(r>=2)
  if name.startswith('deg'):return m*max(0,r-int(name[3:]))
  if name=='hweight':return m*(e+t)
  raise ValueError(name)
 def resid(q,ar,br):
  return q*den-sum(t*v for t,v in zip(k,ar))-sum(t*v for t,v in zip(h,br))
 ww=[resid(expense(m,r,e,z,j,t),(1,r,m),(-z,-j,3*e-t,-2*e,-e,0,e))for m,r,e,z,j,t in tags]
 bprice=resid(0,(0,0,0),(0,0,3,0,0,-1,1))
 assert bd==max(0,-min(ww))and bnloss==max(0,-bprice)
 price=[]
 for i in range(8):
  v=[F(j==i)for j in range(8)];a,b=orig(v)
  o=-sum(t*u for t,u in zip(a,k))-sum(t*u for t,u in zip(b,h))-693*bd*v[0]-3*bnloss*v[7]
  s=F(o,den)
  if name=='M-g/2' and i==2:s-=F(1,2)
  if name=='M-D5' and i==1:s-=5
  if name.startswith('Mdiv') and i==1:s-=int(name[4:])
  price.append(s)
 return price

