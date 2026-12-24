from itertools import product
from fractions import Fraction as Q
from math import comb

def corner(a,b,c,P): return Q(34-a-b+P*c,4)
def ok(a,b,x):
    if a==b==6: return abs(x) in {1,2,4}
    if a==b==2: return abs(x)<=8 and abs(x)!=7
    return abs(x)!=6 # only needs this exact impossibility
survive=[]
for a,b,c in product((2,6),repeat=3):
    if not a<=b<=c: continue
    for P in [-1,1]:
        if all(ok(i,j,corner(i,j,k,P)) for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]):
            survive.append((a,b,c,P))
assert survive==[(2,2,2,1),(6,6,6,-1)]
for a,t,s in [(14,4,-6),(18,10,2)]:
    f=((1,1,-1),(1,-1,1),(-1,1,1))
    G=tuple(tuple(a if i==j else t for j in range(3)) for i in range(3))
    assert all(sum(f[x][i]*G[i][j]*f[y][j] for i,j in product(range(3), repeat=2))==(34 if x==y else s) for x,y in product(range(3),repeat=2))
for g,m in product([1,2,3],range(1,32)):
    assert m*g<=m+(g-1)+2*comb(m,2)
print("PASS all eight triangle/sign classes,",survive,"; both exact inverses and supply check")
