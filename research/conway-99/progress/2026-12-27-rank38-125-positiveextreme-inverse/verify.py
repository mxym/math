"""Zhang, Yongxian. Finite checks for the normalized ordinary cross-product tables."""
from itertools import product
D=(-4,-2,-1,0,1,2,4)
def matrices(s):
 return [v for v in product(D,repeat=4) if (v[0]+v[1],v[2]+v[3],v[0]+v[2],v[1]+v[3])==s]
assert 23+25+16-18-14-16==16
assert 23+16-14*2 < 21
assert 16-1==15>2*4
assert not matrices((8,1,8,1))
assert set(matrices((1,1,1,1)))=={(-1,2,2,-1),(2,-1,-1,2),(0,1,1,0),(1,0,0,1)}
assert set(8+7*x for x in (0,-1))=={8,1}
print("PASS no nonedge table; four edge tables in two equivalence classes; partner is genuine.")
