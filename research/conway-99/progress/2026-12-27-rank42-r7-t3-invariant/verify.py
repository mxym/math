from pathlib import Path
from functools import cache
from fractions import Fraction as F
from math import isqrt
import sys,json,zlib,base64
def deps(path):
 s=(path/'verify.py').read_text().split("if __name__=='__main__':")[0]
 assert s.count('max(0,54-n+k)')==2 and s.count('for e in range(n*(27+n)//18+1):')==1
 s=s.replace('for e in range(n*(27+n)//18+1):','for e in erange:').replace('max(0,54-n+k)','(max(0,54-n+k)+offset)')
 d={};exec(s,d);return d
@cache
def bound(n,k,off,e,T):
 ref['offset']=off;ref['erange']=[e];vals=[]
 for _,M,c,z in ref['both'](n,k,T,32):
  if ref['walkcut'](n,k,e,T,M,c):vals.append(M)
 return (min(vals),max(vals))if vals else None

def admissible(n,k):
 L=3+F(n,9);good=[]
 for e in range(n*L//2+1):
  d=F(2*e,n);b=d.numerator//d.denominator
  mlo=(2*b+1)*2*e-n*b*(b+1)
  mhi=2*(min((2*L-7)*2*e+n*L*(7-L),(L-4)*2*e+4*L*n)//2)
  for M in range(mlo,mhi+1,2):
   # Rational lower bound to sqrt(M/n); every operation checks an inequality outward.
   ell=max(d,F(isqrt(10**6*M//n),1000));s=6*e-6*n-70*k
   z=max(3*ell*ell-7*ell-6,F(s,n-k))if ell>=3 else F(s,n-k)
   rhs=4900*k+z*z+(s-z)**2/(n-k-1)
   if 27*M-10*e+36*n>=rhs:good.append((e,M,(27*M-10*e+36*n-rhs)//306))
 return good
def edgeCap(n,a):
 m=n-36;qs=49-2*m;cend=2*n*n-67*n+1584
 def ok(e):
  Q=cend-14*e
  for B in range(-4,5):
   for C in range(-4,5):
    for shift in range(-2,3):
     c=-m+B+C;g=Q+23*(B*B+C*C)+2*(7*a+2)*B*C+2*(B+C)*qs-22*c*shift+99*shift*shift
     c-=9*shift;gp=7+B*a+3*C+shift
     if g<abs(11*c+gp)+gp*gp:return False
  return True
 return max(e for e in range(n*(n+27)//18+1)if ok(e))

from itertools import product,combinations_with_replacement
from collections import Counter
def build(e,T,de,a,integral=False):
 t=3;du0=11;nu=4+de;TH=T-nu
 cs=[]
 for r in range(7):
  # p, U matched in U, U matched in C, R, C matched in C, C matched in U, O minus C
  p=r==0;u=r in(1,2);c=r in(4,5);o=c or r==6;x=not o;H=r in(1,2,3);ad=u or c
  for s in (-1,0,1):
   if p and s!=a or o and s!=(-1 if c else 0)or a==1 and ad and s==1:continue
   for k in ([du0]if p else range(int(r in(1,5)),15)):
    h=k+int(ad);q=h-(7 if x else 4);dp=3*p-int(ad);l=max(0,k-7+int(r==2))if H else 0
    if h>14 or l>TH or integral and c and h<3:continue
    for B in range(7):
     N=B+4*s+2
     if N<0 or N+B>14 or s==1 and B or s==-1 and N>1:continue
     if de and ((r==4)!=(s==-1 and N==1)):continue
     if not p and not 0<=B-int(ad and a==1)<=k:continue
     for dc in ((t,)if p else (0,)if r in(1,5)else (1,)if r in(2,4)else range(3)):
      uu=du0 if p else 2-int(ad)-dc
      if dc>N or dc>14-h or N+B-dc>h or uu<0 or uu>k:continue
      cs.append((r,s,k,h,q,dp,l,B,N,dc,uu))
 mat=[];rhs=[];ub=[];ur=[]
 def eq(f,b):mat.append([int(f(*z))for z in cs]);rhs.append(b)
 def le(f,b):ub.append([int(f(*z))for z in cs]);ur.append(b)
 for i,v in enumerate((1,2*nu,3-2*de,24,2*de,3-2*de,60)):
  eq(lambda r,*args:r==i,v)
 flags=[]; lens=[]
 for r,s,k,h,q,pd,l,B,N,c,u in cs:
  flags.append((r<4,s==1,s==-1,r in(4,5),r in(1,2),r==0))
  lens.append((h,B,N,c,u,int(r in(1,2,4,5))))
 names=(36,6,17,3,11,1)
 for j,n in enumerate(names):
  mat.append([int(f[j])for f in flags]);rhs.append(n)
  for m in range(j+1):
   if m!=j:
    mat.append([int(f[j])*g[m]-int(f[m])*g[j]for f,g in zip(flags,lens)]);rhs.append(0)
   mat.append([g[j]*g[m]+int(f[j])*g[m]-12*int(f[j])*int(f[m])for f,g in zip(flags,lens)]);rhs.append(2*n*names[m])
 eq(lambda r,s,k,h,q,j,l,B,N,c,u:s*(r in(1,2,4,5)),-4*a-2)
 eq(lambda r,s,k,h,q,j,l,B,N,c,u:(r in(1,2,3))*k,2*(e-11))
 eq(lambda r,s,k,h,q,j,l,B,N,c,u:q,0);eq(lambda r,s,k,h,q,j,l,B,N,c,u:q*q,14*(126-e))
 eq(lambda r,s,k,h,q,j,l,B,N,c,u:q*s,28);eq(lambda r,s,k,h,q,j,l,B,N,c,u:q*j,28)
 eq(lambda r,s,k,h,q,j,l,B,N,c,u:(s==-1)*N,2)
 # Derived from the same flags; add first degree (all global edges) and incidence of degree in X vs B,N.
 eq(lambda r,s,k,h,q,j,l,B,N,c,u:B,84)
 le(lambda r,s,k,h,q,j,l,B,N,c,u:l,3*TH)
 le(lambda r,s,k,h,q,j,l,B,N,c,u:(s==1)*l,TH)
 le(lambda r,s,k,h,q,j,l,B,N,c,u:(s==-1)*l,min(2*TH,TH+1))
 return cs,mat,rhs,ub,ur
def add_shell(S,su,dy,XB,YB):
 cs,mat,rhs,ub,ur=S
 mat=mat[:];rhs=rhs[:];ub=ub[:];ur=ur[:]
 def put(eq,fn,cost):
  row=[int(fn(*z))for z in cs]
  if eq:mat.append(row);rhs.append(cost)
  else:ub.append(row);ur.append(cost)
 put(True,lambda r,s,k,h,q,j,l,B,N,c,u:(r in(4,5))*h,su)
 for sign in (1,-1):
  put(False,lambda r,s,k,h,q,j,l,B,N,c,u:sign*(r<4)*h*h,XB[int(sign==1)]*sign)
  put(False,lambda r,s,k,h,q,j,l,B,N,c,u:sign*(r<6)*(h+c)**2,YB[int(sign==1)]*sign)
 # dy=number added triangles; there are exactly de triangles that contained two exterior C, all through p.
 de=next(v//2 for i,v in enumerate(rhs)if i==4)
 put(False,lambda r,s,k,h,q,j,l,B,N,c,u:-(r in(4,5))*((h+c)//2),-dy-de)
 put(False,lambda r,s,k,h,q,j,l,B,N,c,u:(r in(4,5))*max(1,h+c-7),dy+de)
 put(False,lambda r,s,k,h,q,j,l,B,N,c,u:r in(4,5)and h==4,2)
 return cs,mat,rhs,ub,ur
def cv(S):
 cs,M,b,C,h=S
 return M+[[-int(z)for z in row]for row in C], b+[-int(z)for z in h],len(b)

def run(solver):
 from collections import Counter
 stats=Counter();prices={};sur=[];pending=[]
 for a in (0,1):
  for de in (0,1):
   for T in range(4+de,16):
    for e in range(107+T,127):
     # g=s+d_p-q has charge two, hence its integer norm ≥22.
     if 14*(126-e)+50+14*a-112<22:continue
     X=bound(36,7,0,e,T)
     if not X:continue
     S=build(e,T,de,a,a==1)
     root=solver(f'{a},{de},{e},{T}',S)
     if root:prices[f'{a},{de},{e},{T}']=root;stats['root']+=1;continue
     if a==0:
      pending.append((a,de,e,T,'root'));continue
     for su in range(9,edgeCap(39,a)-e-de+1):
      for dy in range(3-de,(su+2*de)//2-de+1):
       ey=e+su+de;ty=T+dy
       if 2*ey-90>168+3*(ty-7):continue
       Y=bound(39,7,1,ey,ty)
       if not Y:continue
       K=f'{a},{de},{e},{T},{su},{dy}'
       if su<=10-de:sur.append(K);continue
       rr=solver(K,add_shell(S,su,dy,X,Y))
       if not rr:pending.append(K)
       else:prices[K]=rr;stats['shell']+=1
 print('grid',stats,'sur',len(sur),'pending',pending,flush=True)
 return prices,sur,pending

if __name__=='__main__':
 ref=deps(Path(sys.argv[1]));Z=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/'prices.b64').read_text())))
 coarse=admissible(36,7);assert max(t for e,M,t in coarse)==15 and min(e-t for e,M,t in coarse)==107
 assert edgeCap(39,1)==131
 seen=set();metrics=[0,None]
 def check(key,S):
  if key not in Z:return None
  assert key not in seen;seen.add(key)
  A,b,ne=cv(S);y=[0]*len(b)
  for i,v in Z[key]:
   assert type(i)==type(v)==int and 0<=i<len(y)and not y[i]and v
   y[i]=v
  assert min(y[ne:],default=0)>=0
  terms=[(j,v)for j,v in enumerate(y)if v]
  cap=max(sum(v*A[j][i]for j,v in terms)for i in range(len(A[0])))
  rhs=sum(v*b[j]for j,v in terms)
  assert cap<=0 and rhs>0
  metrics[0]+=len(A[0]);metrics[1]=min(metrics[1],rhs) if metrics[1]is not None else rhs
  return True
 p,s,u=run(check);assert not u and seen==set(Z)and len(Z)==99 and len(s)==34
 assert sum(len(k.split(','))==4 for k in Z)==47 and sum(k.startswith('0,')for k in Z)==22
 print('PASS: 47 root and 52 shell prices, exact columns and minimum strict RHS:',metrics,'; positive p, d<=10-delta')
