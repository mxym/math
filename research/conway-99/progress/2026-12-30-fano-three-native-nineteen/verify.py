from itertools import product,combinations
from collections import Counter
def subs(xs,n):return list(map(frozenset,combinations(xs,n)))
banks=subs(range(3),2)
assert all(len(a&b)==1 for a,b in combinations(banks,2)) and not set.intersection(*(set(a) for a in banks))
# Independently enumerate signed bank choices after naming the 3 disjoint cubes.
good=[]
patterns=list(product((0,1),repeat=3))
for ks in combinations(patterns,3):
 ds=[frozenset(i for i in range(3) if a[i]!=b[i]) for a,b in combinations(ks,2)]
 if sorted(ds,key=sorted)==sorted(banks,key=sorted): good.append(ks)
assert len(good)==8
verts=range(8);nbr=lambda a,b:(a^b).bit_count()==1
left=[i for i in verts if i.bit_count()%2==0];right=list(set(verts)-set(left))
assert all(sum(nbr(i,k) and nbr(j,k) for k in verts)==2 for side in (left,right) for i,j in combinations(side,2))
flags=[]
for i in left:
 for j in right:
  inside=sum(nbr(i,k) and nbr(j,k) for k in verts)
  flags.append((1 if nbr(i,j) else 2)-inside)
assert Counter(flags)=={1:12,2:4}
two=sum(flags);one=8*(14-3)-2*two;zero=99-one-two;extras=zero-3*8
assert (two,one,zero,extras)==(20,48,31,7)
triples=subs(range(extras),3)
rem=Counter(extras-len(a|b) for a,b in combinations(triples,2) if len(a&b)==5-4)
assert rem=={2:315} and max(rem)<4
print('PASS',len(good),'bank triples;',len(flags),'cross pairs;',one,two,zero,'single/double/zero;',sum(rem.values()),'labeled pairs of extras, capacity',max(rem),'< 4')
