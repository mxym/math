# Independent check: do not create any extra cross cells or evaluate any old cross-edge eligibility.
import hashlib
from pathlib import Path
from collections import Counter
from itertools import combinations,product
if not __debug__: raise RuntimeError('Run without -O')
source=Path(__file__).with_name('clean_k4_k3_cross_edge.py').read_bytes().decode('utf-8').replace("\r\n","\n")
assert hashlib.sha256(source.encode()).hexdigest()=="b81982ecd6be0e68ebcae25852da49dc1484212c00cdbf3c3b9bb4e41e2ce5bc"
s=source.index('  # Test each possible cross axis individually.')
t=source.index(' return False\ndef check(S):',s)
source=source[:s]+'  audit(tuple(Q))\n'+source[t:]
source=source[:source.index("assert COUNTS==")]
assert 'next(add_extra' not in source
bad=Counter();Qset=set();fail=Counter()
def audit(raw):
 assert len(raw)==51
 Qset.add(raw)
 N=[{j for j in range(51) if row>>j&1} for row in raw]
 for i,j in combinations(range(51),2):
  assert (i in N[j])==(j in N[i])
  assert len(N[i]&N[j]) <= (1 if i in N[j] else 2)
 V=range(4);blocks={frozenset(s):range(4*i,4*i+4) for i,s in enumerate(combinations(V,2))}
 nf=0
 for tri in combinations(V,3):
  A,B,C=[blocks[frozenset(s)] for s in combinations(tri,2)]
  pairs={tuple(sorted((a,b))):2-len(N[a]&N[b]) for X,Y in combinations((A,B,C),2) for a,b in product(X,Y)}
  assert all(not a in N[b] for a,b in pairs)
  assert all(sum(pairs[a,b] for a,b in product(X,Y))==12 for X,Y in combinations((A,B,C),2))
  possible=[t for t in product(A,B,C) if all(pairs[e] for e in combinations(t,2))]
  triples=Counter(e for t in possible for e in combinations(t,2))
  viol=[(v,triples[e]) for e,v in pairs.items() if triples[e]<v]
  if viol:nf+=1;fail.update(viol)
 bad[nf]+=1
 assert nf>0
g={"audit":audit};exec(compile(source,"chart-before-cross.py","exec"),g)
assert g["COUNTS"]=={"validated-51-site-chart":768}
assert bad==Counter({1:384,2:384})
print("NO_CROSS_CHECK",dict(g["cnt"]),len(Qset),dict(bad),"witnesses",sorted(fail.items()))
