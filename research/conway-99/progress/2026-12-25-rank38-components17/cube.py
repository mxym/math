from itertools import product,combinations
from functools import lru_cache
from collections import Counter
from math import comb
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
import sys
assert __debug__
p=Path(sys.argv[2]);assert sha256(p.read_bytes()).hexdigest()=='a96d6084f96c19b316099faa9bc84c0d745a3bbff5e3190b347e8110272db628';sp=spec_from_file_location('fiber',p);fb=module_from_spec(sp);sp.loader.exec_module(fb);pr=fb.pr
R=(7,10,11,14,15,16,17,18,19,20,21,22,23,24,25);budget=203
@lru_cache(None)
def dot(a,b):return 4*(a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]+a[4]*b[4]+a[5]*b[5])%7
@lru_cache(None)
def types():return [x for x in product(range(7),repeat=6)if sum(y*y for y in x)%7==4]

def frame(ns,split):
 out=[]
 for j,n in enumerate(ns):
  for s,ct in ((2,n-(split and j==0)),(5,int(split and j==0))):
   if ct:out.append((tuple(s*int(k==j)for k in range(6)),ct))
 return out

def checkcell(X,n,counts,g,w0,ny):
 slots=[j for j,c in enumerate(counts)for _ in range(c)];rest=[t-c for t,c in zip(n,counts)];s=len(slots)
 fixed=4*(sum(a*b*g[i][j]for i,a in enumerate(rest)for j,b in enumerate(rest))-2*sum(rest))//2
 rows=[]
 for i in slots:
  row=sorted((r+2*sum(h*(a+b)for a,b,h in zip(ang,g[i],rest)),r,z)for r,z,ang in ny[i]);rows.append(row)
 if any(not row for row in rows):return None
 lo=fixed+sum(row[0][0]for row in rows)
 for a,b in combinations(range(s),2):
  i,j=slots[a],slots[b];lo+=g[i][j]+min(dot(z,X[j])for _,_,z in rows[a])+min(dot(z,X[i])for _,_,z in rows[b])
 if lo>budget:return None
 rows=[[z for z in row if lo+z[0]-row[0][0]<=budget]for row in rows];ii=sorted(range(s),key=lambda j:len(rows[j]));rows=[rows[t]for t in ii];slots=[slots[t]for t in ii]
 P={};base={}
 for a,b in combinations(range(s),2):
  i,j=slots[a],slots[b];lp=[dot(z,X[j])for h,r,z in rows[a]];rp=[dot(z,X[i])for h,r,z in rows[b]];h=g[i][j];mat=[[h+q+t+dot(y,z)for (_,_,z),t in zip(rows[b],rp)]for (_,_,y),q in zip(rows[a],lp)];P[a,b]=mat;base[a,b]=min(map(min,mat))
 future=[sum(base[i,j]for i,j in combinations(range(k,s),2))for k in range(s+1)];nodes=0
 def dfs(k,spent,seven,co):
  nonlocal nodes
  nodes+=1
  if k==s:return True
  minima=[min(a)for a in co];lower=spent+sum(minima)+future[k]
  if lower>budget:return False
  for a,cost in enumerate(co[0]):
   if lower+cost-minima[0]>budget:continue
   use=int(rows[k][a][1]==7);val=spent+cost+7*int(use and seven)
   add=[[c+d for c,d in zip(li,P[k,j][a])]for j,li in enumerate(co[1:],k+1)]
   if val+sum(map(min,add))+future[k+1]<=budget and dfs(k+1,val,bool(use or seven),add):return True
  return False
 assert not dfs(0,fixed,False,[[z[0]for z in row]for row in rows]);return nodes

def tally():
 req=fb.six(17,36);assert min(pr.Tu(17,3),pr.anchor(17,4))>36
 # k=5 uses the stronger proven tight-fan five-anchor C/H row embodied in fb.cases.
 assert not list(fb.cases(17,36));assert all(h==0 for n,h,co in req)
 mother=[]
 for n,h,c in req:
  for neg in product(*(range(t//2+1)for t in n)):
   if c+3*sum(a*(t-a)for a,t in zip(neg,n))<=36:
    assert not any(neg)or(n==(2,3,3,3,3,3) and neg==(1,0,0,0,0,0));mother.append((n,bool(sum(neg))))
 assert len(mother)==5;cells=N=all_count=0
 for n,split in mother:
  F=frame(n,split);X=[z for z,t in F];nn=[t for z,t in F];g=[[dot(a,b)for b in X]for a in X];w0=(sum(u*v*g[i][j]for i,u in enumerate(nn)for j,v in enumerate(nn))-2*sum(nn))//2;ny=[[]for _ in nn]
  for z in types():
   ang=[dot(z,t)for t in X]
   for i,az in enumerate(ang):
    rr=min((r for r in R if (r-19)%7==az and(not(r==7 and z==X[i]))),default=1000)
    delta=sum((a-b)*h for a,b,h in zip(ang,g[i],nn))-(az-2)
    if rr<50 and 0<=delta<=47-w0:ny[i].append((rr,z,ang))
  for ds in product(*(range(t+1)for t in nn)):
   if sum(ds)!=6:continue
   if any(i and(not split or i>=3) and nn[i]==nn[i-1] and ds[i]<ds[i-1]for i in range(len(nn))):continue
   if split and ds[0]>ds[1]:continue
   all_count+=1;count=checkcell(X,nn,ds,g,w0,ny)
   if count is not None:cells+=1;N+=count
  print('native inventory',n,'split',split,'cumulative retained rows/nodes',cells,N,flush=True)
 assert cells==118
 print('PASS six-switch all 17 transverse groups:',all_count,'occupancy patterns,',cells,'retained cases,',N,'weighted DFS nodes.')
if __name__=='__main__':tally()
