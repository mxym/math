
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
   if 27*M-10*e+36*n>=rhs:good.append((e,M))
 return good

def main():
 rejected=0
 for u in range(21,28):
  for m in range(3,42):
   b=99-u-m
   for ell in [0,1]:
    assert m*(29*b-198*ell)**2>49*b*(99-m)*(99-b)
    rejected+=1
 # Exact minima used in the two repeated zero-point argument.
 assert min(43-a-2*ell-u for u in range(21,28) for a in (0,1) for ell in range(3-a))==12
 assert min(comb(i,2)+comb(j,2)for i in range(7)for j in range(7)if i+j>=8)==12
 data={}
 for n in range(21,29):
  x=admissible(n,4);y=admissible(n,5);assert not y
  if x:data[n]=(len(x),sorted({e for e,M in x}))
 assert data=={26:(116,list(range(68,77))),27:(420,list(range(65,82))),28:(853,list(range(63,86)))}
 print('PASS E170: repeated-extra arithmetic',rejected,'; physical ordinary rank exactly 4; common support container 26..28; nonzero residue size 25..27')
if __name__=='__main__':main()
