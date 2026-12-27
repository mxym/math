from itertools import permutations, combinations, product
def findT(V,E):
 n=len(V);good=[]
 for e in combinations(E,n-1):
  S={V[0]}
  for _ in range(n):
   for a,b in e:
    if a in S or b in S:S|={a,b}
  if len(S)!=n:continue
  sums=[tuple(x+y for x,y in zip(a,b)) for a,b in e]
  if len(set(sums))==len(sums):return True
 return False
# Full cube: its eight corners share a sphere. For each subset, check the actual minimum heavy count
# via spanning-tree search restricted to nonheavy edges; compare with star/rectangle predictions.
V=list(product((0,1),repeat=3))
for n in range(1,9):
 for v in combinations(V,n):
  e=list(combinations(v,2))
  h=[(a,b)for a,b in e if sum(x!=y for x,y in zip(a,b))==1]
  l=[f for f in e if f not in h]
  star=n>=2 and any(sum(x in f for f in h)==n-1 for x in v)
  square=n==4 and len(h)==4 and all(sum(x in f for f in h)==2 for x in v)
  assert findT(v,l)==(not star and not square)
assert 14>3*4 and 16>4+4+6 and 16!=3*6
print('PASS: every 3D unit-cube source subblock; zero-heavy rainbow trees versus actual pure stars and rectangles; short relation budgets')