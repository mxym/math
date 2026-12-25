from itertools import product,combinations
from collections import Counter
import graphs as G
from exact import det
from fractions import Fraction as Fr
import json
from pathlib import Path
def screen(r):
 d=lambda i,j:r[G.idx[tuple(sorted((i,j)))]]if i!=j else 0
 if any(sorted((d(i,j),d(i,k),d(j,k)))==[7,8,10]for i,j,k in combinations(range(5),3)):return False
 if any(d(i,j)==d(k,l)==10 and all(d(a,b)==8 for a in(i,j)for b in(k,l))for(i,j),(k,l)in combinations(G.P,2)if len({i,j,k,l})==4):return False
 A=[[4402-587*d(i,j)for j in range(5)]for i in range(5)]
 if any(det([[A[i][j]for j in p]for i in p])<0 for s in range(1,6)for p in combinations(range(5),s)):return False
 if any(2*(sum(d(a,b)for a in(i,j)for b in(k,l))-d(i,j)-d(k,l))in(18,24)for(i,j),(k,l)in combinations(G.P,2)if len({i,j,k,l})==4):return False
 if any(d(i,j)==14 and sum(d(i,k)==d(j,k)==8 for k in range(5))>=3 for i,j in G.P):return False
 return True
def radius(G,b):
 # det [[G,b],[b^T,23]] / det(G) = residual squared radius; G bound PD.
 assert all(det([q[:k]for q in G[:k]])>0 for k in range(1,len(b)+1))
 return Fr(det([q+[e]for q,e in zip(G,b)]+[b+[23]]),det(G))
def price_rows(r):
 C=[];nt=[0,25,44,1,1]
 for c in product((-1,0,1),repeat=5):
  if any(c[i]*c[j]<0 and k<=11 for(i,j),k in zip(G.P,r)):continue
  for t in(1,2,3,4):
   x=[v+t-2 for v in c]
   if max(x)>1 or min(x)<-1:continue
   for s,u in ([(0,0)]if max(c)>0 else product(range(t+1),repeat=2)):
    a=[int(t==k)for k in range(5)]+[s,u,t*s,t*u,s*u]
    for v,w in zip(c,x):a.extend((int(v==1),int(v==-1),int(w==1),int(w==-1),s*(v==-1),u*(v==-1)))
    for i,j in G.P:a.extend((c[i]*c[j],x[i]*x[j]))
    Y=[s*s,u*u]
    for(i,j),k in zip(G.P,r):
     if k in(7,8):Y.append(int(x[i]==x[j]==1))
     if k==13:Y.append(-int(c[i]*c[j]<0))
     if k<=11:Y.append(-int(c[i]==c[j]==-1))
    C.append(a+Y)
 b=nt+[40,40,80,80,32]+[8,5,2,21,8,8]*5+sum(([13-z,23-z]for z in r),[])
 k=len(b);b+= [52,52]
 for z in r:
  if z in(7,8):b.append(1)
  if z==13:b.append(-1)
  if z<=11:b.append(-1)
 return C,b,[j>=k for j in range(len(b))]
def main():
 D=[r for r in G.grams()[0]if screen(r)];assert len(D)==82 and min(map(sum,D))==88
 g0=[[71,120,80,1,14],[120,226,160,0,28],[80,160,168,0,16],[1,0,0,1,0],[14,28,16,0,14]]
 assert radius(g0,[-19,-18,-16,-1,-2])==Fr(9819,1411) and Fr(25,2)*Fr(9819,1411)<87
 for w,ex in ((6,Fr(49926,6797)),(7,Fr(157350,22409))):
  g4=[[71,120,80,1],[120,226,160,4],[80,160,168,w],[1,4,w,1]]
  assert radius(g4,[-19,-18,-16,1])==ex and (25*ex)//2=={6:91,7:87}[w]
 H=[r for r in D if sum(r)<=91 and max(r)>11];assert H==[(8,8,8,8,10,10,8,8,10,13)]
 C,b,u=price_rows(H[0]);v=json.loads(Path(__file__).with_name('r13price.json').read_text())
 assert len(b)==len(v)and all(type(x)is int for x in v)and all(not k or x>=0 for k,x in zip(u,v))
 assert sum(x*y for x,y in zip(b,v))<0 and all(sum(x*y for x,y in zip(c,v))>=0 for c in C)
 print('PASS: 82 candidate five-point charts; sum radius at least 88. h0 budget 86; h4 degree-seven budget 87, degree-six budget 91. Unique long board excluded by strict integer price over',len(C),'columns. The pairwise-intersecting five-edge star and private-leaf argument excludes the remaining height-four cases.')
if __name__=='__main__':main()
