from itertools import combinations,product
from collections import Counter
from functools import lru_cache
from argparse import ArgumentParser
def bits(b):
 while b:
  x=b&-b
  yield x.bit_length()-1
  b-=x
def build(E):
 I=[];seen={}
 for A in combinations(range(7),4):
  for signs in product((1,-1),repeat=3):
   s=[0]*7
   for i,z in zip(A,(1,)+signs):s[i]=z
   seen[tuple(s)]=len(I);I.append(tuple(s))
 base=[];d={}
 for e in E:
  s=[1,1,0,0,0,0,0]
  for t in e:
   s[t+2]=(-1)**d.get(t,0);d[t]=1+d.get(t,0)
  base.append(seen[tuple(s)])
 def pair(s,t):
  k=sum(1 for a,b in zip(s,t) if a*b)
  return (k+1)*sum(a*b for a,b in zip(s,t))
 N=len(I)
 G=[[pair(s,t) for t in I]for s in I]
 def ok(i,j):
  return sum(a*b!=0 for a,b in zip(I[i],I[j]))<4 and abs(G[i][j])!=12
 L=[i for i in range(N) if all(ok(i,j)for j in base)]
 return I,G,ok,base,L
def inverse(G):
 n=len(G);M=[[x%7 for x in r]+[int(i==j)for j in range(n)]for i,r in enumerate(G)]
 for i in range(n):
  j=next(k for k in range(i,n)if M[k][i])
  M[i],M[j]=M[j],M[i];z=pow(M[i][i],-1,7);M[i]=[x*z%7 for x in M[i]]
  for j in range(n):
   if i==j:continue
   z=M[j][i]; M[j]=[(x-z*y)%7 for x,y in zip(M[j],M[i])]
 return [r[n:]for r in M]
def shell(E):
 I,G,ok,B,L=build(E)
 b=len(B); J=inverse([[G[i][j]for j in B]for i in B])
 X=[[G[i][j]%7 for j in B]for i in L]
 Y=[[sum(a*c[k]for a,c in zip(x,J))%7 for k in range(b)]for x in X]
 U=[[ (G[i][j]-sum(a*b for a,b in zip(y,x)))%7 if i==j or ok(i,j)else -1 for j,x in zip(L,X)]for i,y in zip(L,Y)]
 return L,U
def clq(adj):
 best=[];nodes=0
 def search(P,S):
  nonlocal best,nodes
  nodes+=1
  if len(S)+P.bit_count()<=len(best):return
  order=[];cols=[];q=P;d=0
  while q:
   d+=1;a=q
   while a:
    x=a&-a;k=x.bit_length()-1
    q^=x;a=(a^x)&~adj[k];order.append(k);cols.append(d)
  for i in range(len(order)-1,-1,-1):
   if len(S)+cols[i]<=len(best):break
   k=order[i];s=S+[k]
   if len(s)>len(best):best=s
   search(P&adj[k],s)
   P^=1<<k
 search((1<<len(adj))-1,[])
 return best,nodes
def cover(E):
 L,U=shell(E);n=len(L)
 circ=[[v for v in product(range(7),repeat=2)if sum(a*a for a in v)%7==d]for d in range(7)]
 assert [len(x)for x in circ]==[1,8,8,8,8,8,8]
 # Each extension either stays within the nondegenerate four-span
 # or has a first vertex outside it; rotation makes its extension the chosen representative.
 nz=[i for i in range(n) if U[i][i]];nn=set(nz)
 def graph(O):
  A=[0]*len(O)
  for j,(k,x,y) in enumerate(O):
   for i,(l,a,b)in enumerate(O[:j]):
    if l!=k and U[k][l]==(x*a+y*b)%7:A[i]|=1<<j;A[j]|=1<<i
  return A
 res=Counter();nodes=0;mx=0;w=None
 for k in [-1]+nz:
  O=[];off=0
  if k==-1:
   O=[(i,0,0)for i in range(n)if i not in nn]
  else:
   off=1;x,y=circ[U[k][k]][0]
   for i in range(n):
    if U[k][i]<0 or i in nn and i<=k:continue
    O.extend((i,a,b) for a,b in circ[U[i][i]] if (a*x+b*y)%7==U[k][i])
  sol,t=clq(graph(O));m=4+off+len(sol);res[m]+=1;nodes+=t
  if m>mx:
   mx=m;w=[L[k] if k>=0 else None]+[L[O[i][0]]for i in sol]
 return len(L),list(sorted(res.items())),nodes,mx,w
if __name__=='__main__':
 for E in [[(0,1),(1,2),(2,3),(3,4)],[(0,1),(1,2),(2,0),(3,4)]]:
  print(E,cover(E),flush=True)
