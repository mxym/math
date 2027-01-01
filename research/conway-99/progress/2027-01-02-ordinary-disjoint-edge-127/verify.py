from itertools import product,combinations
from collections import Counter
from math import comb
# Cells (++ , -- , +- , -+); a 2 in either cell forces its complementary 2.
cc=[q for q in product(range(3),repeat=4)if (q[0]==2)==(q[1]==2)and(q[2]==2)==(q[3]==2)]
dot=lambda q:q[0]+q[1]-q[2]-q[3]
s=[q for q in cc if q[0] and q[1] and dot(q)==0 and max(q[:2])<2]
assert s==[(1,1,1,1)]
neg=[q for q in cc if q[0] and q[1]and dot(q)<0]
assert neg==[(1,1,2,2)]
assert ((-5)*(-1)+9+9-27)==-4
tab=[]
for x in product([-2,0,1,2,3,4,16],repeat=4):
 if sum(x)!=-4:continue
 minus=[(i//2,i%2)for i,v in enumerate(x)if v==-2]
 if len({a for a,b in minus})!=len(minus)or len({b for a,b in minus})!=len(minus):continue
 tab.append(x)
assert set(tab)=={(-2,0,0,-2),(0,-2,-2,0)}
# Choose which endpoint of each matched near pair supplies the first recovered sum.
assert len(set(product((0,1),repeat=2)))==4
assert 16>2*4 and 14>2*4
rows=[43,86,89,101,149,172,178,202]
E={(i,j)for i in range(8)for j,v in enumerate(rows)if v>>i&1}
assert len(E)==32
rd=Counter((i,j) for i,j in E for p,q in E if i!=p and j!=q and (i,q)not in E and(p,j)not in E)
assert Counter(rd.values())=={9:16,10:16} and sum(rd.values())//2==152
D=73;q,r=divmod(32*D,693);C=693*comb(q,2)+r*q
assert C==2850 and C-comb(D,2)==222 and 4*(C-comb(D,2))==888
print('PASS: four signed cells; two matched negative cross shapes; at most four doubled labels; 152 induced pairs per ordinary; 2850 / 222 / 888.')
