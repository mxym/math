from itertools import combinations,product,permutations
from fractions import Fraction
from math import comb
from collections import Counter
if not __debug__:raise RuntimeError('assertions required')
def inverse(A,p):
 n=len(A);T=[[Fraction(x) if not p else x%p for x in row]+[int(i==j) for j in range(n)]for i,row in enumerate(A)]
 for k in range(n):
  h=next((i for i in range(k,n)if T[i][k]),None)
  if h is None:return
  T[k],T[h]=T[h],T[k];s=T[k][k]
  T[k]=[x/s if not p else x*pow(s,-1,p)%p for x in T[k]]
  for i in range(n):
   if i!=k:
    a=T[i][k];T[i]=[x-a*y if not p else (x-a*y)%p for x,y in zip(T[i],T[k])]
 return [row[n:]for row in T]
def principal(A,ids):return [[A[i][j]for j in ids]for i in ids]
def mul(v,M):return [sum(a*b for a,b in zip(v,col)) for col in zip(*M)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))

def admissible(G):
 n=len(G); A=[[x%7 for x in row]for row in G]; I=list(range(n));d=1;rank=0
 while n:
  i=next((i for i in range(n)if A[i][i]),None)
  if i is None:
   pair=next(((i,j)for i,j in combinations(range(n),2)if A[i][j]),None)
   if pair is None:break
   i,j=pair;A[i]=[(u+v)%7 for u,v in zip(A[i],A[j])]
   for l in range(n):A[l][i]=(A[l][i]+A[l][j])%7
  a=A[i][i];d=d*a%7;ix=[t for t in range(n)if t!=i];ai=pow(a,-1,7)
  A=[[(A[j][l]-A[j][i]*ai*A[i][l])%7 for l in ix]for j in ix];rank+=1;n-=1
  if rank>6:return -1
 return rank if rank<6 or d in (1,2,4) else -1
def root(seed,n):
 idx=list(combinations(range(1,n),2)); G=[[14 if i==j else 2 for i in range(n)]for j in range(n)]
 for q,(i,j)in enumerate(idx):
  if seed>>q&1:G[i][j]=G[j][i]=-2
 for k in [6,5]:
  ids=next((ix for ix in combinations(range(n),k)if inverse(principal(G,ix),7)),None)
  if ids:break
 H=[[G[i][j]for j in ids]for i in range(n)];M=inverse(principal(G,ids),7)
 # square class of Gram on a complement
 from itertools import permutations
 def det(A):
  import math
  return sum((-1)**sum(p[i]>p[j]for i,j in combinations(range(k),2))*math.prod(A[i][p[i]]for i in range(k))for p in permutations(range(k)))%7
 lam=1 if det(principal(G,ids))in [1,2,4]else 3
 return G,ids,H,M,lam
def gen(seed,n):
 G,ids,H,M,lam=root(seed,n);k=len(ids);out=[]
 for a in product([2,5,4,3],repeat=k):
  if 0 in a or a[0]>3:continue # actual anchor evaluation normalized up to sign
  c=[x%7 for x in mul(a,M)];v=dot(a,c)%7
  for z in range(7 if k==5 else 1):
   if (v+lam*z*z)%7:continue
   t=tuple((0,1,2,-4,4,-2,-1)[dot(c,h)%7]for h in H)
   if 0 in t:continue
   aa=sum(abs(i)==1 for i in t);cc=sum(abs(i)==4 for i in t)
   bad=sum(abs(t[i]*t[j])==8 and t[i]*t[j]*G[i][j]<0 for i,j in combinations(range(n),2))
   if aa or bad:continue
   if n==6 and not cc:continue
   proj=tuple(x*pow(a[0],-1,7)%7 for x in a+(z,));out.append((aa+bad,aa,cc,bad,t,tuple(c),a,z,lam,proj))
 return out

def anchors(n):
 idx=list(combinations(range(1,n),2))
 def mat(v):
  G=[[0 if x==y else 2 for x in range(n)]for y in range(n)]
  for i,(x,y) in enumerate(idx):
   if v>>i&1:G[x][y]=G[y][x]=-2
  return G
 def encode(G,p):return sum(1<<k for k,(i,j) in enumerate(idx)if G[p[i]][p[j]]*G[p[i]][p[0]]*G[p[j]][p[0]]<0)
 seen=set();out=[]
 for v in range(1<<len(idx)):
  if v in seen:continue
  G=mat(v);seen.update(encode(G,p)for p in permutations(range(n)))
  rank=admissible(G)
  if rank>=0:out.append((v,rank))
 assert len(seen)==1<<len(idx)
 return out

def compatible(u,v):
 _,a,c,h,t,coeff,y,z,l,p=u
 j=(sum(x*y1 for x,y1 in zip(coeff,v[6]))+l*z*v[7])%7
 if j==0:return False
 b=[0,1,2,-4,4,-2,-1][j]
 return all(not (b*x*y<0 and sorted([abs(b),abs(x),abs(y)])==[2,2,4])for x,y in zip(t,v[4]))

def maximum(X):
 def solve(pool):
  if not pool:return 0
  h=pool[-1]
  return max(solve(pool[:-1]),1+solve([v for v in pool[:-1]if compatible(v,h)]))
 return solve(X)
def check():
 caps={}
 for n in (6,7):
  res=[]
  for s,k in anchors(n):
   assert k>=5
   xs=gen(s,n)
   assert all(not z[0] for z in xs)
   res.append((s,k,len(xs),maximum(xs)))
  print(n,'anchors; (sign code,rank,candidates,max compatible):',res,flush=True)
  caps[n]=max(r[-1]for r in res)
  assert len(res)=={6:11,7:4}[n]
 assert caps=={6:6,7:2}
if __name__=='__main__':check()
