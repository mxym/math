from fractions import Fraction as F
from itertools import product
K=[[(F(28,9)if i==j else F(-8,9))for j in range(3)]for i in range(3)]
inv=[[(F(1,4)if i==j else 0)+F(1,6)for j in range(3)]for i in range(3)]
assert all(sum(K[i][k]*inv[k][j]for k in range(3))==int(i==j)for i,j in product(range(3),repeat=2))
for d,want in (((0,0,0),16),((-1,1,0),15)):
 assert 2*(8-sum(x*y*inv[i][j] for i,x in enumerate(d) for j,y in enumerate(d)))==want
assert 23-18+F(36,4)==14 and 9-18+F(36,4)==0
for s in range(3):assert 24-2*(2-s)==20+2*s
assert (12*16+12*15)//20==18
print("PASS: physical mate cross product 9, orthogonal norms 14, per-edge 16/15, fixed negative edge at most 18 pairs.")
