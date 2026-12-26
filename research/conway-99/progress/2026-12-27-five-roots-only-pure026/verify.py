from itertools import combinations,permutations,product
from math import comb,gcd,lcm
from functools import reduce
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json
r=5
def beta(v,n):
 if n<=0:return 0 if not v else 10**7
 q,t=divmod(v,n);return n*q*(q-1)//2+t*q
def graphs(t):
 P=list(combinations(range(r),2));seen=set()
 for er in combinations(P,t):
  if er in seen:continue
  for p in permutations(range(r)):seen.add(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in er)))
  adj=[sum(1<<y for y in range(r)if tuple(sorted((x,y)))in er)for x in range(r)]
  if max(y.bit_count()for y in adj)>2 or any(adj[i]&adj[j] for i,j in er):continue
  yield adj
def cats(m,a,b,adj):
 z=sum(w.bit_count()for w in adj)//2
 d=[w.bit_count()for w in adj];tp=sum(comb(h,2)for h in d)
 pcl=m-2*a-r;ncl=m+11-2*b
 ps=4*r-2*z;ns=10*r
 pair=r*(r-1)-z-tp
 if beta(ps,pcl)+beta(ns,ncl)>pair:return
 def heights(n,demand,other,noth):
  return [h for h in range(6)if demand>=h and comb(h,2)+beta(demand-h,n-1)+beta(other,noth)<=pair]
 hp=heights(pcl,ps,ns,ncl);hn=heights(ncl,ns,ps,pcl)
 C=[];mass={}
 for v,n,hs in [(1,pcl,hp),(-1,ncl,hn),(2,a,[0]),(-2,b,[0]),(0,99-2*m-11+a+b,[0])]:
  if not n:continue
  mass[v]=n
  for q in range(1<<r):
   if q.bit_count()not in hs:continue
   if v==1 and any((q&1<<j) and (adj[j]&q) for j in range(r)):continue
   if any((adj[j]&q).bit_count()>(1 if (q>>j)&1 else 2) for j in range(r)):continue
   C.append((v,q))
 return C,mass
def table(m,a,b,adj,fixed=None):
 ca=cats(m,a,b,adj)
 if not ca:return
 C,mass=ca;Y={k:i for i,k in enumerate(C)};V={};sz=len(C);E=[]
 for i,(v,q) in enumerate(C):
  for j,(w,t)in enumerate(C[:i+1]):
   meet=q&t
   if meet.bit_count()>1 or (v==w==1 and meet):continue
   if fixed is not None and (not fixed[i]or not fixed[j]or(i==j and fixed[i]==1)):continue
   E.append((i,j))
 ne=len(E);co=[];be=[]
 def row(dic,b):
  co.append({k:v for k,v in dic.items() if v});be.append(b)
 for v,n in mass.items():row({i:1 for i,(w,q)in enumerate(C)if v==w},n)
 for p in range(r):
  for v,ds in ((1,4-adj[p].bit_count()),(-1,10)):
   row({i:1 for i,(w,q)in enumerate(C)if (q>>p)&1 and v==w},ds)
 for p,j in combinations(range(r),2):
  row({i:1 for i,(v,q)in enumerate(C)if q>>p&1 and q>>j&1},2-(adj[p]>>j&1)-(adj[p]&adj[j]).bit_count())
 for i,(v,q)in enumerate(C):
  if fixed is not None:row({i:1},fixed[i])
  for k in range(2+r):
   dr=[14-q.bit_count(),-4*v-2-q.bit_count(),*(2-(q>>p&1)-(adj[p]&q).bit_count()for p in range(r))][k]
   V={i:-dr}
   for e,(l,j)in enumerate(E):
    if i not in(l,j):continue
    w,t=C[l if i==j else j]
    V[sz+e]=[1,w,*(t>>p&1 for p in range(r))][k]
   row(V,0)
 return C,co,be,sz+ne
def verify(certs):
 seen=set(); small=set()
 for m in range(5,23):
  for a in range((m-5)//2+1):
   for b in range((m+11)//2+1):
    for t in range(1,6):
     if beta(20-2*t,m-2*a-5)+beta(2*t,5)+beta(50,m+11-2*b)>20-t:continue
     for adj in graphs(t):
      tab=table(m,a,b,adj)
      if tab is None:continue
      C,co,rhs,n=tab;k=json.dumps([m,a,b,adj],separators=(',',':'));seen.add(k)
      raw=certs[k];assert len({j for j,w in raw})==len(raw) and all(type(j)==int and type(w)==int and w and 0<=j<len(rhs) for j,w in raw)
      price=[0]*n;B=sum(rhs[i]*w for i,w in raw)
      for i,w in raw:
       for j,c in co[i].items():price[j]+=w*c
      assert min(price)>=0 and B<0
      small.add((m,a,b,t,tuple(sorted(y.bit_count()for y in adj))))
      print('PASS',k,'rows/vars',len(co),n,'price',B,'nonzero',len(raw))
 assert set(certs)==seen and len(seen)==5
 print('PASS bounded roots s<=22: exactly 5 feasible preliminary nonempty-edge labeled graph orbits, all excluded')
if __name__=='__main__':verify(json.loads(Path(__file__).with_name('cert.json').read_text()))
