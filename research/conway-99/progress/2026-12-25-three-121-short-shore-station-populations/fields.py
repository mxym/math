from itertools import *
from collections import Counter
P=list(combinations(range(3),2))
cells=[(0,0,0)]+[tuple(e*int(k>>i&1)for i in range(3))for e,k in product((1,-1),range(1,8))]
def V(uv,c,t):
 a=[0]*8
 for (i,j),u in zip(P,uv):a[2**i+2**j]=u-t
 a[7]=t
 for i in range(3):a[1<<i]=c-sum(a[k]for k in (3,5,6,7) if k>>i&1)
 return a[1:]if min(a)>=0 else []
def pops(R):
 for k in product(range(1,6),repeat=3):
  p=[21-r-u for r,u in zip(R,k)]
  for z in range(8,min(p)+1):
   ps=V(p,16,z)
   if not ps:continue
   for h in range(min(k)+1):
    ns=V(k,5,h)
    if not ns:continue
    M=[99-sum(ps)-sum(ns)]+ps+ns
    yield M
def ok(p,q):
 if any(x==y==1 for x,y in zip(p,q)): return False
 if any((p[i]-p[j])*(q[i]-q[j])>0 for i,j in P):return False
 return True
from functools import lru_cache
from math import comb
@lru_cache(None)
def alls(fs,aim,total):
 if not fs:
  yield0=((),) if min(aim)>=0 else ()
  return yield0
 c,lim=fs[0]
 top=min([total,lim]+[x for x,b in zip(aim,cells[c])if b])
 return tuple((i,)+p for i in range(top+1) for p in alls(fs[1:],tuple(a-i*abs(z)for a,z in zip(aim,cells[c])),total-i))
def nei(M,k,skip0=False):
 v=cells[k];cs=[i for i,x in enumerate(M)if i and x and ok(v,cells[i]) and (i!=k or x>=2)]
 minus=tuple((i,M[i]-(i==k))for i in cs if i>=8);plus=tuple((i,M[i]-(i==k))for i in cs if i<8)
 nlim=tuple(1 if a==-1 else 2 if a==1 else 3 for a in v)
 plim=tuple(0 if a==1 else 7 if a==-1 else 5 for a in v)
 D={}
 for pn in alls(plus,plim,14):
  key=tuple(sum(t*int(cells[i][a]==1)for (i,b),t in zip(plus,pn))for a in range(3))
  D.setdefault(key,[]).append(pn)
 for nn in alls(minus,nlim,14):
  key=tuple(sum(t*int(cells[i][a]==-1)for (i,b),t in zip(minus,nn))+2-4*v[a] for a in range(3))
  for pn in D.get(key,[]):
   if sum(nn)+sum(pn)>14:continue
   r=[0]*15;r[0]=14-sum(nn)-sum(pn)
   for (i,u),x in zip(minus,nn):r[i]=x
   for (i,u),x in zip(plus,pn):r[i]=x
   yield r
def base(d):
 R,M=d;nz=[i for i,u in enumerate(M)if u];B=[];E={};cols=[];counts={}
 def idx(v,target):
  if v not in E:E[v]=len(B);B.append(target)
  return E[v]
 for i in nz:idx(('sz',i),M[i])
 for i,j in combinations(nz,2):idx(('edge',i,j),0)
 for i,j in combinations_with_replacement([x for x in nz if x],2):idx(('w',i,j),2*M[i]*M[j]+12*M[i]*(i==j))
 for i in range(3):idx(('neg',i),2)
 for i in nz:
  cs=0
  for row in nei(tuple(M),i):
   cs+=1;J=[j for j in nz if row[j]]
   c={E['sz',i]:1}
   for j in J:
    if i!=j:c[E['edge',min(i,j),max(i,j)]]=row[j]*(1 if i<j else -1)
   for j,h in combinations_with_replacement([j for j in J if j],2):c[E['w',j,h]]=row[j]*row[h]
   if i:
    for j in J:
     if i<=j:
      u=E['w',i,j];c[u]=c.get(u,0)+row[j]
    for k,v in enumerate(cells[i]):
     if v<0:
      u=sum(row[j]for j in J if cells[j][k]<0)
      if u:c[E['neg',k]]=u
   cols.append(c)
  counts[i]=cs
  if not cs:return B,[],i,E
 return B,cols,None,E
