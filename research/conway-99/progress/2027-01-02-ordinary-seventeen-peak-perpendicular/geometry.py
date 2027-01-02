"""Zhang, Yongxian. Sign-cut and marked-vertex arithmetic for a coherent seventeen."""
from math import comb
from functools import lru_cache
from itertools import product
def dot(p,y):return sum(a*b for a,b in zip(p,y,strict=True))
def tip(m):
 if not m:return 0
 for k in range(1,min(4*m,14)+1):
  q,r=divmod(4*m,k)
  if q+(r>0)<=min(4,(k-1)//3) and (k-r)*comb(q,2)+r*comb(q+1,2)<=comb(m,2) and 6*m<=comb(k,2)-max(0,k-7):return k
 raise ValueError(m)
def glob(x):
 m,d,e=x;q=9-d
 return (1,m,m*m,e,e*m,e*m*m,q*q,e*q,m*q,q)
def total(b):
 L,K=b;return (99,272,816,L,0,0,(7*K+L*L)//2,9*L,0,K)
def row(x,y,h,l):
 m,d,e=x;n,D,f=y;q=9-D
 return (h,h*e*f,h*e*f*n,h*f*q,l,l*l,l*n,l*f,l*q,h*l,l*l*f,l*n*f)
def tar(b,x):
 L,K=b;m,d,e=x;q=9-d
 return (14,14-2*d,-4*m,3*e*q+L,15*m,m*(m+14),48*m-m*m,-e*m,-q*m,4*m,-e*m*m,-e*m*m)
def data(b):
 L,K=b;H=(6237-18*K+L*L)*24-8064*17;J=11*K-L*L
 @lru_cache(None)
 def v(x):
  m,d,e=x;q=9-d;u=e*((63-18*q)*24-504*m)+24*L;w=11*e*q-L
  return(u,w,H*((56-9*m)*24+9*m*m)-2*u*u,42*J-2*w*w)
 s=[(m,d,e)for m in range(9)for d in range(tip(m),15)for e in (-1,1)if min(v((m,d,e))[2:])>=0 and (not m or 1+7*m+2*(m==7)<=(99+e*L)//2)]
 @lru_cache(None)
 def p(x,y,h,l):
  m,d,e=x;n,D,f=y
  return(H*((2-18*h-9*e*f*l)*24+9*e*f*m*n)-2*v(x)[0]*v(y)[0],J*(11*h-2)-2*v(x)[1]*v(y)[1])
 @lru_cache(None)
 def flags(x,y):
  m,d,e=x;n,D,f=y;out=[]
  for h in (0,1):
   for l in range(1+min(m,n,((0 if h else 1)if e==f else(4 if h else 3)))):
    if h and l and d+D<6*l+3:continue
    if not h and l and (min(d,D)<4*l or e!=f and d+D<8*l+2):continue
    if all(t*t<=u*w for t,u,w in zip(p(x,y,h,l),v(x)[2:],v(y)[2:])):out.append((h,l))
  return out
 return s,flags
