from itertools import combinations
from functools import lru_cache
import collections,sys
def decode(s):
 k=len(s);n=next(n for n in range(3,25) if n*(n-1)//2==k)
 G=[[0]*n for i in range(n)]
 for i in range(n):
  for j in range(i):
   x=ord(s[i*(i-1)//2+j])-67;assert abs(x) in (1,2);G[i][j]=G[j][i]=x
 return G
def canon(s):
 G=decode(s);n=len(G);S=tuple(range(n));best=None
 def sigpair(i,j):
  return abs(G[i][j]),tuple(sorted(G[i][j]*G[i][l]*G[j][l] for l in S if l!=i and l!=j))
 keys=[sorted(sigpair(i,j) for j in S if i!=j) for i in S]
 kn=min(keys)
 for a in S:
  if keys[a]!=kn:continue
  g=[[G[i][j]*(1 if i==a or G[i][a]>0 else -1)*(1 if j==a or G[j][a]>0 else -1) for j in S]for i in S]
  def rec(P):
   while True:
    T=[]
    for C in P:
     if len(C)==1:T.append(C);continue
     B={}
     for i in C:
      h=tuple(tuple(sorted(g[i][j]for j in D))for D in P)
      B.setdefault(h,[]).append(i)
     T.extend(B[h]for h in sorted(B))
    if len(P)==len(T):break
    P=T
   pos=next((k for k in range(len(P))if len(P[k])>1),None)
   if pos is None:
    u=[v[0]for v in P]
    return ''.join(chr(67+g[u[i]][u[j]])for i in S for j in range(i))
   C=P[pos]
   return min(rec(P[:pos]+[[i],[x for x in C if x!=i]]+P[pos+1:])for i in C)
  r=rec([[a],[j for j in S if j!=a]])
  if best is None or r<best:best=r
 return best
