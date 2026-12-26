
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


for n in [34]:
 D=admissible(n,6);out=[]
 for a in (0,1):
  for l in range(3-a):
   b=14-l;tmin=2*(7-l)-a # at most a shared triangle; y has 7 matching pairs with at most l missing
   for e,m,tmax in D:
    s=2*e-2*b;p=s//(n-2);lm=2*b*b+(2*p+1)*s-(n-2)*p*(p+1)
    if lm>m or tmin>tmax:continue
    x=max(F(2*e,n),F(isqrt(10**6*m//n),1000))
    for t in range(tmin,tmax+1):
     if not all(c<0 for c in shifted(Hpoly(n,6,e,m,t,2*max(0,b*(b+1)//2-n+1-b//2)),x)):out.append((a,l,e,m,t))
 assert len(D)==1005 and not out;print('PASS 34 sites: 1005 mother rows, zero for repeated s with six real minus modes')

