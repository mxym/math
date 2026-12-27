from itertools import permutations,combinations,product
from math import factorial
from collections import Counter
def canon(es):
 v=sorted(set(k for e in es for k in e));a=Counter(es);ds=Counter(k for e in es for k in e)
 groups=[[k for k in v if ds[k]==d]for d in sorted(set(ds.values()))];n=len(v)
 best=None;cnt=0
 for arr in product(*(permutations(g) for g in groups)):
  order=sum(arr,());z=tuple(a[tuple(sorted((order[i],order[j])))]for i,j in combinations(range(n),2))
  if best is None or z<best:best=z;cnt=1
  elif best==z:cnt+=1
 return tuple(e for m,e in zip(best or (),combinations(range(n),2))for _ in range(m)),cnt
def det(a):
 if not a:return 1
 a=[list(r)for r in a];n=len(a);x=1
 for j in range(n):
  i=next((i for i in range(j,n)if a[i][j]%7),None)
  if i is None:return 0
  if i!=j:a[i],a[j]=a[j],a[i];x=-x
  v=a[j][j]%7;x=x*v%7;inv=pow(v,-1,7)
  for k in range(j+1,n):
   t=a[k][j]*inv%7
   for l in range(j+1,n):a[k][l]=(a[k][l]-t*a[j][l])%7
 return x%7
def form(M):
 for n in range(8,0,-1):
  for I in combinations(range(8),n):
   d=det([[M[i][j]for j in I]for i in I])
   if d:return n,d
 return 0,1
def calc():
 W={():1}; stats=[]; alltypes=[]
 for h in range(5):
  Z={};raw=tot=0;types=[]
  for es,au in W.items():
   n=len(set(i for e in es for i in e));ct=factorial(8)//(au*factorial(8-n));raw+=ct
   A=Counter(es)
   M=[[(2 if i==j else 3)-A[tuple(sorted((i,j)))]for j in range(8)]for i in range(8)]
   r,d=form(M)
   if r<=6 and (r<6 or d in (1,2,4)):
    tot+=ct;twins=[(i,j)for i,j in combinations(range(8),2)if M[i]==M[j]]
    if r==6:assert all(A[e]==1 for e in twins)
    if r==6 and not twins:
     assert h==4 and sorted(Counter(i for e in es for i in e).values())==[1,1,2,2,2]
    types.append((r,len(twins)));print('h',h,'orbit',ct,'rank',r,'det',d,'edges',es,'identical rows',twins)
   if h<4:
    for e in combinations(range(min(8,n+2)),2):
     v,aw=canon(es+(e,));Z[v]=aw
  alltypes.append(types)
  stats.append((raw,tot,len(types)));W=Z
 assert stats==[(1,0,0),(28,0,0),(406,210,1),(4060,2156,3),(31465,17045,8)]
 assert alltypes[2]==[(6,2)]
 assert sorted(x[0]for x in alltypes[3])==[4,6,6]
 assert sorted(x[0]for x in alltypes[4])==[4,4,6,6,6,6,6,6]
 # Scalar identities independently from the 4 signed roots.
 # Q order p,x,m,n; A is K(2,2), b is integer K-shift, c is constant.
 def delta(K,b,c):
  var=2*sum(b)**2+21*sum(x*x for x in b)-14*(b[0]+b[1])*(b[2]+b[3])
  val=var+2*K*sum(x*(7*y+2) for x,y in zip(b,[1,1,-1,-1]))
  val+=99*c*c-22*c*(K+sum(b))
  Q=[K*y+3*b[i]-sum(b[2:]if i<2 else b[:2])+c for i,y in enumerate([1,1,-1,-1])]
  charge=K+sum(b)-9*c
  return val,Q,charge
 assert delta(8,[-2,-2,1,1],1)==(-439,[1,1,0,0],-3)
 assert delta(9,[-3,-3,1,1],1)==(-543,[-1,-1,1,1],-4)
 assert 9*9*25-543-48==1434<36*40
 assert delta(4,[-1,-1,1,1],0)==(-84,[-1,-1,1,1],4)
 assert delta(3,[-1,-1,0,0],0)==(-58,[0,0,-1,-1],1)
 assert delta(1,[-2,-2,1,1],1)[0]-delta(0,[-2,-2,1,1],1)[0]==-114
 for h in (2,3,4):
  sq=41-2*h; neg=(sq-33)//2
  assert neg==4-h and neg+33==37-h
 print('PASS all labelled counts, 12 weighted survivors, charged receipts and Q signatures:',stats)
if __name__=='__main__':calc()
