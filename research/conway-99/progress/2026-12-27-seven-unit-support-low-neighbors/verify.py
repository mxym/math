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


def run(raw):
 # Outer rational bound has no float operations; it gives T<=15 and e-T>=107.
 coarse=admissible(36,7);assert max(t for e,M,t in coarse)==15 and min(e-t for e,M,t in coarse)==107

 kept=set()
 for T in range(16):
  lo=107+T;hi=min(127,114+T)
  z=raw.replace('for e in range(n*(27+n)//18+1):',f'for e in range({lo},{hi}):')
  assert z!=raw
  v={};exec(z,v)
  for e,M,c,_ in v['both'](36,7,T,32):
   if v['walkcut'](36,7,e,T,M,c):kept.add((e,T))
 # No palette or shell is removed, in particular e=125 is included when admitted.
 from collections import Counter
 cnt=Counter();cells=Counter()
 for t in range(4):
  d=7-t
  for a in (-1,0,1):
   if t==3 and a!=-1:continue
   for delta in range(t//2+1):
    nu=7-t+delta
    for T in range(nu,16):
     TH=T-nu
     for e in range(107+T,127):
      if e<114+T and (e,T)not in kept:continue
      n=14*(126-e)+50+14*a-28*d;gp=a+3-d;gs=25+7*a-7*d
      if n<22+gp*(gp+1):continue
      cells[t]+=1
      for h in ([0]if a==1 else [2,3]if a==-1 else range(7)):
       nr=6-int(a==1)-h;hun=min(h,2*nu)
       ph=nr-hun-TH
       pos=max(0,nr-TH)
       qpos=max(0,ph+int(a==1)*gp-gs-int(a==-1)*gp)
       assert 2*(pos+qpos+max(0,gp))>n-22,(e,T,t,delta,a,h)
       cnt[t]+=1
 print('norm survivors by t; h checks:',sorted(cells.items()),sorted(cnt.items()))
 print('PASS all t≤2 and all t=3 with negative anchor excluded, without a palette')
if __name__=='__main__':run((Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0])
