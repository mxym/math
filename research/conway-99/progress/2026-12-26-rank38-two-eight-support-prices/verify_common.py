from itertools import combinations as C,permutations as P
from collections import Counter
R=[53,77,83,106,154,166,169,212];A=[r<<8 for r in R]+[sum((r>>i&1)<<j for j,r in enumerate(R))for i in range(8)]
def good(x):return sorted(sum(bool(A[i]>>j&1)for j in x)for i in x)==[1,1,2]
sets=[v for v in C(range(16),3)if good(v)];bits=lambda z:sum(1<<x for x in z)
c=Counter();pairs=[]
for U in sets:
 for V in sets:
  if set(U)&set(V)or any(A[i]&bits(V)for i in U):continue
  c[sum(i<8 for i in U),sum(i<8 for i in V)]+=1;pairs.append((U,V))
print('one',c,len(pairs)); assert len(pairs)==464
groups={}
for U,V in pairs:
 cells=[tuple(i for i in X if i//8==w)for X in (U,V)for w in (0,1)]
 for cc in __import__('itertools').product(*[P(k)for k in cells]):
  Z=sum(cc,());groups.setdefault(tuple(map(len,cells)),[]).append(Z)
cnt=Counter();exs={}
for U,V in pairs:
 u=tuple(i for i in U if i<8)+tuple(i for i in U if i>=8);v=tuple(i for i in V if i>=8)+tuple(i for i in V if i<8);Z=u+v
 shap=(sum(i<8 for i in U),sum(i>=8 for i in U),sum(i>=8 for i in V),sum(i<8 for i in V))
 for W in groups.get(shap,[]):
  if any((A[Z[i]]>>Z[j]&1)!=(A[W[i]]>>W[j]&1)for i,j in C(range(6),2)):continue
  if any((A[Z[i]]&A[Z[j]]).bit_count()+(A[W[i]]&A[W[j]]).bit_count()-(A[Z[i]]&A[Z[j]]&bits(Z)).bit_count()>2-(A[Z[i]]>>Z[j]&1)for i,j in C(range(6),2)):continue
  cnt[shap]+=1;exs[shap]=Z,W
print('glued',cnt,exs); assert not cnt
