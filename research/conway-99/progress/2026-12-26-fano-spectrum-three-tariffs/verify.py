from itertools import combinations,product
from collections import Counter
from math import comb
def inverse(A):
 n=len(A);a=[[*r,*[int(j==i)for j in range(n)]]for i,r in enumerate(A)];det=1
 for j in range(n):
  k=next((i for i in range(j,n)if a[i][j]%7),None)
  if k is None:return 0,None
  if k!=j:a[j],a[k]=a[k],a[j];det=-det
  v=a[j][j]%7;det=det*v%7;a[j]=[x*pow(v,-1,7)%7 for x in a[j]]
  for i in range(n):
   if i!=j:
    q=a[i][j];a[i]=[(x-q*y)%7 for x,y in zip(a[i],a[j])]
 return det%7,[row[n:]for row in a]
def clique(adj,vertices):
 best=0
 def dfs(S,n):
  nonlocal best
  if n>best:best=n
  while S and n+S.bit_count()>best:
   bit=S&-S;S-=bit;dfs(S&adj[bit.bit_length()-1],n+1)
 dfs(vertices,0);return best
expected={2:{2:1},3:{3:2},4:{4:2,5:6},5:{5:2,6:50},6:{6:32,7:362,8:540}}
for n in range(2,7):
 hist=Counter();histall=Counter();ex={}
 for ss in product((1,-1),repeat=comb(n-1,2)):
  A=[[0 if i==j else 1 for j in range(n)]for i in range(n)]
  for (i,j),z in zip(combinations(range(1,n),2),ss):A[i][j]=A[j][i]=z
  d,B=inverse(A)
  if not d:continue
  V=[]
  for sx in product((1,-1),repeat=n-1):
   x=(1,*sx);w=[sum(a*b for a,b in zip(row,x))%7 for row in B]
   if sum(a*b for a,b in zip(w,x))%7==0:V.append((x,w))
  adj=[sum(1<<j for j,(v,_)in enumerate(V)if sum(a*b for a,b in zip(v,w))%7 in (1,6))for x,w in V]
  z=n+clique(adj,(1<<len(V))-1);histall[z]+=1
  if n==6 and d not in (1,2,4):continue
  hist[z]+=1;ex[z]=ss
 assert dict(histall)==expected[n]
 print('n',n,'hist all',sorted(histall.items()),'feasible disc',sorted(hist.items()),'exmax',ex[max(ex)]if ex else None,flush=True)
