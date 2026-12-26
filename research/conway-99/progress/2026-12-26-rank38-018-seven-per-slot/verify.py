from itertools import combinations,permutations,product
from math import comb
from fractions import Fraction as F
m=8
E={tuple(sorted(v))for v in ((0,2),(0,6),(1,3),(3,6))}
M={(0,1),(2,3),(4,5)}
g=[[18 if i==j else 10 if tuple(sorted((i,j))) in M else 7 if tuple(sorted((i,j))) in E else 8 for i in range(m)] for j in range(m)]
def red(a):
 a=[r[:]for r in a];d=1;j=0
 for k in range(len(a[0])):
  h=next((i for i in range(j,len(a))if a[i][k]%7),None)
  if h is None:continue
  if h!=j:a[j],a[h]=a[h],a[j];d=-d
  p=a[j][k];d=d*p%7
  for i in range(j+1,len(a)):
   v=a[i][k]*pow(p,-1,7)%7;a[i]=[(x-v*y)%7 for x,y in zip(a[i],a[j])]
  j+=1
 return j,d%7
assert red(g)[0]==6
sub=[]
for I in combinations(range(m),6):
 r,d=red([[g[i][j] for j in I] for i in I])
 if r==6:sub.append(d)
assert set(sub) and set(sub)<={1,2,4}
orb=set()
for p in permutations(range(3)):
 for v in product(range(2),repeat=3):
  for T in permutations([6,7]):
   perm=sum(([(2*k)^b,(2*k+1)^b] for k,b in zip(p,v)),[])+list(T)
   orb.add(tuple(sorted(tuple(sorted((perm[i],perm[j])))for i,j in E)))
print('matching-fixed orbit size',len(orb))
assert len(orb)==24
assert 4*len(M)-2*len(E)==(8*5+13)*8-3*8*8-6*5*6-48==4
edges=set(combinations(range(4),2))
matchings=[set(p) for p in combinations(edges,2) if len(set.union(*(set(e) for e in p)))==4]
assert len(matchings)==3
for U,V,W in permutations(matchings):
 assert U|V|W==edges
 for si in combinations(edges,2):
  S=set(si)
  if S&U or S&V:continue
  assert S==W and len((edges-S)&(edges-W))==4
print('PASS: all three distinct QQ 4-cycles; the final chart forces a repeated matched cycle')
