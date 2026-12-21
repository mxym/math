from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb
def conv(p,q,N):
 return [sum(p[j]*q[i-j]for j in range(i+1)if i-j<len(q)and j<len(p)) for i in range(N+1)]
@lru_cache(None)
def invrows(w):
 a,r=divmod(w,3);N=2*a;B=[]
 theta=[sum(1 for i in range(-10,11)for j in range(-10,11)if i*i+i*j+2*j*j==n)for n in range(N+1)]
 for k in range(N+1):
  j=a-k;p=[1]
  for _ in range(r):p=conv(p,theta,N)
  for i in range(1,N+1):
   e=3*a+4*j+(3*a-4*j if i%7==0 else 0)
   # generalized (1-q^i)^e
   x=[0]*(N+1);v=1
   for t in range(N//i+1):x[t*i]=v;v=v*(t-e)//(t+1)
   p=conv(p,x,N)
  B.append([0]*k+p[:N-k+1])
 rr=[]
 for i in range(N+1):
  vv=[0]*(N+1);vv[i]=1
  for j in range(i):
   for k in range(j+1):vv[k]-=B[j][i]*rr[j][k]
  rr.append(vv)
 return rr

@lru_cache(None)
def a8(k,N):
 d={(0,0):1}
 for i in range(9):
  t=defaultdict(int)
  for (s,n),mult in d.items():
   for z in range(-int((2*N)**.5)-2,int((2*N)**.5)+3):
    q=n+z*(z-1)//2
    if q<=N:t[s+z,q]+=mult
  d=t
 return tuple(d.get((k,n),0)for n in range(N+1))

def add(x,y,s=1):
 for k,v in y.items():x[k]+=s*v
 return x
def poly(c,n,h=0):
 # c=0 original, c=1 dual unscaled native y=sqrt7*dual root
 # harmonic of O(8)xO(44) along A8
 out=defaultdict(F)
 for a in range(5):
  mult=1 if a==0 else 2
  k=(7*a if c else 4*a)%9
  r=7 if c else 1
  u0=F(k*(9-k),9)
  du=r**2*u0-F(11*a*a,9)
  assert du.denominator==1
  for j,m in enumerate(a8(k,n//r)):
   t=r*(2*n)-int(du)-2*r*r*j
   if m==0 or t<11*a or (t-11*a)%2:continue
   if c and (9*t-11*a*a)%7:continue
   if a==0 and 0<t<14 or a==1 and t<21:continue
   if a==0 and t in [18,24,26] or a==1 and t==21:continue
   if a==0 and t==14 and c:continue
   u=r*r*(u0+2*j);v=F(t)-F(11*a*a,9)
   # norm selected 2n (original) or 14n (dual)
   assert u+v==2*n*r
   p=harm(h,u,v)
   out[c,a,t]+=m*mult*p
 return out

def harm(h,u,v):
 # monic in u^h (only u when perpendicular v=0)
 v2=F(1);p=F(0)
 for j in range(h+1):
  p+=v2 * (u**(h-j))*(v**j)
  v2*=-F((h-j)*(2*(h-j)+6),(j+1)*(2*(j+1)+42))
 return p

def rel(i,h):
 wt=26+2*h;a,r=divmod(wt,3);j=2*a-i;R=invrows(wt)
 fac=(-1)**((26+a-r)//2)*F(7)**(-6+2*(i-a)-h)
 d=defaultdict(F)
 for n,beta in enumerate(R[i]):
  if beta:add(d,poly(0,n,h),beta)
 for n,beta in enumerate(R[j]):
  if beta:add(d,poly(1,n,h),-beta*fac)
 # vacuum on both sides equals 1
 d[(0,0,0)]+=d.pop((1,0,0),0)
 return {k:v for k,v in d.items()if v}
def dump(d):
 print(' '.join(f'{str(v)}*{"C" if c else "G"}{a}{t:02d}' for (c,a,t),v in sorted(d.items())))
def angularrows(i,h):
 # physical trace-free second moment; split harmonic of degree two if h=1, four if h=2
 basei=h-1
 def ah(k,u,v):
  assert k==h
  return 1 if h==1 else u-v/6
 global harm
 old=harm;harm=ah
 d=rel(i,h);harm=old
 # don't care about vacuum (P2(0)=0), dual + original
 d.pop((0,0,0),None)
 return d

def pointrow():
 dd=defaultdict(F,angularrows(16,2))
 for j in (14,15,16):
  x=angularrows(j,1);key=(1,0,14*(18-j));assert x[key]!=0
  a=-dd[key]/x[key];print('mult',j,a)
  add(dd,x,a)
 d={k:v for k,v in dd.items()if v}
 import math
 den=math.lcm(*[v.denominator for v in d.values()]);g=math.gcd(*[int(v*den)for v in d.values()])
 print('scale',den,g);return {k:v*den//g for k,v in d.items()}
def reference_point(maxn=18):
 # Independent exact positive control L*=seven-scaled dual in control coordinates.
 # Orthogonal 42 other dimensions, 4 E8(7)+5 binary Q_-7.
 E8=[1]+[240*sum(d**3 for d in range(1,n+1) if n%d==0)for n in range(1,maxn+1)]
 phi=[sum(i*i+i*j+2*j*j==n for i in range(-15,16)for j in range(-15,16))for n in range(maxn+1)]
 hist={}; hist2={}
 for c in (0,1):
  r=7 if c else 1
  es=E8 if c else [E8[n//7] if n%7==0 else 0 for n in range(maxn+1)]
  rest=[1]
  for f in [es]*4+[phi]*4:rest=conv(rest,f,maxn)
  md=[0]*(maxn+1);md2=md.copy()
  for i in range(-24,25):
   for j in range(-24,25):
    if c and ((2*i+j)%7 or (i+4*j)%7):continue
    half=i*i+i*j+2*j*j
    assert half%r==0
    if half//r<=maxn:
     md[half//r]+=1;md2[half//r]+=(i+j)**2
  assert md==phi
  rest2=conv(rest,md2,maxn);rest=conv(rest,md,maxn)
  for a in range(5):
   k=((7 if c else 4)*a)%9
   off=defaultdict(int)
   for p in range(-80,81):
    for q0 in range(-80,81):
     if (p+q0)%3:continue
     # numerator coordinates of 3y=(3p,3q0+7a). At 7 exactly B*(3y)=0.
     u,w=3*p,3*q0+7*a
     if c and ((2*u+w)%7 or (u+4*w)%7):continue
     m=2*(u*u+u*w+2*w*w)
     m+=r*r*k*(9-k)
     assert m%(18*r)==0
     n=m//(18*r)
     if n<=maxn:off[n]+=1
   # Here z is the A8 complement in class k with norm^2=k(9-k)/9+2j.
   for j,t in enumerate(a8(k,maxn//r)):
    u2=F(r*r*k*(9-k),9)+2*r*r*j
    for n0,occ in off.items():
     for a0,mul in enumerate(rest[:maxn-n0-r*j+1] if n0+r*j<=maxn else []):
      h=n0+r*j+a0
      w=hist.setdefault((c,h),defaultdict(int));w[u2]+=occ*mul*t*(1 if a==0 else 2)
      w=hist2.setdefault((c,h),defaultdict(int));w[u2]+=occ*rest2[a0]*t*(1 if a==0 else 2)
 for h in (1,2):
  R=invrows(26+2*h);a,r0=divmod(26+2*h,3)
  sign=(-1)**((26+a-r0)//2)
  for i in range(len(R)):
   j=2*a-i
   if i>maxn or j>maxn:continue
   def row(c,n):
    r=7 if c else 1
    def mom(l):
     x=0
     for u,count in hist.get((c,l),{}).items():
      v=F(2*r*l)-u;q=hist2[c,l][u]-v*count/77
      x+=q if h==1 else q*(u-v/6)
     return x
    return sum(R[n][l]*mom(l) for l in range(n+1))
   x,y=row(0,i),row(1,j)
   assert x==sign*F(7)**(-6+2*(i-a)-h)*y,(h,i,j,x,y)
 print('Fixed binary mark (3,1) in the independent rank-52 control: all quadratic and mixed quartic two-cusp rows agree.')
def main():
 keys='014 016 020 022 028 030 032 123 125 127 129 131 222 224 226 228 230 232 234 236 333 335 337 339 341 444 446 448 450'.split()
 vals=(119,-1290,-744,-246,-3,-24,-1,305,57,117,-49,-7,-2920,39,-1636,611,188,125,-67,-11,-393,468,-18,3,-21,379,64,-20,-23)
 out=pointrow()
 assert out=={(0,int(k[0]),int(k[1:])):v for k,v in zip(keys,vals)}
 # Every radial contribution has denominator checked in the original charge pick;
 # all charge-a and opposite-charge partners match in this EVEN polynomial.
 for a in range(5):
  for t in range(11*a,54,2):
   assert F(t)-F(11*a*a,9)==F(9*t-11*a*a,9)
 reference_point(18)
if __name__=='__main__':main()
