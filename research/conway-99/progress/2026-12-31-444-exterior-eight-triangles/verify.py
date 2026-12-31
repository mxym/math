from itertools import combinations,permutations,product
from math import comb
from fractions import Fraction as F
if not __debug__:raise RuntimeError("run without -O")
def shore(u):
 for a,b,c,d,e in product(range(9),range(u+1),range(u+1),range(9),range(2)):
  ns=[a,b,c,d,e]
  if sum(ns)==u and sum(i*n for i,n in enumerate(ns,1))==60 and sum(comb(i,2)*n for i,n in enumerate(ns,1))==40:yield tuple(ns)
# 2*n1+2*n4+6*n5<=8 by the defect computation. Thus enumerated intervals include every possible population.
t=[list(shore(u)) for u in (27,28)]
assert [max(a+2*d for a,b,c,d,e in T)for T in t]==[2,6]
assert 2*35+2+6<80
assert 2*8*15-4*24*6+6*55==-6
for j0,j1,j2,j3 in product(range(-8,9,2),repeat=4):
 v=(j0,j1,j2,j3)
 if sum(v) or sum(abs(x)==8 for x in v)<3:continue
 assert sorted(v)==[-8,-8,8,8]
def beta(s,n):
 a,b=divmod(s,n);return n*comb(a,2)+a*b
for n,w in ((18,83),(19,102)):
 score=F(3,2)*(F(576*n*n,8)-576*n)+10*beta(24*n,55)
 need=(score-168*comb(n,2))/104
 assert -(-need.numerator//need.denominator)==w and w>n*n//4
print("coherent shores",t,"K5 impossible; 18/19 require 83/102 eight-edges and a triangle")
E=list(combinations(range(7),2));I={p:i for i,p in enumerate(E)}
P=[a+b for a in permutations(range(4))for b in permutations(range(4,7))]
seen=set();boards=[]
for e in combinations(range(21),9):
 mask=sum(1<<j for j in e)
 if mask in seen:continue
 A=[0]*7
 for i in e:
  x,y=E[i];A[x]|=1<<y;A[y]|=1<<x
 if [r.bit_count()for r in A]!=[3]*4+[2]*3:continue
 if any((A[x]&A[y]).bit_count()>2-((A[x]>>y)&1) for x,y in E):continue
 seen.update(sum(1<<I[tuple(sorted((p[E[j][0]],p[E[j][1]])))]for j in e)for p in P)
 boards.append(tuple(A))
assert len(boards)==7 and sum(all(m&15 for m in a[:4]) for a in boards)==6
print("negative tetrahedron: seven residual graphs up to labelled degree-preserving permutations; six have a neighbor of degree 3 at each marked point")
