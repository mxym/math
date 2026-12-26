"""Independent integer checks of the signs, packet shapes, Frobenius rows and integer obstruction."""
from itertools import product
from math import comb
for t,ell in [(18,7),(22,6)]:
 # h=Hamming difference on old single sites; c and c' are the two neutral costs.
 found=set()
 for k,h,I,O in product((-6,-2,2,6),range(t+1),range(ell+1),range(ell+1)):
  if I+O>ell:continue
  c=(46-k)//2;d=(46+k)//2
  if h+2*ell+2*(O-I)!=c or (t-h)+2*ell+2*(I-O)!=d:continue
  if (c<=24 and O)or(d<=24 and I):continue
  if (c==26 and O not in (1,2))or(d==26 and I not in (1,2)):continue
  found.add((k,t-2*h,I,O))
 assert found=={(2,2,0,0),(-2,-2,0,0),(6,2,1,0),(6,-2,2,0),(-6,-2,0,1),(-6,2,0,2)}
 print(t,ell,sorted(found))
cases=set()
for d in product(range(4),repeat=3):
 dots=tuple(6-4*z for z in d)
 if sum(dots)!=2:continue
 R=sum(abs(s)==6 for s in dots)
 H=sum(dots[i]*dots[j] for i,j in ((0,1),(0,2),(1,2)))
 assert H==-4-16*R
 cases.add((tuple(sorted(d)),R,H))
assert cases=={((0,1,3),2,-36),((0,2,2),1,-20),((1,1,2),0,-4)}
for k in range(2,22):
 assert (6*3*6*k)+2*comb(k,2)*(-4)==4*k*(28-k)
n=17; Rmin=3*(n-10); assert Rmin==21 and 4*(n*(28-n)-8*Rmin)==76<108
assert comb(6,3)//2==10 and 3*6*6==108
print('PASS: 17 signatures require Frobenius sum >=108 but give <=76. Capacity 16.')
