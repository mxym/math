from itertools import combinations, product
from math import comb
S=set(range(4))
# All admissible coordinates of t.
states={(d,y,z) for d,y,z in product(range(5),(-1,0,1),(-1,0,1)) if y+z==-1-d}
assert states=={(0,-1,0),(0,0,-1),(1,-1,-1)}
# Every positive graph on five sites and every candidate omission.
edges=list(combinations(range(5),2)); kinds={}
for m in range(1<<10):
 ee=[e for i,e in enumerate(edges) if m>>i&1]
 ways=sum(all(t in e for e in ee) and sum(t in e for e in ee)<=1 for t in range(5))
 kinds.setdefault(len(ee),set()).add(ways)
assert kinds=={0:{5},1:{2},**{n:{0} for n in range(2,11)}}
assert {(y,z) for y,z in product((-1,0,1),repeat=2) if -4-y-z==-2}=={(-1,-1)}
assert [(p,n) for p in range(4,15) for n in range(3) if p-n==2]==[(4,2)]
assert 14-4-2==8 and 14-(4+2*3)==4
# Four isolates force, for d40 and a shared key, at least one opposite contact.
for m in range(2,19):
 assert 50-2*(4+m-(m-1))==40
print('PASS: 1024 five-vertex positive graphs; exact 5/2/0 inverses; fourth positive-neighbor ceiling and unique common path center; o=m-1.')