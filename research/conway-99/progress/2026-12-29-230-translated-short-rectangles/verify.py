from itertools import product
from math import comb
by={}
for a,b,c,d in product((-1,0,1),repeat=4):
 if a-b!=c-d:continue
 u=a-b;v=a-c;L=a+d
 assert L==b+c and {2*z-L for z in (a,b,c,d)}=={i*u+j*v for i,j in product((-1,1),repeat=2)}
 r=abs(u)+abs(v)
 assert r<=2
 if r==2:assert L==0
 if r==1:assert abs(L)==1
 if r==0:assert a==b==c==d
 by[r]=by.get(r,0)+1
assert by=={0:3,1:8,2:8}
n=0
for s in range(24,31):
 for k in range(100):
  rows=[(c,l,x) for c in range(2,5) for l in range(27) for x in range(9)
        if 4*(c+l)+k==120-2*s and 2*c-2*l+2*x-k==-44]
  for (c,l,x),(cp,lp,xp) in product(rows,repeat=2):
   assert c+lp+x==cp+l+xp==38-s-c-cp<=34-s
   n+=1
 if s>=25:assert 69-2*s<21
for m in range(1,11):
 assert m//4<=2 and m<2*8-2*2 and 2*m+4+23-28<21
 if m<7:assert 6*m>2*comb(m,2)
assert 2*(14-7)==14 and 7 not in (1,2,4)
print('PASS: exact site patterns',by,'ordered occupancy pairs',n,'small mass 1..10; integer saturation 28, 27/26/25/24 rows')
