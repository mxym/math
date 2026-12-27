from pathlib import Path
import sys
from fractions import Fraction as F
from math import isqrt,comb
# Necessary conditions only. Subset size n, number of required -4 modes k.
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


from math import gcd,lcm
from collections import Counter
def sysN(n,e,T,a,lo,hi):
 d=7;m=n-36;Q=2*n*n-67*n+1584-14*e;TH=T-7
 cs=[]
 for r in range(4):
  # 0=p;1=U;2=R;3=O. k is d_H, h=d_X. P⊂X.
  for s in (-1,0,1):
   if (r==0 and s!=a) or (r==3 and s) or (r==1 and s==1 and a==1):continue
   for k in ((14,) if r==0 else range(1 if r==1 else 2,15)):
    h=k+int(r==1);q=h-(7 if r<3 else 4);pval=(3,-1,0,0)[r];l=max(0,k-7) if r in (1,2)else 0
    if h>14 or l>TH:continue
    for B in range(7):
     N=B+4*s+2
     if N<0 or B+N>14 or (s==1 and B!=0)or(s==-1 and N>1):continue
     if B+N>h:continue
     if r==1 and (B<int(a==1)or N<int(a==-1)):continue
     cs.append((r,s,k,h,q,pval,l,B,N))
 M=[];rhs=[]
 def add(f,b):M.append([f(*x)for x in cs]);rhs.append(b)
 for i,z in enumerate((1,14,n-15,99-n)):add(lambda r,*_:int(r==i),z)
 add(lambda r,s,*_:int(s==1),6);add(lambda r,s,*_:int(s==-1),17)
 add(lambda r,s,k,h,q,j,l,B,N:(r==1)*s,-4*a-2)
 add(lambda r,s,k,h,q,j,l,B,N:(r==1)*(B+int(s==1)),12*int(a==1)+12)
 add(lambda r,s,k,h,q,j,l,B,N:(r==0)*B-(r==1 and s==1),0)
 add(lambda r,s,k,h,q,j,l,B,N:(r in(1,2))*k,2*(e-14))
 add(lambda r,s,k,h,q,j,l,B,N:q,11*m);add(lambda r,s,k,h,q,j,l,B,N:q*q,Q)
 add(lambda r,s,k,h,q,j,l,B,N:q*s,49-2*m);add(lambda r,s,k,h,q,j,l,B,N:q*j,49-2*m)
 add(lambda r,s,k,h,q,j,l,B,N:B,84);add(lambda r,s,k,h,q,j,l,B,N:B*(B-1),60)
 add(lambda r,s,k,h,q,j,l,B,N:h*B+(s==1)*h,72+12*n)
 add(lambda r,s,k,h,q,j,l,B,N:h*N+(s==-1)*h,204+34*n)
 add(lambda r,s,k,h,q,j,l,B,N:(s==-1)*N,2)
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*B-(s==1)*h,0)
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*N-(s==-1)*h,0)
 ne=len(M)
 add(lambda r,s,k,h,q,j,l,B,N:-l,-3*TH)
 add(lambda r,s,k,h,q,j,l,B,N:-l*(s==1),-TH)
 add(lambda r,s,k,h,q,j,l,B,N:-l*(s==-1),-(TH+1))
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*h*h,lo);add(lambda r,s,k,h,q,j,l,B,N:-(r<3)*h*h,-hi)
 return M,rhs,ne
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

def run(up):
 import json
 n,k=38,7
 raw=(up/'verify.py').read_text().split("if __name__=='__main__':")[0]
 assert raw.count('max(0,54-n+k)')==2 and raw.count('for e in range(n*(27+n)//18+1):')==1
 raw=raw.replace('max(0,54-n+k)','(max(0,54-n+k)+1)').replace('for e in range(n*(27+n)//18+1):','for e in ewindow:')
 v={};exec(raw,v)
 caps={}
 for e,m,t in admissible(n,k):caps[e]=max(t,caps.get(e,-1))
 ecap={a:edgeCap(n,a)for a in (-1,0,1)};assert ecap=={-1:115,0:121,1:125}
 band={};keys={}
 for T in range(7,max(caps.values())+1):
  v['ewindow']=[e for e in caps if e<=max(ecap.values())and T<=caps[e]]
  ms={}
  for e,M,c,_ in v['both'](n,k,T,32):
   if v['walkcut'](n,k,e,T,M,c):ms.setdefault(e,set()).add(M)
  for e,S in ms.items():
   lim=min(S),max(S);band[e,T]=lim
   for a,mx in ecap.items():
    if e<=mx:keys[e,T,a]=lim
 yy={tuple(map(int,key.split(','))):w for key,w in json.loads((Path(__file__).parent/'prices.json').read_text()).items()}
 assert band=={(123,7):(1742,1744),(124,7):(1750,1760),(125,7):(1758,1776),(125,8):(1772,1776)}
 assert keys.keys()==yy.keys() and len(yy)==4
 nc=0;cost=[]
 for (e,T,a),(lo,hi)in sorted(keys.items()):
  M,b,ne=sysN(n,e,T,a,lo,hi);y=yy[e,T,a]
  assert len(M)==len(y)and all(type(z)is int for z in y)and min(y[ne:])>=0
  assert max(sum(x*z for x,z in zip(y,col))for col in zip(*M))<=0
  nc+=len(M[0]);cost.append(sum(x*z for x,z in zip(y,b)))
 assert min(cost)>0
 print('PASS no closed star and independent supported 123 on at most 38 sites with seven −4 modes:',band,nc,'columns, minimum strict',min(cost))
if __name__=='__main__':run(Path(sys.argv[1]))
