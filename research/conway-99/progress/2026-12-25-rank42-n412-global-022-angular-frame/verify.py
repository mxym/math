"""Exact arithmetic and exhaustive scalar-support replay. Python standard library."""
from fractions import Fraction as F
from itertools import product,combinations
from math import ceil
vec=lambda x,y:[(x*x+y*y)%7,x,y]
proj=lambda x,y:(0,1)if x%7==0 else(1,(y*pow(x,-1,7))%7)
L={proj(x,y)for x,y in product(range(7),repeat=2)if x or y}
L1={proj(x,y)for t,x,y in (vec(*u)for u in product(range(7),repeat=2))if t==1}
assert len(L)==8 and len(L1)==4 and L1=={proj(*u)for u in [(1,0),(0,1),(2,2),(2,-2)]}
for a in range(56):
 b=55-a; dirs=[(1,0),(0,1),(2,2),(2,-2)]
 assert all(sum(n*u[i]*u[j]for n,u in zip([a,a,b,b],dirs))%7==(-int(i==j))%7 for i,j in product(range(2),repeat=2))
for k in range(110):
 g=1 if k>=4 else F(1,4)if k==3 else 0
 assert F(k,9+k)+F(3,143)*g<=F(21*k+10,286)
def lb(n):
 m=max(n-44,0)
 return max(0,ceil(F(9*n*m,88)),ceil(F(146*m-5*n,21)))
assert min(lb(2*a)+lb(110-2*a)for a in range(56))==128
assert [lb(i)for i in(52,54,56,58)]==[44,57,71,84]
assert 64*23-16*11+99==1395 and 112*2420-1395*99+23*99==135212
for a in range(56):
 b=55-a
 baseline=110*22**2+2*(a*(a-1)+b*(b-1)+4*(2*a)*(2*b))
 assert baseline==59180+28*a*b
assert [(j*j-k*k)//7 for j,k in[(5,2),(6,1),(7,0),(8,1),(9,2)]]==[3,5,7,9,11]
# All scalar support histograms: necessary residual per-site common-neighbor budget,
# total opposite-value bound and minimum induced degree (signed eigen-equation).
counts=[]
for s in range(1,12):
 entered=passed=0
 for bar in combinations(range(s+5),5):
  b=(-1,*bar,s+5);n=[j-i-1 for i,j in zip(b,b[1:])]
  if sum((i+1)*v for i,v in enumerate(n))%7:continue
  entered+=1;budget=2*s-16
  if budget<0:continue
  minopp=max(0,ceil(F(30-2*s-(budget+1),2)))
  if any(n[i]and n[5-i]<minopp for i in range(6)):continue
  M=sum(v*n[5-i]for i,v in enumerate(n))
  oneclass=sum(bool(n[i]or n[5-i])for i in range(3))==1
  deg_min=3 if oneclass else 1
  if deg_min>budget+1 or 2*M<s*(30-2*s)+s*deg_min*(deg_min-2):continue
  passed+=1
 assert passed==0,(s,passed)
 counts.append(entered)
assert min(6*u+2*max(0,u-4*(u-12))for u in range(14,100))==96
assert ceil(F(135212+96-59180,14))==5438 and 5438-2*27*28==3926
print('PASS sector high count 128; all scalar weights 1..11 impossible; sum Δ cost ≥96; W≥5438−2ab≥3926. Scalar histograms tested:',counts)
