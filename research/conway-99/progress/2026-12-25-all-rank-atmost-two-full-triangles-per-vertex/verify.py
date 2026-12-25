"""Three full triangles at one point: complete residual three-square test."""
from collections import defaultdict,Counter
from itertools import product
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def squares(q):return tuple(sum(v[i]**2 for v in q)for i in range(3))
V=tuple(v for v in product(range(-2,2),repeat=3)if sum(v)==0)
assert len(V)==10
S=[];by=defaultdict(list)
for z in product(V,repeat=4):
 if tuple(map(sum,zip(*z)))!=(0,0,0):continue
 r,c=add(z[0],z[1]),add(z[0],z[2]); w=squares(z)
 S.append((r,c,w))
 by[r,c].append(w)
assert len(S)==415
count=Counter()
for r,c,w in S:
 for a,b,u in S:
  if a!=neg(r):continue
  for t in by[neg(c),neg(b)]:
   n=add(add(w,u),t)
   if all(x in (6,12)for x in n):count[tuple(sorted(n))]+=1
assert count=={(6,6,6):384,(6,6,12):864,(6,12,12):288}
print('415 labelled single-square triples;',dict(count))
print('PASS: every compatible residual triple needs a six-square field; these are impossible by seven-shore cap/endpoint parity.')
