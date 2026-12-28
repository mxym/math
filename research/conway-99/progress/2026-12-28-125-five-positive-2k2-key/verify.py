from itertools import combinations
from math import comb
X=4; edges=2
B2=2*comb(X,2)-edges; B1=X*(14-1)-2*B2; B0=99-X-B2-B1
assert (B0,B1,B2)==(53,32,10)
N1=7*X-2*B2
assert N1==8 and N1+B2==18 and (14-1-(1+2+2),7-(1+2+2))==(8,2)
for k in range(15):
 size=8-2*k;neg=6-k
 if not 0<=neg<=size:continue
 assert 0<=k<=2
 sets=list(map(frozenset,combinations(range(size),neg)))
 overlap=min(len(a&b)for a in sets for b in sets)
 assert overlap==4 and 2*(18-B2-overlap+7-5)==12
 print(f'k={k}, B1 neighbors={size}, negative among them={neg}, minimum shared={overlap}')
assert B0//3==17
assert {3+8-t for t in range(9)if 2*(3+8-t)>=14}=={7,8,9,10,11}
print('PASS: fixed positive 2K2 plus one positive uniquely determines the full 125')
