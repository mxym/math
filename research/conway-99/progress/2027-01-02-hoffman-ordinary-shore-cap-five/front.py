from itertools import combinations,permutations,product
from functools import lru_cache
D=[53,77,83,106,154,166,169,212]
K=[(1<<i)|(1<<j)for i,j in combinations(range(8),2)if (D[i]&D[j]).bit_count()==1]
def bits(m):return (j for j in range(m.bit_length())if m>>j&1)
def push(m,s):return sum(1<<s[j]for j in bits(m))
P=[sum(1<<h for h,x in enumerate(K)if x>>j&1)for j in range(8)]
N=[sum(1<<j for j,x in enumerate(D)if x>>i&1)for i in range(8)]
AUT=[p for p in permutations(range(8))if set(push(k,p) for k in N)==set(N)]
def rep(m):return len({push(m,p)for p in AUT}),min(push(m,p)for p in AUT)
SIZES={i:[sum(1<<j for j in c)for c in combinations(range(8),i)]for i in (3,4,5)}
def triples(M,bc):
 # (size0,size1,size2); the first two are adjacent; unselected side of the forest
 size=[d.bit_count()+2 for d in bc]
 i,j=bits(M);m=P[i];n=P[j];R=255^(m&n);T=255^(m|n); # at least one blindex or two respectively
 for a,b,c in product(*(SIZES[x]for x in size)):
  if a|b|c!=R or (a&b)|(b&c)|(c&a)!=T or a&b&c:continue
  if (a&b).bit_count()>1 or (a&c).bit_count()>2 or (b&c).bit_count()>2:continue
  if any(((X&m).bit_count()+(X&n).bit_count())>D.bit_count()-(r<2)for r,(X,D) in enumerate(zip((a,b,c),bc))):continue
  yield (a,b,c)
def domains():
 T=[]
 # each of 3 lone blind N(B) masks; 0,1,2 out followed by 8 selected blind.
 for ee,es in enumerate([[(0,1),(1,3),(0,4),(2,5),(2,6)],[(0,1),(0,3),(0,4),(2,5),(2,6)],[(0,1),(0,3),(2,4),(2,5),(2,6)]]):
  B=[sum(1<<v for v in range(11) if (u,v)in es or (v,u)in es)for u in range(11)]
  for i,j in combinations(range(8),2):
   m=1<<i|1<<j
   if rep(m)[1]!=m: continue
   ps=[p for p in AUT if push(m,p)==m];hs=[tuple(K.index(push(k,p))for k in K)for p in ps]
   TS=[]
   for v in triples(m,B[:3]):
    can=min(tuple(push(z,h)for z in ((v[st],v[1-st],v[2])))for h in hs for st in ([0,1]if ee==0 else [0]))
    if v==can:TS.append(v)
   T.extend((ee,m,B,v)for v in TS)
 return T
if __name__=='__main__':
 from collections import Counter
 T=domains();print(len(T),Counter(q[0]for q in T),list(Counter((q[0],q[1])for q in T).items()),flush=True)
