import itertools as I
from functools import lru_cache
from collections import Counter
def inv(A):
 n=len(A);B=[[(x%7)for x in a]+[int(i==j)for j in range(n)] for i,a in enumerate(A)]
 for i in range(n):
  v=next((j for j in range(i,n)if B[j][i]%7),None)
  if v is None:return
  B[i],B[v]=B[v],B[i];z=pow(B[i][i]%7,-1,7);B[i]=[a*z%7 for a in B[i]]
  for j in range(n):
   if i!=j:B[j]=[(x-B[j][i]*y)%7 for x,y in zip(B[j],B[i])]
 return [b[n:]for b in B]
def bases(t):
 ix=list(I.combinations(range(1,t),2));seen=set();out=[]
 for m in range(1<<len(ix)):
  if m in seen:continue
  A=[[6 if i==j else -1 for j in range(t)]for i in range(t)]
  for l,(i,j) in enumerate(ix):
   if m>>l&1:A[i][j]=A[j][i]=1
  for perm in I.permutations(range(t)):
   p=perm[0];mm=sum(1<<l for l,(i,j) in enumerate(ix) if A[p][perm[i]]*A[p][perm[j]]*A[perm[i]][perm[j]]==1);seen.add(mm)
  B=inv(A)
  if B is not None:out.append((m,A,B))
 return out
def rowsig(A,B):
 t=len(A);maps=[]
 for tail in I.product((-1,1),repeat=t-1):
  p=(-1,)+tail
  x=[sum(z*w for z,w in zip(p,row))%7 for row in B]
  if sum(i*j for i,j in zip(x,p))%7==6:maps.append((p,x))
 base=[next(j for j,(p,x)in enumerate(maps)if all((a-b)%7==0 for a,b in zip(p,row)))for row in A]
 DD=[[sum(i*j for i,j in zip(p,x))%7 for q,x in maps]for p,_ in maps]
 return base, DD
def setsfull(base,D):
 n=len(D);H=set(base);extra=[j for j in range(n)if j not in H and all(D[i][j]in (1,6) for i in H)]
 def rec(sel,ex):
  if not ex:
   yield sel;return
  a=ex[0];yield from rec(sel+[a],[b for b in ex[1:]if D[a][b]in (1,6)])
  yield from rec(sel,ex[1:])
 yield from rec(list(base),extra)
def allow(D,L):
 n=len(L);cl=[s for s in range(1,1<<n)if all((D[L[i]][L[j]]*D[L[i]][L[k]]*D[L[j]][L[k]])%7==6 for i,j,k in I.combinations([i for i in range(n)if s>>i&1],3))]
 crit=sorted([s for s in cl if not any(s!=z and (s&z)==s for z in cl)],key=lambda z:-z.bit_count())
 if max(map(int.bit_count,crit))>3:return []
 return crit
def wmax(D,L,lim=13):
 n=len(L);crit=allow(D,L)
 if not crit:return (0,[])
 if n==1:return(3,[3])
 left=[3-c.bit_count() for c in crit];ans=0;sol=[]
 def go(i,W):
  nonlocal ans,sol
  if i==n:
   if sum(W)>ans:ans=sum(W);sol=W
   return
  J=[j for j,s in enumerate(crit)if s>>i&1]
  for a in range(min(left[j]for j in J),-1,-1):
   for j in J:left[j]-=a
   go(i+1,W+[1+a])
   for j in J:left[j]+=a
 go(0,[])
 return ans,sol
def main():
 obs=[]
 for t in range(1,7):
  count=mx=0
  for _,A,B in bases(t):
   S,D=rowsig(A,B)
   for L in setsfull(S,D):
    count+=1
    mx=max(mx,wmax(D,L)[0])
  obs.append((count,mx))
  print(t,count,mx)
 assert obs==[(1,3),(0,0),(1,4),(1,5),(21,6),(43,7)]
if __name__=='__main__':main()
