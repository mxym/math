"""Checks of capacity arithmetic and a literal uniform grid."""
from itertools import product
from collections import Counter
from functools import reduce
from operator import xor
slots=[]
for a,b,c,d in product(range(5),repeat=4):
    if a+c>4 or b+d>4:continue
    if abs(a-b+2*c-2*d)==3:slots.append((a,b,c,d))
assert {a+b for a,b,c,d in slots}=={1,3,5}
print('physical capacities',sorted(Counter(a+b for a,b,c,d in slots).items()))
K=range(64)
N=(0,1,2,3)
U=[x^d for x in (0,4,8,14)for d in (0,1)]
V=[x^d for x in (0,16,32,49)for d in (0,2)]
A=[4*i+16*j+(i*j%4)for i,j in product(range(4),repeat=2) if i!=j]
if reduce(xor,A):A[0]^=reduce(xor,A)
assert not reduce(xor,A) and len(set(A))==12
def cc(U,A):return Counter(u^a for u,a in product(U,A))
C=cc(U,A)
assert all(sum((a>>4)==j for a in A)==3 for j in range(4))
assert all(sum(((a>>2)&3)==j for a in A)==3 for j in range(4))
print('low 1',U,'low 2',V,'test twelve',A)
shapes=Counter()
for t in range(0,64,4):
    vals=tuple(C[t+x]for x in N)
    assert sum(vals)==6 and vals[0]==vals[1] and vals[2]==vals[3]
    assert (vals[0]^vals[2])&1
    shapes[vals]+=1
print('all sixteen cosets',sorted(shapes.items()))
for z in K:
    D=cc(V,[a^z for a in A])
    for t in range(0,64,4):
        assert any((C[t+x]^D[t+x])&1 for x in N)
print('parity failure on all sixteen cosets for each of 64 relative shifts')
