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
Sraw=Sraw.replace('allowed(n,k,0,e,','allowed(n,k,J,e,').replace('comp4(n,k,0,e,','comp4(n,k,J,e,').replace('max(0,44-n)','max(0,45-n+J)')
ref={};exec(Sraw.replace('max(0,54-n+k)','(max(0,54-n+k)+offset)'),ref)
@cache
def bound(n,k,off,e,T):
 ref['offset']=off;ref['erange']=[e];vals=[]
 for _,M,c,z in ref['both'](n,k,T,32):
  if ref['walkcut'](n,k,e,T,M,c):vals.append(M)
 return None if not vals else (min(vals),max(vals))
SC=[(1,137,11,2018,2020),(1,138,11,2022,2040),(1,139,11,2032,2060),(1,138,12,2038,2040),(1,139,12,2046,2060),(1,140,12,2056,2080),(0,139,13,2060,2060),(1,139,13,2060,2060),(1,140,13,2070,2080),(1,141,13,2078,2100),(1,141,14,2092,2100),(1,142,15,2116,2120)]
J=1;ref['J']=1;ref['offset']=1
for a,e,T,lo,hi in SC:
 ref['erange']=[e];rs=[(m,c,r-3*T)for ee,m,c,r in ref['both'](41,8,T,32) if lo<=m<=hi and ref['walkcut'](41,8,e,T,m,c)];assert rs and max(v[2]for v in rs)<58
 print(a,e,T,len(rs),max(v[2]for v in rs))
print('PASS: all 12 one-intersection spectral ranges fail the closed-star open-pair lower bound 58')
