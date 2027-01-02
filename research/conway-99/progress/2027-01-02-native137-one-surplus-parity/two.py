from itertools import combinations,product,combinations_with_replacement as cwr
from collections import Counter,defaultdict
class m:
 P=((0,1),(1,2));L=(1,3,4,1,3,1,1,0)
 @staticmethod
 def cells(x,y):return [(x&k).bit_count()+(y&k).bit_count() for k in (3,6)]
 @staticmethod
 def trans(H):return tuple(sum((v>>i&1)<<j for j,v in enumerate(H)) for i in range(3))
def strips(e,typex):
 L=m.L if not typex else (1,3,4,1,3,1,1,0)
 n=2*e-1;r=14-n
 E=m.P+tuple((j,j+1) for j in range(3,n,2))
 pairs=[(x,y) for x,y in cwr(range(7),2) if max(m.cells(x,y))<=2]
 D=defaultdict(list)
 for core in product(range(7),repeat=3):
  if any(core.count(i)>L[i] for i in range(7)):continue
  if max(sum([m.cells(core[a],core[b]) for a,b in m.P],[]))>2:continue
  for ex in cwr(pairs,e-2):
   ma=core+sum(ex,())
   if any(ma.count(i)>L[i] for i in range(7)) or not typex and 0 not in ma:continue
   def pa(j,k):return sum(sorted((ma[a],ma[b]))==sorted((j,k)) for a,b in E)
   if any(pa(x,y)!=1 for x,y in ((1,1),(4,4))):continue
   if typex and (pa(0,1) or pa(0,4)):continue
   if not typex and (pa(0,1)!=1 or pa(0,4)):continue
   cs=[m.cells(ma[a],ma[b]) for a,b in E]
   if any(max(c)>2 for c in cs) or [sum(c[t]==0 for c in cs) for t in (0,1)]!=[1,2-typex]:continue
   # No cap reuse bound.
   J=6-sum(x&2!=0 for x in ma)
   if J>r or J<0:continue
   G=[0]*(3+n)
   def edge(a,b):G[a]|=1<<b;G[b]|=1<<a
   for a,b in E:edge(3+a,3+b)
   for a,b in m.P:edge(a,b)
   for i,v in enumerate(ma):
    for t in range(3):
     if v>>t&1:edge(t,3+i)
   if any((G[a]&G[b]).bit_count()>2-(G[a]>>b&1) for a,b in combinations(range(n+3),2)):continue
   D[core].append((cs,J,ma))
 return D
def go(e,d,D,G):
 n=2*e-1;r=14-n;u=2*(e*e-2*e+d);out=[];marks=Counter()
 for core,vecs in D.items():
  for a,b in product(vecs,G.get(m.trans(core),())):
   ca,j,A=a;cb,k,B=b;l=core[1]>>1&1
   known=sum(x==1 for h in ca+cb[2:] for x in h)
   for i in range(4*r+1):
    C=18*e-52+i-j-k+l; delta=u-C
    if delta<known:continue
    v2=14*(C-2*e*e+4*e+2)
    if v2<0 or v2==14 or v2 in (0,28) and max(abs(10-e-j+l),abs(10-e-k+l))>int(v2>0):continue
    marks['norm']+=1
    def cost(ma,j,k):
     old=0
     for t,val in enumerate(ma):
      if not(val&2):continue
      du=1+(t==1)
      if t==1:low=6-k
      else:low=2+du+k-r+int(t in [0,2])
      old+=max(val.bit_count(),low)-1
     return 3*j-i+old
    if max(cost(A,j,k),cost(B,k,j))>4*e-6:continue
    marks['center']+=1
    out.append((a,b,i,delta))
 return out,marks
