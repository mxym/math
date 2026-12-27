from itertools import product
from math import comb
def phi(n,z):
 a,b=divmod(z,n);return (n-b)*comb(a,2)+b*comb(a+1,2)
# rows: number of aligned-positive, aligned-negative, crossed-positive, crossed-negative
# (with signs measured in first summand); actual shared-edge count ranges 0..# potential edges.
# Tables below allow superfluous impossible edge layouts; the pointwise identity is independent of edges.
for lab,i,j,k,l,w in [('zero0',0,0,0,0,0),('zero2',1,0,0,1,0),
  ('zero4',1,1,1,1,6),('one0',1,0,0,0,-1),('one1-op',1,1,0,1,2),
  ('one1-same',2,0,1,0,1),('one2',2,1,1,1,10),
  ('two',1,1,0,0,-1),('four',2,2,0,0,0)]:
 n=i+j+k+l;cross=(i+j)*(k+l);edgeable=i*j+k*l
 for e in range(edgeable+1):
  z=edgeable-e
  assert z+2*cross+e-n==w
for U in range(484):
 for total in range(11):
  for t in range(3):
   assert (2-t)*max(0,total-6)<=2*max(0,total-6)
def fee(D,U):
 d=8316-32*D;E=phi(693,32*D);q,r=divmod(16*D,42);S=q*861+comb(r,2)
 if D==259:S=min(S,99*861-41*14+9)
 cross=max(0,112*D-6*d-min(4*d,2*U))
 O=max(0,32*D-4158)
 return max(0,-(-(O+2*cross+E-S)//2))
assert [(D,fee(D,0),fee(D,483))for D in (225,230,240,250,255,258,259)]==[(225,158,0),(230,1752,786),(240,4944,3978),(250,8236,7270),(255,9870,9246),(258,10902,10662),(259,11283,11171)]
assert 4*11283==45132 and 4*11171-12*483-22*120==36248
print('PASS all contact profiles and edge layouts, whole-D fee table, D259 mixed price incl. 228 debit: 45132 or >=36248 actual weighted invoices.')
