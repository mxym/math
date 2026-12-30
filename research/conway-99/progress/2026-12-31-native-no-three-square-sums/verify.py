from itertools import permutations,product,combinations
from collections import Counter
Q={0:31,**{1<<i|16<<j:3 for i in range(4)for j in range(4)},**{i:3 for i in (85,90,165,170)},**{i:1 for i in (53,83,92,106,154,166,169,197)}}
def dihedral():
 return [(a,(a+s)%4,(a+s*2)%4,(a+s*3)%4) for a in range(4)for s in (1,-1)]
def shuffle(m,p):
 return sum(1<<p[i]for i in range(8)if m>>i&1)
R=set()
for a,b,c in product(dihedral(),dihedral(),(0,1)):
 p=[x+4*c for x in a]+[x+4*(1-c)for x in b]
 R.add(tuple(sorted((shuffle(m,p),k)for m,k in Q.items())))
assert len(R)==4
for r in R:
 q=dict(r)
 assert sum(q.values())==99 and all((m&15).bit_count()==(m>>4).bit_count()<=2 for m in q)
 for i in range(4):
  for j in range(4):
   assert q[(1<<i)|(16<<j)]==3
  e=(1<<i)|(1<<((i+1)%4));u=[m>>4 for m in q for _ in range(q[m])if m&15==e]
  v=[m>>4 for m in q for _ in range(q[m])if m&15==15^e]
  assert len(u)==len(v)==1 and u==v and u[0]in(5,10)
for a,b in product((5,10),repeat=2):
 for r in R:
  assert sum(v for m,v in r if (m&15).bit_count()==1 and not(m&(a|(16*b))))==12
assert 2*(16-4*2)==16>12
print('PASS all four labeled pair-population tables, 16 complement-edge tests, 16 disjoint-label pools of size 12; 16 required.')
