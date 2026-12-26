from math import comb
from itertools import combinations_with_replacement as cwr
from collections import Counter
def phi(n,d):
 if d<0 or (not n and d):return 10**8
 if not n:return 0
 q,r=divmod(d,n);return n*q*(q-1)//2+r*q
def test(e):
 out=[];details=[]
 for n0 in range(2,10-5*e):
  L={}
  for n4 in range((9-5*e-n0)//3+1):
   n3=9-5*e-n0-3*n4;n2=21-4*e+n0-2*n3-3*n4;n1=79-n0-n2-n3-n4
   for E in range(comb(n0,2)+1):
    for a3 in range(n3*n0+1):
     for a4 in range(n4*n0+1):
      a2=6*n0+2*E-2*a3-3*a4;a1=8*n0-4*E+a3+2*a4
      if not(0<=a1<=n1*n0 and 0<=a2<=n2*n0):continue
      lim=n0*(n0-1)-E-sum(phi(n,k)for n,k in zip((n1,n2,n3,n4),(a1,a2,a3,a4)))
      if phi(n0,2*E)<=lim:L[E]=max(L.get(E,-100000),lim)
  cs=[]
  for d in cwr(range(n0),n0):
   E,r=divmod(sum(d),2)
   if r or E not in L or sum(comb(i,2)for i in d)>L[E]:continue
   hi=[a for a in d if a>=3];k=len(hi);cap=min(E,comb(k,2),sum(hi)//2)
   H=max(j for j in range(cap+1)if phi(k,2*j)<=k*(k-1)-j)
   cs.append((2*E+H,E,d))
  out.append(max(cs));details.append((n0,max(L),max(cs)))
 return details
if __name__=='__main__':
 for e in (0,1):print(e,test(e))
