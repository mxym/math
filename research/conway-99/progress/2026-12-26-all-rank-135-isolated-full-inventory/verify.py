from itertools import product
from math import comb
L=[]
for n in range(67):
 D=114+2*n
 if D<132:continue
 for u,v,w in product(range(n+1),range(n//2+1),range(n//3+1)):
  if u+2*v+3*w!=n:continue
  l=20*u+30*v+30*w
  if D<l+6*u:continue
  N2=D-l-3*u;assert N2<45
  # No identical grid support can hold two marked classes at this inventory.
  b=max(0,comb(w,2)-w*w//4);k=(3*D-396)//2
  if k<b:continue
  h=99-3*n+2*b-k-3*N2;L.append((n,u,v,w,N2,b,h))
assert L==[(9,0,3,1,12,0,36),(9,1,1,2,19,0,15),(10,0,2,2,14,0,24),(10,1,0,3,21,1,5),(11,0,1,3,16,1,14),(12,0,0,4,18,2,4)]
assert all(2*(d-int(d==2))>=d for d in (0,1,2,3,4))
print('n,u,v,w; max number of two-grid lines, required double-full points, required no-full subdivided K4 roots')
for row in L:print(*row)
print('PASS at most six inventories; all require >=4 roots of one no-full shape.')
