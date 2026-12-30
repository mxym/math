from itertools import product
from math import isqrt
from functools import lru_cache
from fractions import Fraction as F
import json
S=10**18
def floor(a,b):return a//b
def ceil(a,b):return -((-a)//b)
class I:
 def __init__(self,l,h=None):
  if h is None:
   x=F(l);self.l=floor(x.numerator*S,x.denominator);self.h=ceil(x.numerator*S,x.denominator)
  else:self.l,self.h=l,h
 def __add__(x,y):
  if not isinstance(y,I):y=I(y)
  return I(x.l+y.l,x.h+y.h)
 __radd__=__add__
 def __neg__(x):return I(-x.h,-x.l)
 def __sub__(x,y):return x+(-y)
 def __rsub__(x,y):return y+(-x)
 def __mul__(x,y):
  if not isinstance(y,I):y=I(y)
  v=[x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h];return I(floor(min(v),S),ceil(max(v),S))
 __rmul__=__mul__
 def __truediv__(x,y):
  if not isinstance(y,I):y=I(y)
  assert y.l*y.h>0
  return x*I(floor(S*S,y.h),ceil(S*S,y.l))
 def __rtruediv__(x,y):return I(y)/x
 def sqrt(x):
  assert x.l>=0
  return I(isqrt(x.l*S),isqrt(x.h*S)+1)
 def val(x):return (x.l+x.h)/(2*S)
def poly(n):x=F(n,S);return 8*x**3+4*x*x-4*x-1
br=[(623489801858733528,623489801858733532),(-222520933956314407,-222520933956314402),(-900968867902419129,-900968867902419124)]
assert all(poly(a)*poly(b)<0 for a,b in br)
cc=[I(1),*[I(*t)for t in br]];cc=cc+cc[1:][::-1]
ss=[I(0),*[(1-q*q).sqrt()for q in cc[1:4]]];ss=ss+[-q for q in ss[1:][::-1]]
pts=list(product(range(7),repeat=4));dot=lambda x,y:(sum(a*b for a,b in zip(x[:3],y[:3]))+3*x[3]*y[3])%7
D=[[x for x in pts if (0 if x==(0,0,0,0)else dot(x,x)+1)==q]for q in range(8)]
fmat=[[sum(cc[dot(x,z[0])]for x in l)/len(l)for z in D] for l in D]
def labels(m5):
 B=[(0,0),(1,-1),(1,1),(2,0)]+([(5,-1),(5,1)]if m5 else[])
 P=[]
 for i,(t,u) in enumerate(B):
  for b in range(i,len(B)):
   v,y=B[b]
   for j in [-7,-4,-3,-2,-1,0,1,2,3,4,7,18]:
    diag=j==18
    if diag and i!=b:continue
    n=((4*(pow(t,-2,7)+pow(v,-2,7))-2*j*pow(t*v,-1,7))%7)if t*v else ((8-2*j)%7 if t==v==0 else None)
    for k in ([-1] if n is None else ([0,1]if n==0 else[n+1])):
     sw=0
     if t*v and k==0 and (t*t-v*v)%7==0:sw=1 if t==v else -1
     L=[(sw,0,0)]
     if t==v==0 and j%7 in(3,4):
      sign=1 if j%7==4 else -1
      if sign==1 and k==0:L=[(1 if h==0 else 0,1,h)for h in range(4)]
      if sign==-1 and k==3:L +=[(-1 if h==0 else 0,-1,h)for h in range(4)]
     for sg,xx,z in L:
      if diag and (sg!=1 or k!=0):continue
      if not m5 and (t,u)==(v,y) and t==1 and j==-7:continue
      if m5 and j!=18: # use only rows with norm<14 or 16,20,24 universally missing; no dependence on exploratory program
       if t==v==5 and j in (-7,-3):continue
      P.append((i,b,j,sg,k,xx,z))
 return B,P
def cal(B,P):
 out=[]
 for i,b,j,sg,k,xx,z in P:
  t,u=B[i];v,y=B[b]
  r=I(j-F(t*v,14)-F(77*u*y,80))/(I(18-F(t*t,14)-F(77*u*u,80))*I(18-F(v*v,14)-F(77*y*y,80))).sqrt()
  a=[I(1),r]
  for n in range(1,6):a.append(((2*n+39)*r*a[-1]-n*a[-2])/(n+39))
  fk=[I(1)]+[fmat[h][k]if k>=0 else I(0)for h in range(1,8)]
  for c in (1,2,3):
   h=4*c*c%7+1
   for od in (0,1):
    if t*v:val=fmat[h][k]
    elif t==v==0:val=cc[c*z%7]*(xx**od)if xx else I(0)
    else:val=(I(2)/len(D[h])).sqrt()*(ss if od else cc)[c*j*pow(v,-1,7)%7]
    fk.append(val)
  out.append([q*f for q in fk for f in a])
 return out
def frac(x):return F(str(x)).limit_denominator(10**9)
def tariff(data,N):
 B,P=labels(not data['bare']);T=cal(B,P);h=[frac(z)for z in data['h']];Dmax={}
 rows=[(k,list(map(frac,v)),frac(w))for k,v,w in data['rows']];assert all(w>0 for k,v,w in rows)
 sds=[]
 for (i,b,j,sg,*_),g in zip(P,T):
  c=sum(I(w*v[i]*v[b])*g[k]for k,v,w in rows)+I((h[i]+h[b])/2);z=F(c.h,S)
  key='d' if j==18 else str(abs(j))+('s'if sg else'g')
  z-=N*h[i] if j==18 else 0
  Dmax[key]=max(Dmax.get(key,z),z)
 return Dmax
if __name__=='__main__':
 import sys; d=json.load(open(sys.argv[1]));print({k:round(float(v),8)for k,v in tariff(d,d['N']).items()})
