from fractions import Fraction as F
from math import comb
from functools import lru_cache
KM=(1,1,3,6,8,11,15,19,24,24,24)
@lru_cache(None)
def conc(d):
 ps=[(k,min(m,d))for k,m in enumerate(KM,4)]
 return sorted(set((F(M-m,K-k), F(m)-k*F(M-m,K-k))for i,(k,m) in enumerate(ps)for K,M in ps[i+1:]if all(y<=F(m)+F(M-m,K-k)*(x-k)for x,y in ps)))
@lru_cache(None)
def minimum(d):
 M=6*comb(d,2);lp=conc(d);p4=16*d
 for e in range(4*d,694):
  # Each active vertex sees >=4 active ports, <=14. Include global support-pair budget.
  for s in range(max(16,(2*e+13)//14,(p4+min(d,24)-1)//min(d,24)),min(99,2*e//4,p4)+1):
   if 18*e>27*s+s*s or p4*p4>s*(p4+2*M):continue
   if all(p4*v.denominator*w.denominator<=v.numerator*w.denominator*2*e+w.numerator*v.denominator*s for v,w in lp):return e
 return 694
if __name__=='__main__':
 print([(d,minimum(d))for d in (1,2,3,4,5,6,7,8,10,15,20,25,30,40,45,50,55,60,65,70,72,74,75,76,80,85,90,95,99,100,110,120,130,140,148)])
