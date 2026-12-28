"""Four actual agreement sites and the station Gram. Standard library."""
from collections import Counter
from itertools import combinations,product
def dp(e,i,j):return 23 if i==j else 2-7*((min(i,j),max(i,j)) in e)
def sq(e,x):return sum(a*b*dp(e,i,j)for i,a in enumerate(x)for j,b in enumerate(x))
t=Counter();edges=list(product((0,1),(2,3)))
for flags in product(range(2),repeat=4):
 g={p for f,p in zip(flags,edges)if f}
 m=sum((i,j)not in g and (1-i,j)in g and (i,5-j)in g for i,j in edges)
 if m:
  deg=[sum(v in e for e in g)for v in range(4)]
  assert (len(g),m,deg.count(1)) in ((2,2,4),(3,1,2))
  t[len(g),m]+=1
assert t=={(2,2):2,(3,1):4}
for cr in [set(),{(1,3)}]:
 gg={(0,1),(2,3)}|cr
 options=[(p,q)for p,q in edges if all((i,j)not in cr for i,j in [(p,q),(p,5-q),(1-p,q)])]
 if cr:assert len(options)==1
 else:
  assert len(options)==4
  for (p,q),(p1,q1) in combinations(options,2):
   d=[int(i==p)-int(i==q)-int(i==p1)+int(i==q1)for i in range(4)]
   n=sq(gg,d);prod=(80-n)//2
   assert (n,prod)==((56,12)if p==p1 or q==q1 else (112,-16))
assert 80-32==48 and 2*16+2*4<48<64 and 4*(4-2)<12
for k in range(100):
 for s in range(6):assert 5*k+s<=5+5*(k*(k-1)//2+k*s)
print('PASS 16 agreement diagrams, 2 matching/4 path, 1 or 4 rectangle labels, 6 scalar tests, flag budgets')
