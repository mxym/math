"""Zhang, Yongxian. Exact finite constants, endpoint sign patterns, and extremal star incidence."""
from itertools import product,combinations
for c in (61,63):
 ok=[(r,s) for r,s in product(range(16,27,2),repeat=2) if 2*(r+s)-c-5>=36]
 assert ok==[(26,26)]
 assert (99-c)+23-14==108-c
 assert [i for i in range(14,27,2) if 108-c-i>=23]==list(range(14,25 if c==61 else 23,2))
 for W in (-1,1):
  fg=0 if W==-1 else -1
  for H,k in ((0,-W),(-W,0)):
   assert fg-k==-1-fg+H and fg-k in (0,-1)
for c in (61,63):
 d=99-c; assert (d+29)-55-2-4*2==(2 if c==61 else 0)
 for e in range(5):
  if e:
   assert (e*(e-1)<=2 if c==61 else e*(e-1)==0)==(e<=(2 if c==61 else 1))
pairs=list(combinations(range(4),2));match=[]
for mask in range(1<<6):
 edges=[ab for j,ab in enumerate(pairs) if mask>>j&1]
 if all(sum(i in ab for ab in edges)<=1 for i in range(4)):match.append(len(edges))
assert [match.count(j) for j in range(3)]==[1,6,3]
assert 36+36-56<22 and 36+50-56==30
print('opposite-root 61/63 short pairs, near charges, five-star slacks and 10 matchings PASS')