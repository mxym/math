"""Exact small census behind the positive-shore and collision estimates."""
from math import comb
from itertools import product
def bc(n):return n*(n-1)//2
def scan(e):
 # External negative or zero t frequencies outside 0,1,2 determined by defect<=4.
 # Reconstruct low entries by sum n=28, sum_N t =48+2e, and Z total mass and first moment.
 budget=10-3*e;res=[]
 for n0,n3,n4,z2,z3 in product(range(budget+1),repeat=5):
  if n0+n3+3*n4+z2+3*z3 !=budget:continue
  n1=2*28-(48+2*e)-2*n0+n3+2*n4
  ns=[n0,n1,28-n0-n1-n3-n4,n3,n4];z1=(36-4*e)-2*z2-3*z3
  zs=[65-z1-z2-z3,z1,z2,z3,0]
  if min(ns+zs)<0:continue
  assert sum(ns)==28 and sum(zs)==65 and sum(t*w for t,w in enumerate(ns))==48+2*e
  assert sum(t*t*(a+b)for t,(a,b)in enumerate(zip(ns,zs)))==144-4*e
  err=sum(ns[:2])+sum(zs[2:])
  assert err<=8-2*e+budget-2*n0
  if e==2 and err==8:
   assert not(n0 or n4 or z3)
  res.append((err,ns,zs))
 return res
# Against all pairs with common induced geometry: positive shore fixed, hence same total t histogram.
# Binary-weight one bound is enough; disjoint supports may inflate rather than remove possibilities.
for e,K in ((2,8),(3,3)):
 parts=scan(e);assert max(x[0]for x in parts)==K
 ch=0
 for a,na,za in parts:
  for b,nb,zb in parts:
   if [x+y for x,y in zip(na,za)]!=[x+y for x,y in zip(nb,zb)]:continue
   ch+=1;assert a+b<=2*K-2*(na[0]+nb[0])
   if a+b>=14:assert na[0]+nb[0]<=1
   if a+b==16:assert e==2 and not(na[0]or nb[0]or na[4]or nb[4]or za[3]or zb[3])
 print('PASS',e,'internal edges:',len(parts),'one-field profiles,',ch,'compatible ordered profile pairs; maximum error',K)
# For a binary support s of size 1..8, s(s-8)>=sum_v C(d,2); d positive odd.
for s in range(1,8):assert s*(s-8)<0
assert 8*(8-8)==0 and bc(1)==0 and all(bc(t)>0 for t in (3,5,7))
assert 4*14-4==52 and 2*bc(4)-2==10 and 52-2*10==32
assert 50+26-44==32 and 32+16==48 and 48-32-2*4==8
# Independent complete integer count of possible high/one/zero selections from ordinary 8/64/11.
rows=0
for h10,h11,h12,h20,h21,h22 in product(range(5),repeat=6):
 if h10+h11+h12!=4 or h20+h21+h22!=4:continue
 n=h11+2*h12
 if n!=h21+2*h22 or n<6:continue
 rows+=1;hi=h12+h22
 assert hi>=2*(n-4)
 assert hi+6*n-16>22
print('PASS duplicate-anchor terminal:',rows,'pairs of height profiles, each would require >22 incidences into 11 blind sites')
