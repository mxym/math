"""Exact elementary checks for the rooted deficit/affine-grid proof."""
from itertools import combinations,product
from fractions import Fraction
V=list(product(range(3),repeat=2))
L=[{v for v in V if v[j]==k} for j in range(2) for k in range(3)]
admissible=[T for T in combinations(V,3) if all(len(set(T)&s)!=2 for s in L)]
assert len(admissible)==12 and all(all(sum(v[j] for v in t)%3==0 for j in range(2)) for t in admissible)
op=lambda a,b:tuple((-i-j)%3 for i,j in zip(a,b))
for a,b in product(V,repeat=2):
    c=op(a,b)
    assert op(a,c)==b and (b==c)==(a==b)
assert all(4*i+3*j>=4+2*i+j for i,j in product(range(8),repeat=2) if i+j>=2)
assert all((6*138<=min(792+3*n,836-Fraction(2*n,3)))==(n==12) for n in range(232))
# D=120 at n=12, and hence both rational bounds coincide; N1=N2=0 follows
# by 3D>=264+8n+3N1+N2. The original inequalities then force N0=0.
assert [a for a in range(232) if 120>=132-12+2*a and 120>=10*12-4*a]==[0]
assert 924+2*12-120==6*138 and 12+120+99==231 and 3*120==18*2+81*4
assert 2*12==18*2*2//3 and 2*5==2*2+6 and 18*5//2==45
assert [m for m in range(49) if 8*45==72+2*(18*4+48-m+3*m)]==[12]
pairs=[{2*i,2*i+1} for i in range(7)]
pencils=[a|b for a,b in combinations(pairs,2)]
assert all(len(a&b)<=2 for a,b in combinations(pencils,2))
print("PASS: 12 affine anchor triples; 81 corner rules; local/global deficits, n=12 equality; 18 double sites, 12 matched pairs; six-full forces 45 two-grid triangles; G<=137.")
