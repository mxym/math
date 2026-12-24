from itertools import combinations
from math import prod,isqrt
def positive_roots(typ):
 # Simple-root coordinates. In types D,E the last simple root is the extra leaf.
 n=int(typ[1:]);edges=[(i,i+1)for i in range(n-2 if typ[0]!='A'else n-1)]
 if typ[0]!='A':edges.append((1 if typ[0]=='D'else 2,n-1))
 gram=[[2 if i==j else -int((i,j)in edges or (j,i)in edges)for j in range(n)]for i in range(n)]
 def inp(x,y):return sum(a*c*b for a,row in zip(x,gram)if a for c,b in zip(row,y)if c and b)
 R={tuple(int(k==i)for k in range(n))for i in range(n)};Q=list(R)
 while Q:
  z=Q.pop()
  for i,row in enumerate(gram):
   d=sum(u*v for u,v in zip(row,z))
   if d>=0:continue
   p=list(z);p[i]-=d;p=tuple(p)
   if p not in R:R.add(p);Q.append(p)
 return sorted(R),inp
def cap(typ,target):
 R,inp=positive_roots(typ);n=len(R)
 # Enumerate candidate subsets in increasing index order. A new positive pair sum
 # can agree with an old one only through four different roots; sharing a root gives equality.
 neighbors=[sum(1<<j for j in range(i+1,n)if inp(R[i],R[j])>=0)for i in range(n)]
 ids={};pairs=[]
 for a in R:
  row=[]
  for b in R:
   v=tuple(x+y for x,y in zip(a,b));row.append(1<<ids.setdefault(v,len(ids)))
  pairs.append(row)
 nodes=0;best=0
 def scan(S,C,used):
  nonlocal nodes,best
  nodes+=1;best=max(best,len(S))
  if len(S)>=target:return True
  while len(S)+C.bit_count()>=target:
   f=C&-C;C^=f;i=f.bit_length()-1
   b=0
   for j in S:b|=pairs[i][j]
   if not used&b and scan(S+(i,),C&neighbors[i],used|b):return True
  return False
 assert not scan((),(1<<n)-1,0)
 print('Sidon acute',typ,n,'no size',target,'search nodes',nodes)
 return target-1
def types(n):
 T=sorted([(j,'A'+str(j),j+1)for j in range(1,n+1)]+[(j,'D'+str(j),4)for j in range(4,n+1)]+[(6,'E6',3),(7,'E7',2),(8,'E8',1)])
 def rec(left,off):
  if not left:yield []
  for i in range(off,len(T)):
   if T[i][0]>left:break
   for v in rec(left-T[i][0],i):yield [T[i]]+v
 yield from rec(n,0)
def run():
 caps={'A1':1,'A2':2,**{typ:cap(typ,u+1)for typ,u in [('A5',6),('A6',7),('D4',5),('E6',11)]}}
 TT=list(types(22));assert len(TT)==5713
 for k in (0,1,2):
  target=49*3**(1+2*k);alive=[]
  for t in TT:
   d=prod(x[2]for x in t);s=sum(x[2]%3==0 for x in t)
   if d%target or isqrt(d//target)**2!=d//target:continue
   if 22-s>21-2*k-2*any(x[1]=='A2'for x in t):continue
   names=tuple(x[1]for x in t)
   M=sum((caps[x]if k==0 else {'A2':2,'A6':10}[x])for x in names)
   alive.append(M);print('k / rank-two mod-3 loss / upper bound / components:',k,s,M,' '.join(names))
  assert (len(alive),max(alive,default=0))==[(9,30),(1,30),(0,0)][k]
if __name__=='__main__':run()
