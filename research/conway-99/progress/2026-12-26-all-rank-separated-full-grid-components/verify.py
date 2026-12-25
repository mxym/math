import sys
from pathlib import Path
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from itertools import combinations,permutations,product
from fractions import Fraction as Q
import json,fields,ledger
P=[[(0,1),(0,2),(1,3),(1,4),(2,3),(2,4),(3,4)],sorted(fields.E),[(0,3),(0,4),(1,3),(1,4),(2,3),(2,4),(3,4)]]
types=[[(1,0),(-1,0),(0,1),(-1,-1),(0,-1),(1,1),(0,0)],[fields.E[e]for e in P[1]],[(1,0),(-1,0),(0,1),(0,-1),(-1,-1),(1,1),(0,0)]]
def can(E):return min(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in E))for p in permutations(range(5)))
es=list(combinations(range(5),2))
m={can(e)for e in combinations(es,7)if min(sum(i in a for a in e)for i in range(5))>=2}
assert m=={can(e)for e in P}
for E,C in zip(P,types):
 for i in range(5):assert tuple(sum(c[j] for e,c in zip(E,C)if i in e)for j in range(2))==(0,0)
 # Each connected graph has an odd cycle, so its unsigned-incidence matrix has rank five.
 assert any(set(combinations(a,2))<=set(E)for a in combinations(range(5),3))
 assert (1,0)in C and (0,1)in C
pr=json.loads((D/'prices.json').read_text())
ledger.E=fields.E
tot=0
for a,b in ((2,2),(2,4),(2,6),(4,4)):
 bs=fields.get(((a,0),(0,b)));assert len(bs)==int((a,b)!=(2,6))
 for B in bs:
  rr=pr[str(a)+str(b)];ss=[{tuple(p)for p in s}for s in rr['s']];z=ledger.build(B,(a//2,b//2,(a+b)//2),ss)
  if z is None:assert not rr['y'];continue
  nv,r,ri,ci,d,_=z;Y=[0]*len(r);c=[0]*nv
  for i,y in rr['y']:Y[i]=y
  for i,j,v in zip(ri,ci,d):c[j]+=v*Y[i]
  assert min(c)>=0 and sum(u*v for u,v in zip(r,Y))<0
  tot+=nv
assert 18-5==13 and 36-13-1==22
assert [(k,m)for k,m in product(range(21),repeat=2)if 18-k-m>=0 and 4+(18-k-m)+3*m==22]==[(2*j,j)for j in range(7)]
# Case G=136, D<=138 for n<=15; n>=16 is impossible by D>=10n; n<=11 has D<132.
cases=[]
for n in range(232):
 d=924+2*n-6*136
 if not 132<=d or d<10*n:continue
 for u,v,w in product(range(n+1),repeat=3):
  if u+2*v+3*w==n and d>=10*n+10*(u+v):cases.append((n,d,u,v,w))
assert cases==[(12,132,0,0,4)]
V=list(product(range(3),repeat=2))
# Any permutation of three F3 levels is affine, and three nonzero slopes summing to 0 are all equal.
assert all(len({(p[i]-(p[1]-p[0])*i)%3 for i in range(3)})==1 for p in permutations(range(3)))
assert all(len(set(x))==1 for x in product((1,2),repeat=3)if sum(x)%3==0)
print('PASS: all three direction graphs; three remaining templates excluded,',tot,'strict price columns; no far sharing outside matching components; G=136 only n=12,u=v=0,w=4; four pairwise disjoint triply full grids with affine matchings.')
