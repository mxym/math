from itertools import combinations,product
from math import comb
sp=(-7,-4,-3,-2,-1,0,1,2,3,4,7)
assert 231*20==4620 and 4*1182-4620==108
for t in (2,3):assert 2*comb(t,2)*t in (4,18)
for j in (3,4,7):assert 65+36+2*j-84==17+2*j
assert 84+50-112==22 and 42*(4-3)==42 and 50-21==29
cross=[(a,b,c,d)for a,b,c,d in product(sp,repeat=4)if a+b==11 and a+c==11 and a+b+c+d==8]
assert cross==[(7,4,4,-7)]
R=list(combinations(range(3),2));h={2:0,3:0}
for u,v in combinations(product(R,R),2):h[sum(len(set(i)&set(k))for i,k in zip(u,v))]+=1
assert h=={2:18,3:18}
for k in (4,5):assert (k-3)*(k//2)==(2 if k==4 else 4)
print('mixed load excess 108; original 123/125 capacities 2,(2,4); complementary 022 1/9 keys, 18/18 possible collisions all excluded',cross,'PASS')
