from itertools import combinations,product
from collections import Counter
from functools import lru_cache
E=[w for w in range(32)if w.bit_count()%2==0];O=[w for w in range(32)if w.bit_count()%2]
def ms(v):
 if not v:yield ();return
 x=v[0]
 for j in range(1,len(v)):
  for p in ms(v[1:j]+v[j+1:]):yield ((x,v[j]),)+p
M=list(ms(tuple(range(6))));assert len(M)==15
@lru_cache(None)
def allowed(w,opp):
 return tuple(m for m in M if all(all(((w^v)>>a^(w^v)>>b)&1 for v in opp)for a,b in m))
def case(c,d):
 V=c+d;H=[allowed(w,tuple(y for y in V if (w^y).bit_count()%2))for w in V]
 if not all(H):return 'no-omission-matching'
 if any(len(L)!=1 or L[0]!=H[0][0]for L in H):return 'unclassified'
 return 'common-three-blocks'
Z=Counter()
for c in combinations(E,3):
 o=[u for u in O if all((u^v).bit_count()==3 for v in c)]
 for d in combinations(o,3):Z[case(c,d)]+=1
assert Z=={'no-omission-matching':320,'common-three-blocks':960}
assert case((0,3,5),(14,22,25))=='no-omission-matching'
assert case((0,6,9),(19,21,26))=='common-three-blocks'
assert 36*2+24>3*(4+4+(4+8*2))==84
# theta=4: all independent six-subsets of Q4 are mono-parity.
cubes=Counter()
for c in combinations(range(16),6):
 if all((x^y).bit_count()!=1 for x,y in combinations(c,2)):cubes[sum(w.bit_count()%2 for w in c)]+=1
assert cubes=={0:28,6:28}
print('PASS 320 no perfect matching, 960 common-block cases: 96>84; 28+28 mono theta-four 6-subsets.')

from itertools import permutations
def orbit(c,d):
 S=set()
 for perm in permutations(range(6)):
  vv=[sum(((z>>perm[i])&1)<<i for i in range(6))for z in c+d]
  for a in E:
   w=[(v^a)^ (63 if (v^a)>=32 else 0) for v in vv];S.add((tuple(sorted(w[:3])),tuple(sorted(w[3:]))))
 return len(S)
assert orbit((0,3,5),(14,22,25))==320 and orbit((0,6,9),(19,21,26))==960
print('representative orbit sizes 320 and 960')

