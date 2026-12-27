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
 kept={};n=0;recs=[]
 for t in range(16):
  low=107+t;high=min(127,114+t)
  n+=max(0,high-low)
  z=raw.replace('for e in range(n*(27+n)//18+1):',f'for e in range({low},{high}):')
  assert z!=raw
  d={};exec(z,d)
  for e,M,c,_ in d['both'](36,7,t,32):
   if e!=125 and d['walkcut'](36,7,e,t,M,c):kept.setdefault((e,t),set()).add(M)
  recs.append((t,sorted({e for e,t0 in kept if t0==t})))
 assert kept and min(e-t for e,t in kept)==112
 print('exhaustive low e witness rows',recs)
 # Unprobed high layers e>=114+t cannot violate kappa>=112; check membership only when inside the band.
 survive={}
 for t in range(3):
  for delta in range(2):
   if delta>t//2:continue
   nu=7-t+delta
   for A in (-1,0,1):
    k=[]
    for T in range(nu,16):
     for e in range(107,127):
      # true 36-set q; no Fano. Compare q-s-dp with charge-two floor.
      Q=14*(126-e)
      if e==125 or  Q+50-28*(7-t)+14*A<28:continue
      if e-T<107:continue
      if e>=114+T or (e,T) in kept:k.append((e,T))
    if k:survive[t,delta,A]=k
 print('residual (t,delta,s_p) -> (e_X,T_X)',survive)
 assert survive=={(2,0,1):[(118,5),(118,6)],(2,1,1):[(118,6)]}
 assert kept[118,6]=={1632}
 for (t,delta,a),pairs in survive.items():
  for e,T in pairs:
   TH=T-(7-t+delta); assert TH in (0,1)
   d=7-t; g2=14*(126-e)+50+14*a-28*d
   gp=a+3-d; gs=25+7*a-7*d
   assert (g2,gp,gs)==(36,-1,-3)
   mass_R=5-TH
   mass_Q=max(0,gp+mass_R-gs)
   assert mass_R+mass_Q>(g2-22)//2
 print('PASS: all seven-mode cases t=0,1,2 excluded, with no restriction on w')

if __name__=='__main__':run((Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0])
