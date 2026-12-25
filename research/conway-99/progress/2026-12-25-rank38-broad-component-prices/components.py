from math import comb,ceil
from fractions import Fraction as F
from functools import lru_cache
def Tu(n,k): q,r=divmod(n,k);return k*comb(q,2)+r*q
@lru_cache(None)
def limits(r,delta,caps,k,h,uu):
 caps=dict(caps);u0=sum(uu)
 # each nonclique may become an actual long pair, or represent a maximum independent u; no reduction useful here, as extra mutually compatible singletons can be ignored.
 prof={(k+h+u0,0)}
 for u in uu:
  prof|={(z-u+1,t+1)for z,t in list(prof) if t<len(uu)}
 # preceding naive iteration works even if skipped or used more u? Each u processed once in loop.
 for n,j in prof:
  for target,(rc,cc) in caps.items():
   if target>n:continue
   # selected internal pairs p≤k+j; take the long ones preferentially. Other components' representatives all cross-long.
   for p in range(min(k+j,target)+1):
    long=min(p,j)+min(target-p,n-target)
    short=max(0,p-j);npair=short+long
    if npair>cc or r*short+19*long-delta*int(short>0)>rc:return False
 return True
def calc(r,cc,delta,old20=True):
 caps=tuple((t,v)for t,v in [(14,(145,14)),(15,(130,12 if r==10 else 15)),(16,(100,(8 if delta else 9) if r==10 else 9 if r==8 else 12)),(17,(75,cc)),(18,(42,1))])
 M=32;Q=24;tab={(0,(),0,0):0};out={};ct=0
 for c in range(1,19):
  nxt={}
  for (m,uu,k,h),v in tab.items():
   a=sum(uu)+k+h
   for n in range(1,min(M-m,Q-v+1)+1):
    for u in range(1,min(18-a,max(1,n-1))+1):
     ee=comb(n,2)if u==1 else max(n-1,Tu(n,u)+1,2*n-2*u-1)
     if v+ee>Q or (u>=2 and uu and uu[-1]>u):continue
     uu0=uu+(u,)if u>=2 else uu;k0=k+int(n>=2 and u==1);h0=h+int(n==1)
     if not limits(r,delta,caps,k0,h0,uu0):continue
     key=(m+n,uu0,k0,h0);nxt[key]=min(nxt.get(key,Q+1),v+ee)
  tab=nxt;ct+=len(nxt)
  for (m,uu,k,h),v in nxt.items():
   a=sum(uu)+k+h;lb=max(v,2*m-37)if a==18 else v
   out[m]=min(out.get(m,Q+1),lb)
 mins=[max(0,m-18+(m>=20),out.get(m,Q+1))if m else 0 for m in range(M+1)]
 print(r,mins[18:],ct,flush=True);return mins

if __name__=='__main__':
 for r,cc,d,A,C,D in [(7,6,0,11,200,9),(8,5,0,14,255,11),(10,5,0,4,73,3),(10,5,3,4,73,3)]:
  x=calc(r,cc,d);assert all(D*q>=A*m-C for m,q in enumerate(x))
  # m>=33: average over all 32-source subfamilies. Stop once the exact quadratic is increasing.
  b=D*x[32];assert b>0
  def pol(y):return b*y*(y-1)-32*31*(A*y-C)
  end=max(33,(32*31*A+b)//(2*b)+2)
  assert all(pol(y)>=0 for y in range(33,end+1)) and pol(end+1)>pol(end)
  ans=ceil(F(A*89493-C*4158,D));print('PASS all sizes and graph-scale price',r,d,A,C,D,ans)
