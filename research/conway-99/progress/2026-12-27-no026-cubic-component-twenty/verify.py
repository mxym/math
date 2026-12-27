from itertools import combinations
from collections import Counter, defaultdict, deque
I=range(5); V=set(map(frozenset,combinations(I,2))) | set(map(frozenset,combinations(I,3)))
nbr=lambda S:{T for T in V if len(T^S)==1}
assert len(V)==20 and all(len(nbr(S))==3 for S in V)
for S in V:
 paths=Counter(Z for A in nbr(S) for B in nbr(A)-{S} for Z in nbr(B)-{A})
 assert len(paths)==6 and set(paths.values())=={2}
 seen={S};fr={S};lev=[]
 while fr:
  lev.append(len(fr));fr=set.union(*(nbr(T) for T in fr))-seen;seen |=fr
 assert lev==[1,3,6,6,3,1]
for m in range(6):
 vals={len(S&set(range(m))) for S in V}
 assert min(vals)==max(0,m-3) and max(vals)==min(3,m)
out=[]
for n4 in (0,1):
 for n5 in (0,1):
  n2=10-6*n4-10*n5;n1=35-2*n2-4*n4-5*n5
  if n2>=0:out.append((n4,n5,n2,n1,n1+n5))
assert sorted(out)==[(0,0,10,15,15),(0,1,0,30,31),(1,0,4,23,23)]
print('PASS oriented five directions: 20 states; both bipartitions 10; radius histogram 1,3,6,6,3,1. Shore counts',sorted(out))

from fractions import Fraction as Q
for ds,delta in [([-182]*3+[70]*2,Q(4,31)),([-182]*4+[322],Q(872,31))]:
 proj=(sum(x*x for x in ds)+Q(sum(ds)**2,31))/(9*14*36)
 assert proj-Q(226,9)==delta
 print('PASS flat component ruled out by exact orthogonal projection margin',delta)
