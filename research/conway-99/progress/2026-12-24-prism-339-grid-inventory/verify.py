"""Independent elementary census for the prism receipt. Python 3, standard library."""
from itertools import combinations,product
from collections import Counter
K=range(3);typ=[0,1,2,4,3,5,6,7]
for m,rows in [(3,4),(4,2)]:
 out=[]
 for v in product(*(range(2 if t==7 else rows+1)for t in typ[1:])):
  h=dict(zip(typ[1:],v))
  if any(sum(x for t,x in h.items()if t&(1<<i))!=rows for i in K):continue
  if any(sum(x for t,x in h.items()if t&(1<<i)and t&(1<<j))!=2 for i,j in combinations(K,2)):continue
  out.append(v)
 print(m,'prisms, nonempty residual types',out)
 if m==3:assert set(out)=={(0,0,0,2,2,2,0),(1,1,1,1,1,1,1)}
 else:assert not out
# In triple-site case double-neighbor degrees and single complements.
for E in combinations(list(combinations(K,2)),2):
 deg=[sum(i in e for e in E)for i in K];assert sorted(deg)==[1,1,2]
def edge(a,b):return tuple(sorted([a,b]))
edges={edge(i,'v')for i in 'abc'}
for t in ['ab','ac','bc']:
 edges.update(edge(i,t)for i in t)
edges.update(edge(i,j)for i,j in [('ab','ac'),('ab','bc'),('ac','s_b'),('bc','s_a'),('a','s_a'),('b','s_b'),('v','s_a'),('v','s_b')])
def degrees(es):return Counter(i for e in es for i in e)
X=degrees(edges)
assert len(edges)==17 and [4-X[i]for i in ['c','s_a','bc','v']]==[1,1,0,-1]
assert all(edge(i,j)in edges for i in ['c','s_a']for j in ['bc','v'])
assert degrees(edges|{edge('s_a','s_b')})['v']==5
# Rook grid has precisely six prisms, each recovered by its triangular-face pair and tips.
V=list(product(K,K));adj=lambda x,y:x!=y and(x[0]==y[0]or x[1]==y[1])
C=[]
for s in combinations(V,6):
 if all(sum(adj(x,y)for y in s)==3 for x in s):
  tips=[v for v in V if v not in s and sum(adj(v,y)for y in s)==2]
  assert len(tips)==3 and all(adj(a,b)for a,b in combinations(tips,2));C.append(s)
print('grid prisms',len(C),'independent triples',sum(not any(adj(a,b)for a,b in combinations(s,2))for s in combinations(V,3)))
assert len(C)==6
x=39+7*(3*2-10)
assert x==11 and x-3==8<6+3*2
print('all elementary local counts PASS')