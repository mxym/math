from itertools import product
from math import comb
assert [(i,j) for i,j in product(range(3),repeat=2) if 2+i-3>=1 and 2+j-2>=1 and i+j<=3]==[(2,1)]
for g in range(4):
 for m,n,j,site,eps in product(range(6-g),range(6-g),range(g+1),range(2),range(2)):
  k=m+j-n+site*(3-2*eps);z=2-site-m-n
  if min(k,z)<0:continue
  assert 4*(5+2*site+j)-(5*k+7*z+2*g-j)==6-2*g+2*m+12*n+10*site*eps
assert 9*8-30>36
for l0,l1,l2,l3 in product(range(15),range(7),range(4),range(3)):
 l=l0+l1+l2+l3;S=l1+2*l2+3*l3
 if not 8<=l<=14 or S>6 or (3*l+S)%2:continue
 k=(3*l+S)//2
 for k2,k3 in product(range(7),range(3)):
  if k2+3*k3+l2+3*l3>6:continue
  for k0 in range(k-k2-k3+1):assert 2*k+4*k0+6*l0!=6*k2+14*k3+8*l2+18*l3
assert 2**3//2==2**2*2//2==4
for cap,ans in [(15,59),(12,48)]:
 assert max(3*a+2*b+8*c for a,b,c in product(range(cap+1),repeat=3) if a+2*b+2*c<=cap)==ans
assert 48*311==14928 and 15302-14928==374
print('PASS both receiver types have only H3–H2 isolated original cap with U=0; uniform |J|<=3 extension, equality 42>36, shared physical H4/H3 tariffs 59/48.')
