from itertools import permutations,combinations
from collections import Counter
from fractions import Fraction as F
def edges(c):return {tuple(sorted((c[j],c[(j+1)%8]))) for j in range(8)}
base=tuple(range(8));E=edges(base);board=list(combinations(base,4));hist=Counter()
for perm in permutations(range(1,8)):
 c=(0,)+perm
 if c[1]>c[-1]:continue
 K=E|edges(c)
 hit=[x for x in board if set(combinations(x,2))<=K]
 assert all(sum(e in E for e in combinations(x,2))==3 for x in hit)
 hist[len(hit)]+=1
assert hist=={0:2336,1:176,2:8} and sum(hist.values())==2520
for t in (0,2,4):
 assert (5+t//2)==20-(30-t)//2
 for k in range(3):
  for twice,required in [((-1,1),(-1,) if k==0 else (1,)),((-2,0,2),(2,) if k==2 else (0,))]:
   assert tuple(y for y in twice if y-k in (0,-1))==required
  assert (0-k in(0,-1))==(k!=2)
for i in (16,18):assert 4*i-50<30
assert 4*20-50==30
print('PASS: all 2520 oriented-label cycle pairs modulo reversal; Q counts 0/1/2 = 2336/176/8; all boundary labels')