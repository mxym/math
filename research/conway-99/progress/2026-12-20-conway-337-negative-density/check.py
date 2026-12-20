"""Independent seven-site enumeration. Standard library only."""
from itertools import combinations,permutations
from collections import Counter
E=list(combinations(range(7),2))
def lists(m):return [i for i in range(7) if m>>i&1]
def orbit(E):
 rows=set()
 for p in permutations(range(7)):
  rows.add(tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E)))
 return rows
star=[(0,3),(0,4),(1,3),(1,5),(2,4),(2,5),(3,6),(4,6),(5,6)]
last=[(0,1),(0,2),(1,3),(2,3),(2,5),(3,6),(4,5),(4,6),(5,6)]
first,second=orbit(star),orbit(last)
seen=[set(),set()];out=Counter();tested=0
for C in combinations(E,9):
 tested+=1;A=[0]*7
 for i,j in C:A[i]|=1<<j;A[j]|=1<<i
 v=[3-x.bit_count() for x in A]
 if any(abs(x)>1 for x in v):continue
 if any((A[i]&A[j]).bit_count()+((A[i]>>j)&1)>2 for i,j in E):continue
 P=sum(1<<i for i,x in enumerate(v) if x>0);N=sum(1<<i for i,x in enumerate(v) if x<0)
 if sum((A[i]&P).bit_count() for i in lists(P))>2 or any(A[i]&N or (A[i]&P).bit_count()>2 for i in lists(N)):continue
 if any((A[i]&P).bit_count()>2 or (A[i]&P).bit_count()==2 and any(v[j]>=0 and A[j]&P for j in lists(A[i])) for i in range(7) if v[i]==0):continue
 if C in first:seen[0].add(C);continue
 assert C in second;seen[1].add(C)
assert tested==293930 and seen==[first,second]
print('labelled',tested,'pre-reflection / pre-original-positive tests',*map(len,seen))
# Verify the two obstructions on the given representatives: labels are transported by permutation.
def sets(E):return [{b if a==i else a for a,b in E if i in (a,b)}for i in range(7)]
B=sets(star);assert all(len(B[i])==3 for i in [3,4,5]) and all(len(B[i]&B[j])==2 for i,j in combinations([3,4,5],2))
B=sets(last);assert all(j in B[i]for i,j in combinations([4,5,6],2)) and 3 in B[2] and all(B[i]&{4,5,6} for i in [2,3])
print('both representative obstructions verified; no seven negative sites with nine edges')
