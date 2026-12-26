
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



from fractions import Fraction as F
from math import comb,isqrt
def cofn(S):
 a,b,c,d,e=S
 return [[c*e-d*d,c*d-b*e,b*d-c*c],[c*d-b*e,a*e-c*c,b*c-a*d],[b*d-c*c,b*c-a*d,a*c-b*b]]
def Hpoly(n,k,e,m,t,one=0):
 S=[n,0,2*e,6*t,3*m-4*e-6*t-2*one]
 S=[z-k*(-4)**j for j,z in enumerate(S)]
 ad=cofn(S);det=sum(j*x for j,x in zip(S[:3],ad[0]));poly=[det]+[0]*4
 for i in range(3):
  for j in range(3):poly[i+j]-=ad[i][j]
 return poly
def shifted(f,b):
 return [sum(f[k]*comb(k,j)*b**(k-j)for k in range(j,len(f)))for j in range(len(f))]

for n,k,target in [(29,5,2),(32,6,4),(34,7,0)]:
 D=admissible(n,k);cts=0;worst=None
 for e,m,tmax in D:
  b=max(F(2*e,n),F(isqrt(10**6*m//n),1000))
  for t in range(target,tmax+1):
   coeff=shifted(Hpoly(n,k,e,m,t),b)
   if any(z>=0 for z in coeff):print('NOTNEG',n,k,e,m,t,coeff,flush=True);raise ValueError
   worst=coeff[0]if worst is None else max(worst,coeff[0]);cts+=1
 assert (n,k,len(D),cts) in [(29,5,81,35),(32,6,102,11),(34,7,7,7)]
 print('PASS n,k,initial,shifted determinant certificates:',n,k,len(D),cts,'worst constant',worst,flush=True)
def test():
 for h in range(20,34):
  for m in range(3,42):
   b=99-h-m
   for ell in (0,1):
    if m*(29*b-198*ell)**2<=49*b*(99-m)*(99-b):
     assert h+m-3<35 # triple union bound
 assert not admissible(33,7)and not admissible(35,8)
 assert max(t for e,M,t in admissible(35,7))==8
 assert not admissible(34,7) or len(admissible(34,7))==7 # all 7 ruled out in moment loop above
 print('PASS E198: <=35-site container; real rank at most six')
test()
