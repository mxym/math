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
def prodG(U,B,L):
 # U may have -1 for physically incompatible; B assumed mutually OK, L filtered against it
 J=inverse([[U[i][j]for j in B]for i in B])
 X=[[U[i][j]%7 for j in B]for i in L]
 Y=[[sum(a*c[k]for a,c in zip(x,J))%7 for k in range(len(B))]for x in X]
 return [[(U[i][j]-sum(a*b for a,b in zip(y,x)))%7 if U[i][j]>=0 else -1 for j,x in zip(L,X)]for i,y in zip(L,Y)]
def det(A):
 if not A:return 1
 return sum((-1)**j*x*det([r[:j]+r[j+1:]for r in A[1:]])for j,x in enumerate(A[0]))%7
def c2(U,dt):
 # max size of any clique embedding into regular binary form with determinant character dt,
 # U includes -1 sentinel; nonzero isotropics are retained in the split form
 c=1 if dt in (1,2,4) else 3
 n=len(U);D=[r[i]for i,r in enumerate(U)]
 places=[[(a,b)for a,b in product(range(7),repeat=2)if (a*a+c*b*b)%7==d]for d in range(7)]
 def graph(O):
  A=[0]*len(O)
  for j,(k,x,y) in enumerate(O):
   for i,(l,a,b)in enumerate(O[:j]):
    if l!=k and U[k][l]==(x*a+c*y*b)%7:A[i]|=1<<j;A[j]|=1<<i
  return A
 S=[i for i,d in enumerate(D)if d==0]
 mx=len(clq(graph([(i,0,0)for i in S]))[0])
 z=1
 for k in range(n):
  a0=next(((a,b)for a,b in places[D[k]]if a or b),None)
  if a0 is None:continue
  x,y=a0;krow=U[k];O=[]
  for i in range(n):
   if i==k or krow[i]<0:continue
   if i<k:
    if not D[i] and not krow[i]:O.append((i,0,0))
   else:
    O.extend((i,a,b)for a,b in places[D[i]]if (a*x+c*b*y)%7==krow[i])
  if len(O)+1>mx:
   mx=max(mx,1+len(clq(graph(O))[0]))
  z+=1
 return mx
def ranksolve(E,selector=0,split=1,verbose=False):
 I,G,ok,A,L=build(E);n=len(L)
 red=lambda B,K:prodG(GG,B,K)
 GG=[[(G[i][j]%7 if i==j or ok(i,j)else -1)for j in range(len(G))]for i in range(len(G))]
 out=Counter();cnt=0
 def do(B,K): # B independent basis of size 4 or 5
  nonlocal cnt
  cnt+=1
  if (cnt-1)%split!=selector:return
  b=len(B);surf=red(B,K)
  dt=det([[GG[i][j]for j in B]for i in B])
  if b==4:v=c2(surf,dt)
  else:
   d=1 if dt in (1,2,4)else 3; O=[(i,t)for i,row in enumerate(surf)for t in range(7)if d*t*t%7==row[i]];adj=[0]*len(O)
   for m,(i,t)in enumerate(O):
    for n,(j,s)in enumerate(O[:m]):
     if i!=j and d*t*s%7==surf[i][j]:adj[m]|=1<<n;adj[n]|=1<<m
   v=len(clq(adj)[0])
  out[b+v]+=1
  if verbose and cnt%100==selector+1:print(E,cnt,b+v,flush=True)
 def zeropay(U,K,D,b):
  V=[i for i in D]; adj=[sum(1<<j for j,l in enumerate(V)if i!=l and U[i][l]==0)for i in V]
  out[b+len(clq(adj)[0])]+=1
 def base3(B,K,free=0):
  # we need an upper bound, so if free>0 it can count the one previously required nonbasis row even without its Gram constraints
  U=red(B,K);J=list(range(len(K)))
  D=[i for i in J if not U[i][i]]
  if free:raise ValueError
  for i in J:
   if U[i][i]:do(B+[K[i]],[K[j]for j in J if j!=i and (not U[j][j]or j>i) and U[i][j]>=0])
  # pivots with zero norm must either give a regular 2x2 pair or have identically zero residual Gram
  for pos,i in enumerate(D):
   for j in D[pos+1:]:
    if U[i][j]>0:do(B+[K[i],K[j]],[K[s]for s in D if s!=i and s!=j and U[i][s]>=0 and U[j][s]>=0])
  zeropay(U,K,D,len(B))
 dt=det([[GG[i][j]for j in A]for i in A])
 if dt:base3(A,L)
 else:
  B=A[:2];assert det([[GG[i][j]for j in B]for i in B])
  k=A[2];K=[k]+L;U=red(B,K);assert U[0][0]==0
  for i in range(1,len(K)):
   if U[0][i]>0:do(B+[K[0],K[i]],[K[j]for j in range(1,len(K))if i!=j and (not U[0][j]or j>i)and U[i][j]>=0])
  D=[i for i in range(1,len(K))if U[0][i]==0]
  # If the whole extension is orthogonal to row 0 mod the basis, retaining its forced physical membership removes all other candidates. We can now forget its Gram restrictions and solve in residual dimension4.
  # Enumerate an independently witnessed regular 3rd pivot, or if all residual diagonals zero a regular pair. All remaining unpivoted orthogonal families give zero residual clique.
  for i in D:
   if U[i][i]:base3(B+[K[i]],[K[j]for j in [0]+D if i!=j and (not U[j][j]or j>i)and U[i][j]>=0])
  Z=[0]+[i for i in D if not U[i][i]]
  for i,j in combinations(Z,2):
   if U[i][j]>0:do(B+[K[i],K[j]],[K[s]for s in Z if s!=i and s!=j and U[i][s]>=0 and U[j][s]>=0])
  zeropay(U,K,Z,len(B))
 return sorted(out.items()),cnt
if __name__=='__main__':
 import sys
 E=[[(0,1),(1,2),(2,0)],[(0,1),(1,2),(2,3)],[(0,1),(1,2),(3,4)]][int(sys.argv[1])]
 j=int(sys.argv[1]); h,c=ranksolve(E,*map(int,sys.argv[2:]));print('FINAL',E,h,c,flush=True); assert c==[1308,726,1016][j] and max(m for m,n in h)<=10
