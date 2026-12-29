from itertools import combinations,product
# f_u+g_u=z_u=1-r_u at a-positive external u
cases=0
for f,g,F,G in product((-1,0,1),repeat=4):
 r,s=1-f-g,1-F-G
 if not(0<=r<=3 and 0<=s<=3):continue
 assert 30+155-14*(1+r+s)-2*(7*(3+g+G)+4*5)==61+14*(f+F)
 cases+=1
assert 25+22+36-2*(7*4+4)==19
assert 44+25+42-2*7*(3-(-3))==27
assert 27+23-2*(14+2)==18 and 27+23+2*(-14+2)==26
for u in range(32):
 ball=[s for s in range(32)if (u^s).bit_count()>=4]
 for a,b,c in combinations(ball,3):
  if all((i^j).bit_count()>=2 for i,j in combinations([a,b,c],2)):
   assert all((u^t).bit_count()==4 for t in [a,b,c])
for masks in product((3,5,6),repeat=3):
 deg=[sum(x>>i&1 for x in masks)for i in range(3)]
 if max(deg)<=2:assert sorted(masks)==[3,5,6]
print('PASS',cases,'parent sum rules, two costs, 32 literal balls, all triple T allocations')
