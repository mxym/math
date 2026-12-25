from itertools import combinations
from math import comb
from collections import Counter
def rank(A):
 m=[r[:]for r in A];n=len(A);e=0
 for j in range(n):
  i=next((i for i in range(e,n)if m[i][j]%7),None)
  if i is None:continue
  m[i],m[e]=m[e],m[i];iv=pow(m[e][j]%7,-1,7)
  for t in range(e+1,n):
   q=m[t][j]*iv%7
   if q:m[t][j:]=[(a-q*b)%7 for a,b in zip(m[t][j:],m[e][j:])]
  e+=1
 return e
def enum(groups,others):
 # groups sizes include root. Vertex id 0,1,2 is the selected independent triple in H.
 G=[0]*13; clusters=[];j=3
 def add(i,k):G[i]|=1<<k;G[k]|=1<<i
 def rem(i,k):G[i]^=1<<k;G[k]^=1<<i
 for i,s in enumerate(groups):
  C=[i]+list(range(j,j+s-1));j+=s-1;clusters.append(C)
  for a,b in combinations(C,2):add(a,b)
 for r in others:
  for a in r:add(j,a)
  j+=1
 assert j==13 and all(G[i].bit_count()==4 for i in range(3))
 hist=Counter()
 def dfs():
  i=next((i for i in range(13)if G[i].bit_count()<4),None)
  if i is None:
   h=rank([[2*int(a==b)+((G[a]>>b)&1)for b in range(13)]for a in range(13)]);hist[h]+=1;return
  k=4-G[i].bit_count();cand=[b for b in range(i+1,13)if G[b].bit_count()<4 and not (G[i]>>b)&1]
  for bs in combinations(cand,k):
   for b in bs:add(i,b)
   dfs()
   for b in bs:rem(i,b)
 dfs(); print(groups,others,dict(hist),flush=True);return hist
if __name__=='__main__':
 enum([4,4,4],[(0,1,2)])
 enum([3,3,5],[(0,1),(0,1)])
 enum([3,4,4],[(0,1),(0,2)])
