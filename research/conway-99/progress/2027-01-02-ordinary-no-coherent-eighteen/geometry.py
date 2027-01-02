"""Zhang, Yongxian. Signed incidence and marked physical site flags, integer arithmetic."""
from math import comb
from functools import lru_cache
def dot(p,v):return sum(a*b for a,b in zip(p,v,strict=True))
def check(p,rows,t):
 assert all(type(z)is int for z in p)
 gap=-dot(p,t);assert gap>0
 n=0
 for x in rows:assert dot(p,x)>=0;n+=1
 return n,gap
def truth(ok):return int(bool(ok))
def build(k,S):
 import model
 L,U,a,B=k;assert (L,B)==(1,0)
 T=list(model.rooted(k,[],None)[1]);T[9]=0;T=tuple(T)+(0,);d=len(T)
 st=[model.station(x)+(x[1]*x[0]**2,)for x in S]
 hproj=(5967+L*L)*25-145152;kproj=165-L*L
 def res(s):
  m,e,c,b,g,d=s;q=9-d;u=e*((63-18*q)*25-504*m)+25*L;v=11*e*q-L
  return u,v,hproj*((56-9*m)*25+9*m*m)-2*u*u,42*kproj-2*v*v
 G=list(map(res,S))
 @lru_cache(None)
 def flags(i,j):
  m,e,*_=S[i];n,f,*_=S[j]
  return tuple((h,l)for h,l in model.flags(*k,S[i],S[j]) if (e!=f or l<=1))
 @lru_cache(None)
 def row(i,j,h,l):
  m,e,*_=S[i];n,f,_,_,_,ds=S[j];q=9-ds
  return(h,h*e*f,h*e*f*n,h*f*q,l,l*l,l*n,l*f,l*q,h*l,h*comb(l,2),h*(l-1)*(l-2)//2*bool(l),truth(h and f!=e and not l),l*l*f,l*n*f)
 @lru_cache(None)
 def target(i):
  m,e,c,b,g,d=S[i];q=9-d
  return(14,14-2*d,-4*m,3*e*q+L,15*m,m*(m+14),50*m-m*m,-e*m,-q*m,4*m,comb(m,2)-c,b,g,-e*m*m,-e*m*m)
 @lru_cache(None)
 def proj(i,j,h,l):
  m,e,*_=S[i];n,f,*_=S[j]
  return(hproj*((2-18*h-9*e*f*l)*25+9*e*f*m*n)-2*G[i][0]*G[j][0],kproj*(11*h-2)-2*G[i][1]*G[j][1])
 def psd(i,j,v,f,g,h):
  for b,(p,q,r)in enumerate(zip(f,g,h,strict=True)):
   x,y,z=G[i][2+b],G[j][2+b],G[v][2+b]
   if x*y*z+2*p*q*r<x*r*r+y*q*q+z*p*p:return False
  return True
 @lru_cache(None)
 def triple(i,j,v,h,l,b,m,b1,m1):
  x,y,z=S[i],S[j],S[v]
  if max(0,l+m-x[0],l+m1-y[0],m+m1-z[0])>min(l,m,m1,18-x[0]-y[0]-z[0]+l+m+m1):return False
  if x[2]+y[2]+z[2]-(1-h)*comb(l,2)-(1-b)*comb(m,2)-(1-b1)*comb(m1,2)>a:return False
  if x[4]+y[4]+z[4]-truth(h and not l and x[1]!=y[1])-truth(b and not m and x[1]!=z[1])-truth(b1 and not m1 and y[1]!=z[1])>U:return False
  return psd(i,j,v,proj(i,j,h,l),proj(i,v,b,m),proj(j,v,b1,m1))
 return T,st,flags,row,target,triple
def hists(n):
 # m<=5. Enumerate the two end populations and solve the remaining three linear moments.
 for n5 in range(n+1):
  for n1 in range(n+1-n5):
   Q=9*n-414-4*(n1+n5);D=144-3*n-2*(n5-n1)
   if min(Q+D,Q-D)<0 or (Q+D)%2:continue
   n2=(Q-D)//2;n4=(Q+D)//2;n3=n-n1-n2-n4-n5
   if n3>=0:yield(n1,n2,n3,n4,n5,0)
def populations(k,S,H):
 from itertools import product
 from collections import defaultdict
 sides=[]
 for sign,hs in ((-1,H[:6]),(1,H[6:])):
  groups=[]
  for m,n in enumerate(hs,1):
   if not n:continue
   ids=[j for j,s in enumerate(S)if s[:2]==(m,sign)]
   def spread(j,rem,c,g,mq,q2,ts):
    if rem==0:yield c,g,mq,q2,ts;return
    if j==len(ids):return
    b=ids[j];s=S[b];q=9-s[5]
    for t in range(rem+1):
     if c+t*s[2]>k[2] or g+t*s[4]>k[1] or q2+t*q*q>53:break
     yield from spread(j+1,rem-t,c+t*s[2],g+t*s[4],mq+t*m*q,q2+t*q*q,ts+(((b,t),)if t else()))
   groups.append(list(spread(0,n,0,0,0,0,())))
  out=defaultdict(list)
  def fold(j,c,g,mq,q2,v):
   if j==len(groups):
    if (c,g)==(k[2],k[1]):out[mq,q2].append(v)
    return
   for u,w,r,z,ww in groups[j]:
    if c+u<=k[2]and g+w<=k[1]and q2+z<=53:fold(j+1,c+u,g+w,mq+r,q2+z,v+ww)
  fold(0,0,0,0,0,());sides.append(out)
 for (r,z),v in sides[0].items():
  for x,y in product(v,sides[1].get((-r,53-z),[])):yield tuple(sorted(x+y))
