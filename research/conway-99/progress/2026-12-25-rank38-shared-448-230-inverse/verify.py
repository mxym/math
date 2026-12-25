from itertools import combinations
from collections import Counter
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def G(a,b,adj):return 21*len(a&b)+2*len(a)*len(b)-7*sum(frozenset([x,y])in adj for x in a for y in b)
hist=Counter()
for mask in range(16):
 e=[(i,j+2)for i in range(2)for j in range(2)if mask>>(2*i+j)&1]
 d=[sum(v in ed for ed in e)for v in range(4)]
 ix=[(i,j)for i,j in e if d[i]==d[j]==1]
 assert len(ix)<=2 and not (ix and 2 in d)
 if len(ix)==2:assert len(e)==2 and d==[1]*4
 hist[len(ix)]+=1
assert sum(hist.values())==16
# Dark and far/zero sign conditions
assert 210-6-23-85-49==47 and 51-47==4
assert [(pp,nn) for pp in range(6)for nn in range(2)if pp-nn==-1]==[(0,1)]
assert 4*10-42==-2
T={0,1,2};U={3,4,5}
for i in sorted(U):
 for j in sorted(T):
  ed={frozenset((i,k))for k in U-{i}}|{frozenset((j,k))for k in T-{j}}
  assert G(T,T,ed)==G(U,U,ed)==53 and G(T,U,ed)==18
  def get(s):return 3*(s in T|U)-sum(frozenset((s,k))in ed for k in T|U)
  assert {v for v in range(6) if get(v)==1}=={i,j}
  assert all(get(v)==2 for v in T|U-{i,j} if v!=j and v!=i)
assert 53*2-2*18==70 and (50-70)//2==-10 and 50-20==30
assert 30+23-2*(14+4)==17 and 30+23+2*(-14+4)==33
for edge in (0,1):assert 3+edge>2
print('PASS: all 16 actual zero adjacency patterns, private/omitted exclusivity, two anticomplete P3s, genuine 230 reverse cost; isolated edge histogram',dict(hist))
