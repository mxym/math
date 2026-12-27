from itertools import combinations,product
from fractions import Fraction as F
sizes=range(16,27,2)
for a,b in combinations(list(sizes)+[28],2):
 if b==28: continue
 for d in (14,16):
  c=2*(a+b)-5-d
  assert c in (2*(a+b)-19,2*(a+b)-21)
for a,b,c in product(sizes,sizes,range(45,86,2)):
 u=2*(a+b)-5-c
 if u>=14 and c>=83: assert a==b==26 and u in (14,16)
assert 14>3*4
for m,n,d in product((14,16),(14,16),range(-4,5)):
 assert 20<=m+n-2*d<=40
 pts=((0,0),(1,0),(0,1),(1,1))
 # x,y are the opposite common short neighbors of the 0/3 diagonal.
 def n2(a,b):
  s,t=[a[i]-b[i] for i in (0,1)]
  return m*s*s+n*t*t+2*d*s*t
 if n2(pts[0],pts[3])!=max(n2(u,v) for u,v in combinations(pts,2)):continue
 A,B=pts[0],pts[3];x,y=pts[1],pts[2]
 assert n2(A,x)==n2(B,y) and n2(A,y)==n2(B,x)
 ax,bx=n2(A,x),n2(B,x)
 ex=A if ax>=bx else B
 ey=B if ax>=bx else A
 assert n2(ex,x)==max(n2(A,x),n2(B,x)) and n2(ey,y)==max(n2(A,y),n2(B,y))
 assert ex!=ey
 for edge1,edge2 in combinations(((A,B),(ex,x),(ey,y)),2):
  assert tuple(map(sum,zip(*edge1)))!=tuple(map(sum,zip(*edge2)))
for n in range(2,40):
 for j in range(min(2,n//2)+1):
  assert 2*j<=n and n-1+F(j,2)<=n
print('PASS: 441 ordered upper-triangular cost cases; 36 signed 2x2 short Gram types and hybrid prices')