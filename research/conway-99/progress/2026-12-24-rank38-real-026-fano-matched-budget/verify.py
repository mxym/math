import itertools
from fractions import Fraction as F
from math import gcd,comb,ceil
N=[[((p&n).bit_count()&1) for n in range(1,8)] for p in range(1,8)]
def orbits():
 fs=[]
 for t in itertools.permutations(range(1,8),3):
  pi=[0]+[t[0]*(i&1>0)^t[1]*(i&2>0)^t[2]*(i&4>0) for i in range(1,8)]
  if len(set(pi))!=8:continue
  ni=[0]+[next(j for j in range(1,8) if all(N[pi[k]-1][j-1]==N[k-1][i-1] for k in range(1,8))) for i in range(1,8)]
  fs.append((pi,ni))
 seen=set();out=[]
 for p in itertools.combinations(range(1,8),3):
  for n in itertools.combinations(range(1,8),4):
   if (p,n) in seen:continue
   orb={(tuple(sorted(pi[k] for k in p)),tuple(sorted(ni[k] for k in n))) for pi,ni in fs}
   seen |=orb
   out.append((tuple(x-1 for x in p),tuple(x-1 for x in n),sum(N[x-1][y-1] for x in p for y in n),len(orb)))
 assert len(seen)==1225
 return out

from collections import Counter
def hist(a,b):
 h=Counter(sum(N[i][j] and N[k][j] for j in b) for i,k in itertools.combinations(a,2))
 h+=Counter(sum(N[i][j] and N[i][k] for i in a) for j,k in itertools.combinations(b,2))
 return tuple(h[i] for i in range(3))
def complement(a):return tuple(sorted(set(range(7))-set(a)))
T=Counter()
for a,b,e,m in orbits():
 if e<6:continue
 c,d=hist(a,b),hist(complement(a),complement(b))
 assert sum(c)==sum(d)==9
 T[(e,tuple(sorted([c,d])))]+=m
 for p in (c,d):assert 4*(12-e)+p[1]+2*p[2]>=27
expected={(6,((3,6,0),(3,6,0))):252,(6,((4,3,2),(4,5,0))):168,
          (7,((1,6,2),(1,8,0))):168,(7,((2,5,2),(2,5,2))):168,
          (8,((0,5,4),(0,7,2))):168,(8,((1,4,4),(1,4,4))):189,
          (9,((0,3,6),(0,3,6))):28}
assert dict(T)==expected
print('endpoint profiles',sorted(T.items()))
print('individual caps',[min((117-2*j)//3,(936+34*j)//27) for j in range(5)])
print('non-Fano near pairs plus 10A026',994882-2044*70)
