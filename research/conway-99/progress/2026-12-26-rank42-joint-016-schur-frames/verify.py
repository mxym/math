from pathlib import Path
import json,sys,math
sys.path.insert(0,str(Path(__file__).parent))
from base import types,rows,target,dot,violate
from itertools import product
def verify(m):
 ds=types(m);w,cuts=json.loads(Path(__file__).with_name('certificate-'+str(m)+'.json').read_text())
 n=len(ds);assert len(w)==28*n+4;ss=[w[i*28:i*28+28]for i in range(n)]
 assert all(type(x)is int for x in w)
 def corr(i,j,e,y,factor):
  s,h,u=ds[i];t,k,v=ds[j];eq=int(e==-1);e=max(0,e);a=m+7
  proj=(1,11*(e+4*eq)-2,s*t,m*y-s*t,2*a*(27*eq+1-9*e)+9*s*t-9*a*y)
  v=0
  for T,phi,q,den in cuts:
   assert len(phi)==n and all(type(x)is int for x in phi)and all(0<=t<=4 and type(t)is int for t in T)and q>0 and den>0
   zz=factor*phi[i]*phi[j]*math.prod(proj[t]for t in T);assert zz%den==0;v+=q*(zz//den)
  return v
 vals=[dot(w[-4:],(1,s*s,h,s))-dot(ss[i],target(m,(s,h,u)))-corr(i,i,-1,h,1)for i,(s,h,u)in enumerate(ds)]
 for i,z in enumerate(ds):
  for j,zz in enumerate(ds[:i+1]):
   it=rows(m,z,zz);jt=rows(m,zz,z)
   for tag in sorted(it.keys()&jt.keys()):
    e,y=tag;vals.append(dot(ss[i],it[tag])+(dot(ss[j],jt[tag])if i!=j else 0)-corr(i,j,e,y,1+(i!=j)))
 b=dot(w[-4:],(99,m*(14+2*m),16*m,0));assert b<0 and min(vals)>=0
 print('PASS',m,n,len(vals),len(cuts),min(vals),b,flush=True)

from itertools import product
from functools import lru_cache
from math import isqrt
@lru_cache(maxsize=None)
def sp(a,b,p,q):
 def one(a,p):return [p*(14+2*a)]+[14*p]*(a-1)if a else []
 return sorted(one(a,p)+one(b,q)+[0]*(44-a-b),reverse=True)
def vn(s,w):
 a,b,c,d=s;p,q,r,t=w;eg=sum(i*j for i,j in zip(sp(a,b,p,q),sp(c,d,r,t)))
 # For signed weights, emissivity lower bound uses g_i=w_i^2*m_i*(m_i+7).
 h=12*(p*a+q*b)*(r*c+t*d)-eg;z=[u*u*m*(m+7)for u,m in zip(w,s)];i,j,k,l=z
 v=h*h-4*(i+j)*(k+l)
 return h>0 and v>0 and v*v>256*i*j*k*l
def test(cap,n,W):
 bad=[];use=set();ct=0
 for g in range(max(0,n-44),n//2+1):
  h=n-g
  for a in range(max(0,g-cap),g//2+1):
   for c in range(max(0,h-cap),h//2+1):
    s=(a,g-a,c,h-c);v=next((w for w in W if vn(s,w)),None)
    if v is None:bad.append(s)
    else:use.add(v)
    ct+=1
 return bad,use,ct

if __name__=='__main__':
 verify(32)
 weights=[(1,1,1,1)]+list(product((1,2,3,4,6),(1,2,3,4,6),(1,2,3,4,6),(3,)))
 bad,used,tot=test(31,70,weights)
 assert not bad and tot==1803
 print('PASS whole rank42: no 70-axis subset;',tot,'partitions with',len(used),'integer spectral inequalities; D<=69')
