from itertools import permutations
from collections import Counter
assert 22+38-14==46
assert 2*3**2+21*3-14*2==53
for Hc in (-1,0,1):
 num=46+23+53+2*(-10)-2*(33+7*Hc)-2*6
 assert num==24-14*Hc
assert 26+147-2*35+99-154==48
assert 48+23+2*(-21+4)==37
counts=Counter()
for p in permutations(range(5)):
 if p[4]==4:continue
 A=[set()for _ in range(10)]
 for i,j in [(0,1),(2,3),(5,6),(7,8)]+[(i,5+j)for i,j in enumerate(p)]:
  A[i].add(j);A[j].add(i)
 c={4};last=set()
 while c!=last:
  last=c.copy();c|=set().union(*(A[u]for u in c))
 assert 9 in c;counts[len(c)]+=1
assert counts=={6:32,10:64},counts
assert 4*3+10*2==2*16
print('PASS: fork H=-1; t=3 opposite lone sites miss the fork; physical path types',dict(counts),'and 14-label degrees.')
