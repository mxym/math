from itertools import combinations
# Edges (0,1) (2,3); the first field has signs +,-,+,-, the other +,-,-,+.
s=(1,-1,1,-1);t=(1,-1,-1,1)
xy=[(a,b)for a in (0,1)for b in (2,3)]
side=lambda e:0 if s[e[0]]*s[e[1]]==-1 else 1
for u,v in combinations(xy,2):
 both=set(u)&set(v)
 if side(u)==side(v):assert not both
 else:
  assert len(both)==1
  assert set(u)^set(v)in ({0,1},{2,3})
for u in xy:assert (s[u[0]]*s[u[1]],t[u[0]]*t[u[1]])in ((1,-1),(-1,1))
assert (8316-32*259,6*28,6*28+112)==(28,168,280)
assert 45132-12*168==43116 and 36248-12*280==32888
print('PASS four cross nonedges, six pair-of-nonedges checks, 168/280 deficient and mixed numerical floors')
