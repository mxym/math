"""Unmarked paired support and the short-footprint matching, standard library only."""
from fractions import Fraction as F
from math import isqrt
import sys
def admissible(n,k):
 j=J;N=n-k-j;a=n+27
 for e in range(n*a//18+1):
  h=2*e//n;ml=(2*h+1)*2*e-n*h*(h+1)
  mh=min((9*(2*a-63)*2*e+n*a*(63-a))//81,((a-36)*2*e+4*a*n)//9)
  for M in range(ml,mh+1,2):
   rho=max(F(2*e,n),F(isqrt(1000000*M//n),1000));p=6*e-6*n-70*k;x=F(p,N)
   if rho>=3:x=max(x,3*rho*rho-7*rho-6)
   cap=(27*M-10*e+36*n-4900*k-x*x-(p-x)**2/(N-1))//306
   if cap>=0:yield e,M,cap
limits={1:36,2:39,3:41,4:44,5:46,6:48,7:51,8:53,9:55,10:57,11:58,12:60,13:62,14:64,15:66,16:67,17:69}
def raw(n,k,j):
 global J
 J=j
 for e,M,cap in admissible(n,k):
  b=99-n;eb=693-14*n+e;cut=14*n-2*e;M2=196*b-28*cut+12*n-2*e+2*n*n-M
  for T in range(max(0,(2*e-7*n+2)//3,(M-14*e+41)//42),cap+1):
   tb=231-7*n+e-T
   if 3*tb<max(0,2*eb-7*b) or 42*tb<M2-14*eb:continue
   yield e,M,T,cut,12*n-2*e+2*n*n-M
for d,n in limits.items():
 if len(sys.argv)>1 and not int(sys.argv[1])<=d<=int(sys.argv[2]):continue
 rows=list(raw(n,7+d,d));print(d,n,rows[:4],len(rows),flush=True)
 if d==7:
  assert rows==[(219,3788,27,276,1588)]
  e,M,T,c,Mc=rows[0];assert 7*n-2*e+3*T==0 and (Mc-2*c)%8!=0
 else:assert not rows
 print('PASS',d,'support at least',n+1,flush=True)
