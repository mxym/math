from itertools import combinations,product
# independent finite checks; the dark closure itself is analytic
A=range(3);X=list(product(A,A))
def adj(x,y):return x[0]!=y[0] and x[1]!=y[1]
assert all(sum(adj(x,y) for y in X)==4 for x in X)
assert all(sum(adj(x,z) and adj(y,z) for z in X)==2-adj(x,y) for x,y in combinations(X,2))
assert 9*(14-4)==99-9 and 99*14//6==231
for x,y,z in product(range(3),repeat=3):assert x*y+y*z+z*x>=2*(x+y+z-2)
P=list(combinations(range(6),2));best=0
for m in range(1<<len(P)):
 a=[0]*6
 for k,(i,j) in enumerate(P):
  if (m>>k)&1:a[i]|=1<<j;a[j]|=1<<i
 if any((a[i]&a[j]).bit_count()>2-((a[i]>>j)&1) for i,j in P):continue
 num=sum(bool((a[i]>>j)&1) and not (a[i]&a[j]) for i,j in P);best=max(best,num)
assert best==7
print('PASS dark 9-site pair quotas; all 27 triangle occupancies; all 32768 six-point graphs, eligible edge cap 7')
