from itertools import combinations
from collections import Counter
from functools import reduce
from operator import and_
def rk(M):
 A=[r[:]for r in M];l=0
 for j in range(len(A)):
  i=next((i for i in range(l,len(A))if A[i][j]%7),None)
  if i is None:continue
  A[i],A[l]=A[l],A[i];z=pow(A[l][j],-1,7)
  for k in range(l+1,len(A)):
   t=A[k][j]*z;A[k]=[(x-t*y)%7 for x,y in zip(A[k],A[l])]
  l+=1
 return l
hist=Counter();keep=Counter()
def walk(nei):
 n=len(nei)
 if n>=5:
  t=n+1
  A=[[0 if i==j else (-1 if i*j and nei[i-1]>>(j-1)&1 else 1) for j in range(t)]for i in range(t)]
  r=rk(A);hist[t,r]+=1
  if r>6:return
  keep[t]+=1
  if t==7:
   R=[]
   for i,j,k in combinations(range(t),3):
    if A[i][j]*A[i][k]*A[j][k]<0:
     u=[0]*t;u[i]=1;u[j]=-A[i][j];u[k]=-A[i][k];R.append(u)
   def ip(x,y):return sum(x[i]*y[j]*(14 if i==j else 4*A[i][j])for i in range(t)for j in range(t))
   assert all(ip(x,x)==18 for x in R)
   bad=sum(abs(ip(x,y))==12 for x,y in combinations(R,2));hist[('overlap',len(R),bad)]+=1
   if not bad:
    assert len(R)==5 and reduce(and_,({i for i,a in enumerate(u)if a} for u in R)).__len__()==2

 if n==6:return
 for b in range(1<<n):
  if any((b>>i)&1 and (nei[i]&b)for i in range(n)):continue
  # An old edge on two nonneighbors and one selected old neighbor can induce two independent edges together with the new vertex.
  bad=False
  for i in range(n):
   if not (b>>i)&1:continue
   ext=((1<<n)-1)&~b&~nei[i]
   if any(ext>>j&1 and nei[j]&ext for j in range(n)):bad=True;break
  if bad:continue
  walk([x+((1<<n)if b>>i&1 else 0)for i,x in enumerate(nei)]+[b])
walk([])
assert hist=={(6,6):283,(7,7):2468,(7,6):126,('overlap',12,12):105,('overlap',5,0):21}
print('PASS seven signed anchors: 2594 graphs -> 126 -> 21 one-exceptional-pair forms')
