#!/usr/bin/env python3
"""Exact finite graph-budget checker. No solver or dependencies."""
from fractions import Fraction
from itertools import combinations_with_replacement,product
from math import comb,isqrt
def beta(m,d):
 if d==0:return 0 if m==0 else 10**18
 return d*comb(m//d,2)+(m%d)*(m//d)
def T(m):return comb(m,2)-beta(m,5)
def cap():
 a=[0]*9
 for h in combinations_with_replacement(range(4),8):
  if sum(h)!=7:continue
  z=h.count(0);k=8-z
  a[z]=max(a[z],max(0,k-2)*(h.count(2)))
 joint={}
 for H in range(12):
  n=11-H
  for Z in combinations_with_replacement(range(1,min(n,8)+1),H):
   if sum(comb(z,2) for z in Z)>2*comb(n,2):continue
   slots=2*comb(H,2)-beta(sum(Z),n)-2*beta(3*H,11)
   if slots<0:continue
   cnt=sum(a[z] for z in Z)
   for d in range(slots//2+1):joint[d]=max(joint.get(d,0),cnt)
 assert a==[0,0,4,6,6,2,0,0,0] and list(joint.items())==list(enumerate([30,28,28,24,20,20,16,12,8,4]))
 assert max(2*n+5*d for d,n in joint.items())==66
 assert 17441-30*384==5921
 return a,joint
def rho(n):
 if n<=1:return 0
 caps=[]
 for m in range(2,min(31,n)+1):
  k=1+beta(m,5)
  if n<2*k+m-2:continue
  if n>=k*m:
   caps.append(n//m*T(m)+T(n%m));continue
  j,r=divmod(n-2*k,m-2)
  caps.append(j*T(m)+T(2+r)+k-j-1)
 return max(caps,default=0)
def smax(r,d):
 q=(1+isqrt(1+8*(r//d)))//2
 while d*q*(q+1)//2<=r:q+=1
 while d*q*(q-1)//2>r:q-=1
 z=q*d+(r-d*q*(q-1)//2)//q
 assert beta(z,d)<=r<beta(z+1,d)
 return z
def rootbudget(limit):
 assert T(31)==384
 rates=[Fraction(0)]+[max(Fraction(min(d,T(j)),j) for j in range(1,32)) for d in range(1,385)]
 F=[0]*(limit+1);D=[0]*(limit+1)
 for n in range(1,limit+1):
  bound=rho(n)
  for d in range(1,385):
   r=min(bound,n*rates[d].numerator//rates[d].denominator)
   F[n]=max(F[n],2*smax(r,d)-5*d)
  D[n]=max(F[j]+D[n-j] for j in range(1,n+1))
 full=lambda n:384*66+2*n+D[n]
 assert all(full(n)<2*17441 for n in range(1472)) and full(1472)>=2*17441
 return [full(1471),2*17441,full(1472)]
if __name__=='__main__':
 print('PASS: no repeated H3-H2 source remains; unique-board and joint cap arrays',cap())
 print('PASS: no-cube incidence packing with exact per-root DP:',rootbudget(1472),'all N<=1471 excluded.')
