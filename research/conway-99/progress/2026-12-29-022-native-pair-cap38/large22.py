from itertools import combinations, permutations,product
from collections import Counter
W=(6,3)
def inv(A):
 n=len(A);Q=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)];det=1
 for i in range(n):
  p=next((k for k in range(i,n)if Q[k][i]%7),None)
  if p is None:return None
  if i!=p:Q[i],Q[p]=Q[p],Q[i];det=-det
  a=Q[i][i]%7;det=det*a%7;Q[i]=[x*pow(a,-1,7)%7 for x in Q[i]]
  for k in range(n):
   if i!=k:Q[k]=[(a-Q[k][i]*b)%7 for a,b in zip(Q[k],Q[i])]
 return det,tuple(tuple(a[n:])for a in Q)
def matcc(A):
 n=len(A);I=list(combinations(range(n),2))
 return min(tuple(A[p[i]][p[j]]for i,j in I)for p in permutations(range(n)))
def fam():
 seen=set();rec=Counter();keep=set()
 for n in range(1,6):
  E=list(combinations(range(n),2))
  for q in product(W,repeat=len(E)):
   a=[[int(i==j)for j in range(n)]for i in range(n)]
   for pair,x in zip(E,q):
    i,j=pair;a[i][j]=a[j][i]=x
   sig=(n,matcc(a))
   if sig in seen:continue
   seen.add(sig);det=inv(a)
   if not det or n==5 and det[0] not in (1,2,4):continue
   rec[n]+=1
   I=det[1]
   ts=[];tv=[]
   for t in product(W,repeat=n):
    v=tuple(sum(i*j for i,j in zip(u,t))%7 for u in I)
    if sum(i*j for i,j in zip(v,t))%7==1:ts.append(t);tv.append(v)
   F=tuple(tuple(x)for x in a);v=tuple(tuple(sum(i*j for i,j in zip(t,u))%7 for u in tv)for t in ts)
   def walk(ids,todo):
    M=tuple(tuple(F[i])+tuple(ts[k][i]for k in ids)for i in range(n))+tuple(ts[k]+tuple(v[k][j]for j in ids)for k in ids)
    keep.add((len(M),sum(k==3 for row in M for k in row)//2)); yield M
    for h,k in enumerate(todo):yield from walk(ids+[k],[i for i in todo[h+1:]if v[k][i]in W])
   yield from walk([],list(range(len(ts))))
 print('pivot counts',dict(rec),'shape/b count',sorted(keep))
if __name__=='__main__':print('max big',max(len(a) for a in fam()))
