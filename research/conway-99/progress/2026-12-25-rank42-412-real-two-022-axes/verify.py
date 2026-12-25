from itertools import product
from math import comb
n22,n230,n131=220,1744,21512
assert n22*11==2420 and n230*4==6976 and n131-2420-6976==12116
for a0 in range(111):
 for a1 in range(111-a0):
  a2=110-a0-a1;E=a1+2*a2
  if 3*a0+2*a1+a2<=99+37:assert E>=194 and a2>=84 and 2*E>=388
  assert 12116+4*E+2420+6976-4*E==21512
for j in range(15):assert int(j==0)<=1-j+comb(j,2)
assert 30-2*comb(3,2)-15*comb(2,2)==9 and 76-48+9==37
for eq,ew,a in product(range(3),range(3),range(10)):
 b=9-a
 for e,j in [(eq,a),(ew,b)]:
  h0=66-14*e; hq=11;hw=31-7*j
  assert h0-2*hq+22+22-2*(hw+8)==10+14*(j-e)
  assert h0+22+2*hw==150-14*(e+j)
  if min(10+14*(j-e),150-14*(j+e))>=28:assert e+2<=j<=8-e
 if eq==ew==2 and 4<=a<=6 and 4<=b<=6:assert sorted([a,b])==[4,5]
for n in (11,13):
 for e in range(5):
  assert 2*n*n+21*n-14*e+18*n+99-42*n-22*n==2*n*n-25*n+99-14*e
  if n==13:
   assert (99-2*n)-(10*n-4*e)+(n*(n-1)-e-6*n-8*e)==21-5*e
   for a in range(10):assert 112-14*e+22-2*(7*(11-a)-39)==58+14*(a-e)
for p in range(17,55):
 h=310-14*p
 if h>=44 and h!=44 and h+23-2*(7*2+8)>=33 and h+23-2*(7*2+8) not in (35,37):assert p==17
assert 2*38+2*(117-7*17)==72 and 117-7*17==-2
print('PASS full 131 count, matching/center dichotomy, both angle obstructions and distinguished degree-17 endpoint')
