"""Physical six-source overlap. Exact integers; no packages or stored tables."""
from itertools import product,combinations
from collections import Counter
def gram(X):
 G=[[0]*7 for _ in range(7)]
 def put(i,j,val):G[i][j]=G[j][i]=val
 for i,v in enumerate([18,28,28,18,18,18,18]):put(i,i,v)
 for i in range(1,7):put(0,i,14 if i<=2 else 7)
 put(1,2,7)
 for i in (3,4):put(1,i,14);put(2,i,7)
 for i in (5,6):put(2,i,14);put(1,i,7)
 put(3,4,7);put(5,6,7)
 for i,j in product(range(2),repeat=2):put(i+3,j+5,X[2*i+j])
 return G
def pd(M):
 A=[r[:]for r in M];d=1
 for i in range(len(A)):
  t=A[i][i];assert t>0
  for j in range(i+1,len(A)):
   for k in range(i+1,len(A)):
    x=t*A[j][k]-A[j][i]*A[i][k];assert x%d==0;A[j][k]=x//d
  d=t
 return d
def sig(x,G):return sum(a*b*c for a,r in zip(x,G)for b,c in zip(x,r))
masks=list(product((3,7),repeat=4));good=[X for X in masks if all(sum(X[j]==3 for j in inds)<=1 for inds in ((0,1),(2,3),(0,2),(1,3)))]
assert len(good)==7
T=Counter()
for X in good:
 u=X.count(3);G=gram(X);assert pd(G)>0
 bank=Counter()
 for v in product((-1,0,1),repeat=7):
  if next((s for s in v if s),0)!=1:continue
  bank[sig(v,G)]+=1
 result=tuple(bank[z]for z in(18,22,26));assert result==(11+u,20-u,18-5*u)
 T[(u,result)]+=1
assert list(sorted(T.values()))==[1,2,4]
for (u,r),n in sorted(T.items()):print('cross 3 entries',u,'labelled arrays',n,'guaranteed distinct lines of norms 18/22/26',*r)
print('PASS. These are per actual pair of long axes, not exclusive banks across different pairs.')

