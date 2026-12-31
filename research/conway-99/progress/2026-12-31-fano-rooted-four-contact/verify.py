"""Small finite arithmetic for physical contacts through one root."""
from math import comb
from itertools import combinations
if not __debug__:raise RuntimeError('assertions required')
def det(A):
    n=len(A)
    if n==0:return 1
    return sum((-1)**j*v*det([r[:j]+r[j+1:]for r in A[1:]]) for j,v in enumerate(A[0]))
H=[[14 if i==j else 2 if i//3==j//3 else 4 for j in range(6)]for i in range(6)]
assert det(H)==12**4*30*6 and det(H)%7==3
assert 3 not in {v*v%7 for v in range(7)}
for n in (5,6):
    pairs=list(combinations(range(n),2))
    ct=0
    for a in range(1<<len(pairs)):
        if any(len({(a>>pairs.index(p))&1 for p in combinations(t,2)})==1 for t in combinations(range(n),3)):continue
        assert n==5 and a.bit_count()==5
        assert all(sum((a>>i)&1 for i,p in enumerate(pairs)if j in p)==2 for j in range(n))
        ct+=1
    assert ct==(12 if n==5 else 0)
# Seven vertices, eleven or more edges and no triangle: use a maximum-degree vertex.
# Enumerate only edges from its neighbors to the remaining vertices and among the latter.
def large():
    n=7;hit=0
    for d in range(4,7):
        L=list(combinations(range(1,n),2));L=[(i,j)for i,j in L if j>d]
        for m in range(11-d,len(L)+1):
            for E in combinations(L,m):
                g=[0]*n
                for i,j in [(0,k)for k in range(1,d+1)]+list(E):
                    g[i]|=1<<j;g[j]|=1<<i
                if max(x.bit_count()for x in g)>d:continue
                if any(g[i]&g[j]for i,j in E):continue
                hit+=1
                assert max((g[i]&g[j]).bit_count()for i,j in combinations(range(n),2))>=4
    return hit
assert 2*4-comb(4,2)==2
assert all(7*z<=10*n for n,z in enumerate([0,0,1,2,4,6,8,10]))
print('PASS: five-cycle edge equality; K3,3 determinant 3 mod 7; dense seven-label graphs checked:',large())
