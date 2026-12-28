from itertools import product
K=[i for i in range(-4,5)if i not in (-3,3,1)]
mat=[(a,b,c,d)for a,b,c,d in product(K,repeat=4)if a+b==c+d==a+c==b+d==-1]
assert set(mat)=={(0,-1,-1,0),(-1,0,0,-1)}
assert [20-7*(2+k)for k in (0,1,2)]==[6,-1,-8]
assert [42+32-2*k-56 for k in (0,-1)]==[18,20]
assert 42+24+2*7*(-2)==38==18+20
from math import comb
assert 32-42//2==11>3*2+4
assert all(len({(i,j) for i in range(2) for j in range(2) if i==r or j==c})==3 for r,c in product(range(2),repeat=2))
bounds=tuple(comb(m,2)-(max(0,36-8*(9-m))+1)//2 for m in range(10))
assert bounds==(0,0,1,3,6,8,9,11,14,18)
print('four cross products; complementary 018/020 norms and orthogonality; matching at 018 and ten marked-pair caps',bounds,'PASS')
