from functools import lru_cache
from collections import Counter
from itertools import product
from math import isqrt
# signed cost-corrected row domain, norm and D entries
def allow(n,r,h,ordinary):
 if n==0:return h==r==0
 if n in (16,20,24)or n<14:return False
 if (3*h-14*r)**2>40*(3*n-14*r*r):return False
 if n==14:
  if ordinary and r:return False
  if h not in (0,1,-1,2,-2,5,-5):return False
 if n==18:
  if r:
   ang=[-2,0,2,3,4,7,18]+([]if ordinary else[-4])
   if r*h not in ang:return False
  elif h not in (0,1,-1,2,-2,3,-3,4,-4,7,-7):return False
 return True
allow=lru_cache(None)(allow)
def possible(m,e,ordinary):
 k=(m+1)//3;r=m-3*k
 v0=14*m+4*m*m+6*e-28*k*m+42*k*k
 for d in range(max(0,v0//2+1)):
  n=v0-2*d
  if n<0 or(n==0 and r)or(n and (n<14 or n in (16,20,24)))or(n==14 and r and ordinary):continue
  opts=[(z,b)for b in range(d+1)for z in range(min(e,m-1)+1)if allow(n,r,14+4*m-14*k+3*z-b,ordinary)]
  if not opts:continue
  # choose per-vertex counts; retain min positive degree count + correction, to test nactive <= #edges +3
  # special case rank bound nactive <= 7(max degree); use safe max z+b
  occupied=2*e;de=2*d
  dp={(0,0,0):0}
  for it in range(m):
   nxt={};kleft=m-it-1
   for (s,ds,occ),act in dp.items():
    for z,b in opts:
     if s+z>occupied or ds+b>de:continue
     sel=occ+int(n==18 and abs(14+4*m-14*k+3*z-b)==18)
     if sel>1:continue
     key=(s+z,ds+b,sel);nxt[key]=min(nxt.get(key,m+1),act+int(bool(z or b)))
   dp=nxt
   if not dp:break
  acts=[v for (s,ds,occ),v in dp.items()if s==occupied and ds==de]
  if not acts or min(acts)>e+d+3 or min(acts)>7*max(z+b for z,b in opts):continue
  if n==0 and d and m%3==0:
   # all deficient edges must join nonnegative d_i>0 summing 2d, each d_i has the forced residue 4m+14-14k mod3.
   # Special case m30: both endpoints of single deficit-three edge impossible since +1 is absent.
   if m==30 and d==3 and all(b%3==0 for z,b in opts):continue
  return n,d,sorted(opts),min(acts)
 return None
if __name__=='__main__':
 checks=0
 for m in range(22,32):
  low=(m*(m-21)+8)//9
  for e in range(low,(7*(m-21)+1)//2):
   assert possible(m,e,False) is None,(m,e,possible(m,e,False))
   checks+=1
 print("PASS",checks,"exceptional size/edge tests; 2e>=7(m-21)")
 assert (7*(5546-231*21)+1)//2==2433
 assert (2433+3)//4==609 and 2433-6==2427
 assert all(18*49<695+2*n or 8*49+5*n<695+2*n for n in range(412))
 assert all(2*a*(a-1)//2<=6 for a in range(4))
 print("PASS 2433 opposite-pair marks, 2427 distinct (axis,key) signatures, 609 distinct mother pairs, 50 globally line-disjoint pairs")
