#!/usr/bin/env python3
from fractions import Fraction as F
from math import comb,prod
from itertools import combinations, product
from collections import Counter
D0=23971555
BASE=2401
def cap(k,s):return (49-F(s,6-k))**(6-k)*F(506-49*k-s,k)**k
def coeff_at(c,t,j): # coefficient of x^j in Q(x+t)
 return sum(c[i]*comb(i,j)*t**(i-j)for i in range(j,len(c)))
def variation(z):
 v=[i>0 for i in z if i];return sum(a!=b for a,b in zip(v,v[1:]))
def det(A):
 if not A:return 1
 return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in A[1:]])for j,v in enumerate(A[0]))
def hermite(c):
 # c=[leading coefficient,...,constant], Newton sums without division.
 r=len(c)-1;u=[r]
 for k in range(1,2*r-1):
  u.append(-sum(c[j]*u[k-j]for j in range(1,min(k-1,r)+1))-(k*c[k]if k<=r else 0))
 H=[[u[i+j] for j in range(r)]for i in range(r)]
 while H:
  if H[0][0]<0:return False
  if H[0][0]==0:
   if any(H[0]):return False
   H=[row[1:]for row in H[1:]];continue
  p=H[0][0];a=H[0];H=[[p*row[j]-row[0]*a[j] for j in range(1,len(H))]for row in H[1:]]
  from math import gcd
  g=gcd(*(v for row in H for v in row))
  if g>1:H=[[v//g for v in row]for row in H]
 return True

import math,functools
def ev(c,t):
 s=0
 for x in c:s=s*t+x
 return s
@functools.lru_cache(None)
def ecos(j,r,k,s):
 m=r-k
 total=0
 for i in range(max(0,j-m),min(k,j)+1):
  w=comb(k,i)*comb(m,j-i)
  y=w*w*F(506,k)**i*F(s,max(1,m))**(j-i)
  n=math.isqrt(y.numerator//y.denominator)
  total+=n+(n*n<y)
 return total
def sj(d,cap):
 if d==0:return [1]
 if d==1:return list(range(4,cap+1,2))
 if d==2:return sorted({a*b-x*x for a in range(4,cap+1,2)for b in range(a,cap+1,2)for x in range(1+min(a//2,1 if a==b==4 else a//2)) if a*b-x*x<=cap})
 if d==3:return [n for n in range(50,cap+1,2) if n>=68 or n in [50,54,56,60,64,66]]
 return [v for v in range(96,cap+1) if v%4 in (0,1)]
def search(k,l,r,details=False):
 sig=(-1)**(6-k);s=next(t for t in range(99)if cap(k,t)<BASE*l*D0);m=r-k
 if m<0:return
 bbound=ecos(r,r,k,s);fact=7**(r-2)
 ds=sj(6-r,bbound//fact);vals=sorted({sign*x*fact for j in ds for x in range(j,bbound//fact+1,j)for sign in (-1,1)})
 if r%2: vals=[i for i in vals if i%2==0]
 le=[];ct=Counter(); cp=int(cap(k,0))
 if r==6:
  # At full transfer rank all six roots are nonzero; use their determinant lower bound to refine the upper cap.
  lower=F(32) if k==1 else F(12)
  assert (F(506-lower,k)**k*F(lower,6-k)**(6-k))<2401**2
  cp=int(cap(k,lower))

 for h in [14*b-310 for b in range(19,27)]:
  e=(h*h-506)//2
  if abs(e)>ecos(2,r,k,s):continue
  if r==2 and e not in vals:continue
  def recur(c,j):
   if j==r+1:
    p=ev(c,7)*ev(c,-7)*(-49)**(6-r);a=c[::-1];ab=p*sig
    if ab%(BASE**2*l) or not BASE*l*D0<=ab<=cp:return
    dg=ab//(BASE*l)
    if dg%4 not in(0,3):return
    if variation([coeff_at(a,7,j)for j in range(r+1)])+variation([(-1)**j*coeff_at(a,-7,j)for j in range(r+1)])!=k:return
    ct['spectra']+=1
    if hermite(c):le.append((c,dg))
    return
   n=ecos(j,r,k,s);v=vals if j==r else range(-((n//7**(j-2))*7**(j-2)),n+1,7**(j-2))
   for x in v:
    if j%2 and x%2:continue
    if j==3 and (1+h+e+x)%49:continue
    recur(c+[(-1)**j*x],j+1)
  recur([1,-h,e],3)
 return le,ct

def main():
 assert 8*22*(D0-1)**4<2253510**5<=8*22*D0**4
 assert 2442145**5>8*28*(D0-1)**4 and 3*30**6>64*(D0-1)
 assert [cap(k,0)//(D0*BASE)for k in range(1,6)]+[F(212,6)**6//(D0*BASE)]==[2,4,3,1,0,0]
 assert [next(t for t in range(99)if cap(k,t)<l*BASE*D0)for k,l in ((1,1),(2,3),(2,4))]==[34,13,2]
 # 4 independent square-four vectors give a basis or an index-two over-lattice when det J<96.
 ds=[]
 for a,b,c,d,e,f in product((-1,0,1),repeat=6):ds.append(det([[4,a,b,c],[a,4,d,e],[b,d,4,f],[c,e,f,4]]))
 assert min(ds)==125 and max(ds)==256
 # Milgram check for singularity class k=3,l=1: nontrivial 7 phase -1, signature 0.
 assert (-1)%7 not in {j*j%7 for j in range(7)} and (2*3-6)%8==0
 for k,l,expected in [(1,1,[(0,0),(1,0),(30,0),(1804,0),(1676,0)]),(2,4,[(0,0)]*5),(2,3,[(0,0),(5,5),(94,28),(4596,22),(3392,0)])]:
  for r,target in zip(range(2,7),expected):
   le,ct=search(k,l,r)
   assert (ct['spectra'],len(le))==target,(k,l,r,ct,len(le))
   print('k,det multiplier,rankB,pre/post-real-root:',k,l,r,*target,flush=True)
   for coeffs,dg in le:print(' survivor:',coeffs,'D=',dg,flush=True)
 print('PASS sole possible inertia 2 positive / 4 negative, det L=7203; 5 cubic, 28 quartic, 22 quintic formal spectra.')
if __name__=='__main__':main()
