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
   z=max(3*ell*ell-7*ell-6,F(s,n-k-J))if ell>=3 else F(s,n-k-J)
   rhs=4900*k+z*z+(s-z)**2/(n-k-J-1)
   if 27*M-10*e+36*n>=rhs:good.append((e,M,(27*M-10*e+36*n-rhs)//306))
 return good


from math import isqrt
from functools import cache
from pathlib import Path
Sraw=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
Sraw=Sraw.replace('for e in range(n*(27+n)//18+1):','for e in erange:')
Sraw=Sraw.replace('top=(M-2*e-6*t)//8','top=(M-2*e-6*t-2*(99-n))//8')
Sraw=Sraw.replace('allowed(n,k,0,e,','allowed(n,k,J,e,').replace('comp4(n,k,0,e,','comp4(n,k,J,e,').replace('max(0,44-n)','max(0,45-n+J)')
ref={};exec(Sraw.replace('max(0,54-n+k)','(max(0,54-n+k)+offset)'),ref)
@cache
def bound(n,k,off,e,T):
 ref['offset']=off;ref['erange']=[e];vals=[]
 for _,M,c,z in ref['both'](n,k,T,32):
  if ref['walkcut'](n,k,e,T,M,c):vals.append(M)
 return None if not vals else (min(vals),max(vals))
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
     if B+N>h or s==0 and B>2:continue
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

def fullrun(n,k,j,solver):
 global J
 J=j;ref['J']=j;ref['offset']=1;caps={}
 for e,M,T in admissible(n,k):caps[e]=max(caps.get(e,-1),T)
 mx={a:edgeCap(n,a)for a in (-1,0,1)}
 good=[];p={};stats=Counter()
 for T in range(7,max(caps.values())+1):
  ref['erange']=[e for e in caps if e<=max(mx.values()) and T<=caps[e]];by={}
  for e,M,c,z in ref['both'](n,k,T,32):
   assert z-3*T>=99-n
   if ref['walkcut'](n,k,e,T,M,c):by.setdefault(e,[]).append(M)
  for e,ms in sorted(by.items()):
   for a in (-1,0,1):
    if e>mx[a]:continue
    stats['base']+=1
    if 2*e-2*n-12>7*(n-15)+3*(T-7):stats['remote']+=1;continue
    M,b,ne=sysN(n,e,T,a,min(ms),max(ms));key=f'{a},{e},{T}';out=solver(key,M,b,ne)
    if out:p[key]=out;stats['strict']+=1
    else:good.append((a,e,T,min(ms),max(ms)))
 print('FRO',n,k,j,stats,good,flush=True)
 return p,good
import json,zlib,base64
if __name__=='__main__':
 for n,k,pair in [(39,7,59),(41,8,34),(43,9,0)]:
  P=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/f'prices{n}.b64').read_text())));assert len(P)==pair;seen=set();met=[0,10**100]
  def checker(ky,M,b,ne):
   if ky not in P:return None
   assert ky not in seen;seen.add(ky);y=[0]*len(b)
   for i,v in P[ky]:assert type(i)is type(v)is int and 0<=i<len(y)and not y[i]and v;y[i]=v
   assert min(y[ne:],default=0)>=0
   s=[(i,v)for i,v in enumerate(y)if v];rhs=sum(v*b[i]for i,v in s)
   assert rhs>0 and all(sum(v*M[i][j]for i,v in s)<=0 for j in range(len(M[0])))
   met[0]+=len(M[0]);met[1]=min(met[1],rhs)
   return True
  ps,g=fullrun(n,k,0,checker);assert set(ps)==seen==set(P) and not g
  print('PASS',n,k,'strict point columns/minimum margin',met if P else 'no price needed')
 print('PASS: true neutral minus-four ranks 7/8/9 with the signed support and closed star require >=40/42/44 stations')
