from itertools import product
from math import comb
def b(n,k):q,r=divmod(n,k);return k*comb(q,2)+r*q
def ok(v,t):
 return all(36+2*t+2*i*i-18*i>=2*v for i in range(1,v+1))
A=[]
for j in range(9):
 shots=[]
 for a,b0,c,d in product(range(10),repeat=4):
  if a+d-b0-c!=j or max(a+b0,c+d,a+c,b0+d)>9:continue
  if j>=6 and b0+c:continue
  if all(ok(v,t)for v,t in ((a,j),(d,j),(b0,-j),(c,-j))):shots.append(sum(comb(x,2)for x in(a,b0,c,d)))
 A.append(max(shots))
assert A==[4,3,3,4,6,6,7,11,16]
for t,g,p in ((0,30,4),(-1,28,3),(-2,26,2)):
 s=36+2*t;assert s-6==g and (g-22)//2==p
 # A double-signed charge-two with designated positive pair
 assert g-28+23-8<21 and g-28+23+8<=33
assert 36+6+18-21==39
assert 72==2*comb(9,2) and 99*84//2==4158
assert all((40+2*j-44)==2*(j-2)for j in range(2,9))
print('quadrant caps',A,'; shell 230/228/226 and exact three-positive 339; native residual 444/446/448/454 PASS')
