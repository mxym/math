from itertools import combinations
from math import comb
V=range(1,8)
B=[{y for y in V if (x&y).bit_count()%2} for x in V]
assert all(len(S)==4 for S in B)
n=0
for a,b in combinations(range(7),2):
 assert len(B[a]&B[b])==2 and len(set(V)-B[a]-B[b])==1
 for u,v in combinations(V,2):
  assert len((B[a]|B[b])&{u,v})>=1
  n+=1
assert n==comb(7,2)**2==441
assert [s for s in range(3)if 2*(7-s)<=4*s+5-s]==[2]
assert (8-1)+(3-1)<2*5
assert [j for j in range(3)if 3-j<=1]==[2]
assert (153-77+1)//2==38
print('PASS Fano complement: 21 shore pairs, 441 two-by-two selections; 10 > 7+2; at least 38 disjoint owner pairs')
