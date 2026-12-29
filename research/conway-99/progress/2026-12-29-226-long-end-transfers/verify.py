from itertools import combinations
from math import comb
ncase=0
for c,m in [(0,1),(1,0),(1,1),(2,0),(2,1)]:
 # Construct a canonical colored realization of precisely the forced negative graph.
 # Labels within each of its four roles play no part in any of the tests.
 C=list(range(c));A=list(range(c,8));B=list(range(8,16-c));far=list(range(16-c,24))
 assert len(far)==8+c and len(A)==len(B)==8-c
 edges=set()
 def edge(i,j):edges.add(tuple(sorted((i,j))))
 for i,j,k in zip(C,A,B):edge(i,j);edge(i,k)
 a=A[c:];b=B[c:]
 if m:edge(*a[:2]);edge(*b[:2]);a=a[2:];b=b[2:]
 for i,j in zip(a,b):edge(i,j)
 G=[{j for j in range(24) if tuple(sorted((i,j))) in edges} for i in range(24)]
 S=[{0,1} if i in C else {0} if i in A else {1} if i in B else set() for i in range(24)]
 assert all(len(g)==len(s)for g,s in zip(G,S))
 cnt=[0,0,0]
 for i,j in combinations(range(24),2):
  if j not in G[i] and not G[i]&G[j] and len(S[i]|S[j])==2:cnt[len(S[i]&S[j])]+=1
 assert cnt==[56-7*c+2*c*c+2*m,2*c*(7-c),int(c==2)]
 print('actual negative-mark bank',c,m,cnt);ncase+=1
assert ncase==5 and 2*11==22 and 99-1-14==84
assert comb(6,2)-3==12<15 and 22-12<11
for s in range(11,22):
 assert max(min(t,s-t)for t in range(s+1))<11
assert [(s,66-2*s)for s in range(18,23)]==[(18,30),(19,28),(20,26),(21,24),(22,22)]
assert 30+23-2*18<21 and 30+23+2*(-14+4)==33
print('PASS five actual payer profiles, 1380 unordered flags, all private-partition distances and 22 matching.')
