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
def sys0(e,T,a,lo,hi):
 d=7;Q=14*(126-e);TH=T-7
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
 for i,z in enumerate((1,14,21,63)):add(lambda r,*_:int(r==i),z)
 add(lambda r,s,*_:int(s==1),6);add(lambda r,s,*_:int(s==-1),17)
 add(lambda r,s,k,h,q,j,l,B,N:(r==1)*s,-4*a-2)
 add(lambda r,s,k,h,q,j,l,B,N:(r==1)*(B+int(s==1)),12*int(a==1)+12)
 add(lambda r,s,k,h,q,j,l,B,N:(r==0)*B-(r==1 and s==1),0)
 add(lambda r,s,k,h,q,j,l,B,N:(r in(1,2))*k,2*(e-14))
 add(lambda r,s,k,h,q,j,l,B,N:q,0);add(lambda r,s,k,h,q,j,l,B,N:q*q,Q)
 add(lambda r,s,k,h,q,j,l,B,N:q*s,49);add(lambda r,s,k,h,q,j,l,B,N:q*j,49)
 add(lambda r,s,k,h,q,j,l,B,N:B,84);add(lambda r,s,k,h,q,j,l,B,N:B*(B-1),60)
 add(lambda r,s,k,h,q,j,l,B,N:h*B+(s==1)*h,504)
 add(lambda r,s,k,h,q,j,l,B,N:h*N+(s==-1)*h,1428)
 add(lambda r,s,k,h,q,j,l,B,N:(s==-1)*N,2)
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*B-(s==1)*h,0)
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*N-(s==-1)*h,0)
 ne=len(M)
 add(lambda r,s,k,h,q,j,l,B,N:-l,-3*TH)
 add(lambda r,s,k,h,q,j,l,B,N:-l*(s==1),-TH)
 add(lambda r,s,k,h,q,j,l,B,N:-l*(s==-1),-(TH+1))
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*h*h,lo);add(lambda r,s,k,h,q,j,l,B,N:-(r<3)*h*h,-hi)
 return M,rhs,ne

def run(path):
 import json
 raw=(path/'verify.py').read_text().split("if __name__=='__main__':")[0]
 assert raw.count('max(0,54-n+k)')==2 and raw.count('for e in range(n*(27+n)//18+1):')==1
 # The single affine supported field increases the complementary +3 multiplicity, in both the Hankel and the walk-length-four tests. X still uses only six neutral modes.
 raw=raw.replace('max(0,54-n+k)','(max(0,54-n+k)+int(n==36))').replace('for e in range(n*(27+n)//18+1):','for e in ewindow:')
 v={};exec(raw,v)
 caps={}
 for e,m,t in admissible(36,6):caps[e]=max(t,caps.get(e,-1))
 assert max(caps.values())==31
 Amax={}
 for a in (-1,0,1):
  # Test norms of q−2(s+d_p) and q−3(s+d_p)−1. Charges −4, +3, universal integer-sum floors 44 and 33.
  Amax[a]=max(e for e in range(127) if 14*(126-e)+4*(50+14*a)-392>=44 and 14*(126-e)+9*(50+14*a)-588-33>=33)
 assert Amax=={-1:102,0:109,1:113}
 keys={};band={}
 for T in range(7,max(caps.values())+1):
  v['ewindow']=[e for e in caps if e<=max(Amax.values())and T<=caps[e]]
  ms={}
  for e,M,c,z in v['both'](36,6,T,32):
   if v['walkcut'](36,6,e,T,M,c):ms.setdefault(e,set()).add(M)
  for e,vals in ms.items():
   lim=min(vals),max(vals);band.setdefault(e,[]).append((T,*lim))
   for a,mx in Amax.items():
    if e<=mx:keys[e,T,a]=lim
 print('complete affine-spectrum window',band,flush=True)
 yy={tuple(map(int,k.split(','))):y for k,y in json.loads((Path(__file__).parent/'prices.json').read_text()).items()}
 assert keys.keys()==yy.keys() and len(keys)==19
 margins=[];nn=0
 for (e,T,a),(lo,hi)in sorted(keys.items()):
  M,b,ne=sys0(e,T,a,lo,hi);y=yy[e,T,a]
  assert len(M)==len(y) and all(type(x)is int for x in y)and min(y[ne:])>=0
  assert max(sum(x*z for x,z in zip(y,c))for c in zip(*M))<=0
  cost=sum(x*z for x,z in zip(y,b));assert cost>0;margins.append(cost);nn+=len(M[0])
 print('PASS r6 t=0 excluded:',len(keys),'strict integer systems,',nn,'columns; minimum margin',min(margins))
if __name__=='__main__':run(Path(sys.argv[1]))
