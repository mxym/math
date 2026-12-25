from itertools import product
from math import isqrt
from pathlib import Path
import json
def types(m):
 a=m+7;C=882*a
 return sorted((s,h,u)for s in range(-m,m+1)for h in range(abs(s),m+1,2)if 0<=(u:=392*a-63*a*h+63*s*s)<=C)
def rows(m,z,w):
 s,h,u=z;t,k,v=w;a=m+7;C=882*a;out={}
 p=(s+h)//2;d=h-p;P=(t+k)//2;D=k-P
 f=[-1]*d+[0]*(m-h)+[1]*p;g=[-1]*D+[0]*(m-k)+[1]*P
 for e in (0,1):
  mn,mx=(sum(x*y for x,y in zip(f,g[::-1])),sum(x*y for x,y in zip(f,g)))if not e else (-min(p,D)-min(d,P),-max(0,h+k-m))
  for y in range(mn,mx+1):
   c=14*a*(1-9*e)+63*s*t-63*a*y
   if c*c>u*v:continue
   out[e,y]=(1,0,t*t,0,k,0,t,0,e,0,e*t,0,e*y,e*c,0,y,0,y*y,0,0,y*t,0,0,c*c,0,c*t,0,c*y)
 return out
def target(m,z):
 s,h,u=z;C=882*(m+7)
 return (98,0,m*(14+2*m)-s*s,0,16*m-h,0,-s,0,14,0,-4*s,0,-4*h,-4*u,0,-h,0,14*h+2*s*s-h*h,0,0,(14+2*m)*s-h*s,0,0,C*u-u*u,0,-u*s,0,-u*h)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def checkone():
 m=36;ds=types(m);ws=json.loads(Path(__file__).with_name('one-36.json').read_text());n=len(ds);assert n==32 and len(ws)==28*n+4;ww=[ws[i*28:i*28+28]for i in range(n)]
 vals=[dot(ws[-4:],(1,s*s,h,s))-dot(ww[i],target(m,(s,h,u)))for i,(s,h,u)in enumerate(ds)]
 for i,z in enumerate(ds):
  for j,w in enumerate(ds[:i+1]):
   P=rows(m,z,w);Q=rows(m,w,z)
   for k in sorted(P.keys()&Q.keys()):vals.append(dot(ww[i],P[k])+(dot(ww[j],Q[k])if i!=j else 0))
 v=dot(ws[-4:],(99,m*(14+2*m),16*m,0))
 assert min(vals)>=0 and v<0
 print('PASS all rank: true +2 family excludes 36 (types, columns, least margin, exact contradiction)',n,len(vals),min(vals),v)
def violate(m,w):
 a,b,c,d=m;x,y,u,v=w;tot=sum(w*w*k for w,k in zip(w,m));g=[w*w*k*(k+7)for w,k in zip(w,m)]
 s=x*a+y*b;t=u*c+v*d
 q=2772*tot+44*sum((w*k)**2 for w,k in zip(w,m))-264*s*t-64*(s-t)**2
 i,j,k,l=g;z=q*q-44**2*(i+j)*(k+l)
 return q<0 and z>0 and z*z>(4*44**2)**2*i*j*k*l
def checkfour():
 size=77;pool=[(4,4,4,4)]+list(product((1,2,4,6,8,12),(1,2,4,6,8,12),(2,4,6),(4,)))
 total=0;used=set()
 for M in range(size-44,size//2+1):
  K=size-M
  for a in range(max(0,M-35),M//2+1):
   for c in range(max(0,K-35),K//2+1):
    sizes=(a,M-a,c,K-c);w=next((w for w in pool if violate(sizes,w)),None)
    assert w is not None,sizes
    total+=1;used.add(w)
 print('PASS full rank 42: four joint buckets exclude 77; total D<=76; partitions and distinct weights',total,len(used))
if __name__=='__main__':checkone();checkfour()
