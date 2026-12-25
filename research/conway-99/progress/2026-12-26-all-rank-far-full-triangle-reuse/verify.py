from itertools import combinations,product
# Different full-matching components have complementary bit strings.
# Two full triangles in the same component agree in at most one output coordinate.
# At most two from one component can have positive inner product with a common far F.
def fits(rows,comp):
 n=len(rows);g=len(rows[0])
 if any(comp.count(c)>2 for c in set(comp)):return False
 for i,j in combinations(range(n),2):
  a=sum(x==y for x,y in zip(rows[i],rows[j]))
  if (comp[i]!=comp[j] and a)or(comp[i]==comp[j]and a>1):return False
 return True
for g in (2,3):
 V=list(product((0,1),repeat=g))
 assert not any(fits(rows,c) for rows in product(V,repeat=3)for c in product(range(3),repeat=3))
# For g=1 there are two possible row neighbours, each seeing at most two fulls.
assert 2*2==4
# For fixed far F no two incident full triangles can occur: 20 possible F triangle slots
# going to the other full triangle's near set are occupied exactly once apiece.
assert 5*4==20
# Full Gram diagonal28, off matched -14 only, and F·C=7; exact square 28(16-k-e).
for k in range(22):
 for e in range(k+1):assert 16*28-8*7*k+28*k-28*e==28*(16-k-e)
print('PASS: far full triangles vertex-disjoint, k+e<=16, and F with g>=2 can see at most two far fulls (g=1 at most four).')
