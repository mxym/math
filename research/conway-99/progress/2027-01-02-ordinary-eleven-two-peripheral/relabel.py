from pathlib import Path
import sys,itertools,collections
def iso(S1,S2):
 dl=lambda S,j:sum(b>>j&1 for b in S)
 U=[[j for j in range(9)if dl(S1,j)==d]for d in range(1,5)]
 V=[[j for j in range(9)if dl(S2,j)==d]for d in range(1,5)]
 if list(map(len,U))!=list(map(len,V)):return
 wanted=set(S2);lookup={v:i for i,v in enumerate(S2)}
 for t in itertools.product(*(itertools.permutations(b)for b in V)):
  p=dict((x,y)for a,b in zip(U,t)for x,y in zip(a,b))
  h=lambda x:sum(1<<p[j] for j in range(9) if x>>j&1)
  b=[h(x) for x in S1]
  if set(b)==wanted:yield list(map(p.get,range(9))),[lookup[v]for v in b]
def extended(S,p):
 c=iter(p)
 return [v|(1<<next(c))if v.bit_count()==2 else v for v in S]
def gsign(s,perm):
 G=[[16]*11 for _ in range(11)];it=iter(map(int,s))
 for i in range(11):
  for j in range(i):
   G[i][j]=G[j][i]=next(it)
 return ''.join(str(G[i][j])for ii,i in enumerate(perm)for j in perm[:ii])
