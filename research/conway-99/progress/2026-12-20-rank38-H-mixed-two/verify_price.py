"""Independently verify emitted full integer prices. No optimization or projection is used here."""
from pathlib import Path
from itertools import combinations,product
import sys
def rd(it):
 d=next(it);W=[[next(it)for i in range(18)]for j in range(d)]
 D=[[next(it)for i in range(18)]for j in range(18)]
 n=next(it);T=[tuple(next(it)for i in range(3))for j in range(n)]
 G=[[next(it)for i in range(18)]for j in range(18)]
 return W,D,T,G
def code(q):return q%7,q//7%7,q//49
def vadd(z,a):return sum(w*t for w,t in zip(z,code(a)))%7
def check(instance,cert):
 it=iter(map(int,Path(instance).read_text().split()))
 A,B=rd(it),rd(it);d={};pr={}
 for s,(_,D,T,G)in enumerate([A,B]):
  for i in range(18):
   for j in range(i):
    if D[i][j]:
     d[(s,j,i)]=D[i][j]
 for i,j in product(range(18),repeat=2):d[2,i,j]=2-int(i//6==j//6)
 keys=list(d)
 shape=lambda t:tuple(sum(i//6==u for i in t)for u in range(3))
 def zz(S):
  W,D,T,G=S
  return [(tuple(sum(row[i]for i in t)%7 for row in W),shape(t),t)for t in T]
 AA,BB=zz(A),zz(B);buf=Path(cert).read_text().splitlines()
 for j in range(0,len(buf),2):
  cc=buf[j].split();assert cc[0]=='certificate'
  sc,ub=map(int,cc[1:3]);w=list(map(int,cc[3:]));assert len(w)==len(keys)
  _,n,u,v,m,k=map(int,buf[j+1].split());assert k>0
  la=1+49*(n%7)if n<49 else 1+7*(n-49)if n<56 else 7;lb=7+49*(n//7)if n<49 else 49
  p=dict(zip(keys,w));L={};R={};allfees=[];target=sum(d[a]*p[a]for a in keys)
  for x,s,t in AA:
   a,b=vadd(x,la),vadd(x,lb)
   for y,z,t2 in BB:
    if any(i+j!=2 for i,j in zip(s,z))or(a+vadd(y,u))%7 or(b+vadd(y,v))%7:continue
    cols=[(0,i,j)for i,j in combinations(t,2)]+[(1,i,j)for i,j in combinations(t2,2)]+[(2,i,j)for i in t for j in t2]
    score=sum(p[q]for q in cols);allfees.append(score);L[t]=max(L.get(t,score),score);R[t2]=max(R.get(t2,score),score)
  top=lambda l:sum(sorted(l,reverse=True)[:60]);assert min(len(L),len(R),len(allfees))>=60
  bd=min(top(allfees),top(L.values()),top(R.values()))
  assert len(allfees)==m and (target,bd)==(sc,ub) and sc>ub
  print(n,u,v,'columns',m,'target',sc,'maximum bound',ub,'strict gap',sc-ub)
if __name__=='__main__':check(sys.argv[1],sys.argv[2])
