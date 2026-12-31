from functools import lru_cache
from itertools import combinations,product
from collections import Counter
V=range(6);R=range(4);allw=list(product(range(7),repeat=4));codes=['aadbabbaaa','aadbabdaaa']
def prod(x,y):return(sum(a*b for a,b in zip(x,y))+4*x[3]*y[3])%7
W=[bytes((a*x+b*y+c*z+5*d*w)%7 for x,y,z,w in allw)for a,b,c,d in allw]
def gram(code,root):
 M=[[0 if i==j else 4 for j in V]for i in V]
 for (i,j),c in zip(combinations(range(1,6),2),code):M[i][j]=M[j][i]=dict(a=1,b=-1,c=2,d=-2)[c]
 js=[i for i in range(1,6)if i!=root];a=[M[i][root] for i in js];p=[[((0 if i==j else M[js[i]][js[j]])-a[i]-a[j])%7 for j in R]for i in R]
 return js,a,p
def embeddings(H,domain,first=False):
 res=[];F={}
 def dfs(n):
  if n==4:res.append(tuple(F[i]for i in R));return first
  i=min(set(R)-F.keys(),key=lambda j:len([v for v in domain[j]if all(W[v][t]==H[j][k]for k,t in F.items())]))
  for v in domain[i]:
   if any(W[v][t]!=H[i][k]for k,t in F.items()):continue
   F[i]=v
   if dfs(n+1):return True
   del F[i]
 dfs(0);return res
@lru_cache(None)
def base(code,root):
 js,a,H=gram(code,root);assert rank(H)==3
 D=[[i for i,r in enumerate(W)if r[i]==H[j][j]]for j in R];uq=embeddings(H,D,True);assert uq;return a,uq[0],H
def joint(l,i,r,j):
 a,w,_=base(codes[l],i);_,b,H=gram(codes[r],j)
 D=[[v for v,q in enumerate(W)if q[v]==H[m][m] and all((4+a[k]*b[m]*2+W[h][v])%7 in (1,2,5,6) for k,h in enumerate(w))]for m in R]
 u=embeddings(H,D);ts=Counter()
 for sol in u:
  p=tuple((4+a[k]*b[m]*2+W[w[k]][sol[m]])%7 for k,m in product(R,R));ts[p]+=1
 return ts

def rank(A):
 T=[[v%7 for v in r]for r in A];n=len(T);s=0
 for j in range(n):
  r=next((i for i in range(s,n) if T[i][j]),None)
  if r is None:continue
  T[s],T[r]=T[r],T[s]
  k=pow(T[s][j],-1,7)
  for i in range(s+1,n):
   t=T[i][j]*k
   T[i]=[(x-t*y)%7 for x,y in zip(T[i],T[s])]
  s+=1
 return s
def table():
 A={}
 for l,c,r,d in product(range(2),range(1,6),range(2),range(1,6)):
  if (l,c)>(r,d):continue
  t=joint(l,c,r,d);A[''.join(map(str,(l,c,r,d)))]=[''.join(map(str,p))for p in sorted(t)]
 assert len(A)==55 and sum(map(len,A.values()))==766
 return A
