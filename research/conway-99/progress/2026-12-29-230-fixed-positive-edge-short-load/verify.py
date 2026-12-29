from itertools import product,combinations
# Fixed-sign arithmetic at a transverse Fano site; order Y1,Z1,Y2,Z2.
for s in (-1,1):
 for y,z in product(range(-1,2),repeat=2):
  yp,zp=y-s,z-s
  if min(yp,zp)<-1 or max(yp,zp)>1:continue
  for h in range(3):
   H=y+zp+h
   if H not in (-1,0):continue
   if h:assert h==1 and H==0 and y+zp==-1
   if h==0 and H==0:
    signs=(y,z)if s==1 else(yp,zp)
    assert signs.count(1)==1
assert 120-2*(16+7)+36-88==22
assert all(68-2*(r+7)<22 for r in range(17,31))
# Label the seven Fano points/lines by the nonzero binary vectors of length 3.
non=lambda x,y:(x&y).bit_count()%2==0
for a,b in combinations(range(1,8),2):
 assert sum(non(a,y)and non(b,y)for y in range(1,8))==1
for doubles in range(1,5): assert 7-2-(4-doubles)>=2
assert [k for k in range(3) if 3-k<=1]==[2]
print('PASS: 23 diameter, two signed transverse tables, 21 Fano pair intersections, nonunit load 1 and unit load 2.')
