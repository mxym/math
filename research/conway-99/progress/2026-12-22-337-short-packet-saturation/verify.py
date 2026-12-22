from itertools import combinations_with_replacement
from functools import lru_cache
from math import ceil
from fractions import Fraction as F
from pathlib import Path
import json
@lru_cache(None)
def compositions(n,k):
 if k==1:return [(n,)]
 return [(j,*x)for j in range(n+1)for x in compositions(n-j,k-1)]
def shapes(s,m,a,b):
 H=a+b
 if s==10:
  N=[1,1,2,a,a,2*a,12-4*a,b,b,2*b,12-4*b,10-H,10-H,60-2*H,4*H-9];v=[6,6,-6,-3,-3,-5,-4,-3,-3,-5,-4,-3,-3,-1,-2];c=18
 else:
  assert m==4
  rp=m*(4-a);rq=m*(4-b);rf=m*(6+H)
  N=[1,1,2,a,a,rp,12-2*a-rp,b,b,rq,12-2*b-rq,11-H,11-H,rf,49+2*H-rf]
  v=[4,4,-4,-2,-2,-3,-4,-2,-2,-3,-4,-2,-2,-1,0];c=12
 f=[0,0,0,1,-1,0,0,1,-1,0,0,1,-1,0,0];assert min(N)>=0 and sum(N)==99 and sum(n*z for n,z in zip(N,v))==-11*c
 return N,v,c,f
def profiles(s,m,a,b):
 N,v,c,f=shapes(s,m,a,b);p=[0,0,1]+[1]*4+[0]*8;q=[0,0,1]+[0]*4+[1]*4+[0]*4;cs=[]
 for i in range(15):
  if not N[i]:continue
  if i<2:
   d=[0,0,2]+(N[3:7] if i==0 else [0]*4)+(N[7:11]if i==1 else [0]*4)+[0]*4
   assert sum(d)==14 and sum(t*j for t,j in zip(d,f))==-4*f[i] and sum(t*j for t,j in zip(d,v))==-4*v[i]-2*c
   cs.append((i,d));continue
  av=[k-(j==i)for j,k in enumerate(N)]
  for h in range(3):
   xp=2-p[i]-h;xq=2-q[i]-h
   if min(xp,xq)<0 or (i==2 and h):continue
   for x in compositions(xp,4):
    for y in compositions(xq,4):
     u=[p[i],q[i],h,*x,*y]
     if any(t>k for t,k in zip(u,av)):continue
     for far in compositions(14-sum(u),4):
      d=u+list(far)
      if any(t>k for t,k in zip(far,av[11:])):continue
      if sum(t*j for t,j in zip(d,f))!=-4*f[i] or sum(t*j for t,j in zip(d,v))!=-4*v[i]-2*c:continue
      cs.append((i,d))
 return N,cs
def rowvalues(N,i,d):
 v=[int(i==j) for j in range(15)];y=N[:]
 for j in range(15):
  for k in range(j+1,15):v.append((i==j)*d[k]-(i==k)*d[j]);y.append(0)
  for k in range(j,15):v.append(d[j]*(d[k]-(j==k))+(i==j)*d[k]);y.append(2*N[j]*(N[k]-(j==k)))
 return v,y
def cases():
 return [(10,6,a,b)for a,b in combinations_with_replacement(range(4),2)if a+b>=3]+[(11,4,a,b)for a,b in combinations_with_replacement(range(2,5),2)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def ct(t,b,cap):
 return max(t-10,t-10+2*max(0,t-14-F(2*(24-t),2)),t-11+max(0,t-14-F(2*(25-t),cap)))
if __name__=='__main__':
 rays=json.loads((Path(__file__).resolve().parent/'rays.json').read_text());assert set(rays)==set(','.join(map(str,par))for par in cases());tot=0
 for par in cases():
  N,cs=profiles(*par);ray=rays[','.join(map(str,par))];assert len(ray)==240 and cs
  values=[rowvalues(N,i,d)for i,d in cs];m=min(dot(ray,v)for v,y in values);r=dot(ray,values[0][1]);assert m>=0 and r<0;tot+=len(cs);print(par,len(cs),m,r)
 assert [ct(t,0,7)for t in (20,21)]==[14,19] and [ct(t,0,1)for t in (20,21)]==[14,19]
 def get(b,t,de,cap,priced=0):
  p,k={20:(95,-1462),21:(167,-2359)}[t]
  return ceil(F(ceil(F(p*b+4158*k,3))-(t-14)*1612*de-priced)/ct(t,b,cap))
 assert [get(b,21,de,7)for b,de in [(99381,149),(99382,150),(99383,152),(99384,153)]]==[30596,30005,28820,28229]
 assert [get(99381,t,100,cap)for cap in (7,1)for t in (20,21)]==[10967,59697,10967,59697]
 assert get(99381,20,100,1,3*2304)==10473
 print('twelve saturation cases;',tot,'exact integer columns; short-price arithmetic PASS')
