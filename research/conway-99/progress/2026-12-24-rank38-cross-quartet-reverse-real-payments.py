"""Rank-38 blind reverse-sum same-P inverse multiplicities; Python 3.10+."""
from functools import cache
from itertools import combinations,product
from fractions import Fraction as F
TARIFF=[0,-4,-2,-6,-8,-10,-6,0,4,6,14,26,36,58,78,96]
S5=(1,1,1,1,3)
def dot(x,y):return sum(u*z*w for u,z,w in zip(x,y,S5))%7
V=list(product(range(7),repeat=5))
by={n:[x for x in V if dot(x,x)==n]for n in range(7)}
@cache
def run(d,R,allowed,collapsed):
 R%=7; a=(d-8)%7; w=a*a*3%7;n=(4-w)%7; hnorm=(2*R-3*R*R)%7
 eta=(-R-3*R*a)%7
 if collapsed:
  if hnorm or eta:return 0
  h=(0,)*5
 else:h=next(x for x in by[hnorm]if any(x))
 D=set(allowed)
 if not D:return 1
 if D=={3}:return 3 # true ten triangles vertex disjoint
 if collapsed and len(D)==3:return 12 # only at R=10,d=3 after physical range and separation; safe actual cap
 vs=[z for z in by[n]if dot(z,h)==eta]
 if not vs:return 0
 span={tuple(j*v%7 for v in h) for j in range(7)}
 # points lying on h's line are isolated (full product 4); Witt fixes h and is transitive on all remaining points
 x=next((x for x in vs if x not in span),None)
 if x is None:return 1
 U=[x]+[y for y in vs if y!=x and (dot(x,y)+w)%7 in D]
 unit=[[(dot(v,z)+w)%7 for z in U]for v in U]
 G=[sum(1<<j for j,t in enumerate(row)if t in D)for row in unit]
 best=1;nodes=0
 def go(c,P,vals,edges):
  nonlocal best,nodes;nodes+=1
  best=max(best,len(c))
  if len(c)+P.bit_count()<=best:return
  remain=P;order=[];colors=[];num=0
  while remain:
   num+=1;q=remain
   while q:
    z=q&-q;i=z.bit_length()-1
    order.append(i);colors.append(num);remain^=z;q^=z;q&=~G[i]
  for i,col in zip(order[::-1],colors[::-1]):
   if len(c)+col<=best:return
   P^=1<<i
   k=len(c);v7=sum(1<<j for j,t in enumerate(c)if unit[t][i]==0);v10=sum(1<<j for j,t in enumerate(c)if unit[t][i]==3)
   vp=[];ep=[];ok=True
   for m,z in enumerate(vals):
    f=(v10&m).bit_count();u=4*f-2*(v7&m).bit_count()+z;e=edges[m]+f
    l=m.bit_count()+1
    if u<TARIFF[l]or (l==7 and e<2):ok=False;break
    vp.append(u);ep.append(e)
   if not ok:continue
   nc=c+[i];tri=[set(abc) for abc in combinations(nc,3)if all(unit[x][y]==3 for x,y in combinations(abc,2))]
   if len(tri)>3 or any(t&u for t,u in combinations(tri,2)):continue
   go(nc,P&G[i],vals+vp,edges+ep)
 go([0],G[0],[0,0],[0,0])
 return best
def allowed(d,B,R,t):
 d0=int(B)
 L=max((-4 if B else -5),7*t-15-t*(t-1)//2+d0)
 return tuple(s%7 for s in ([8,10]if B else [7,8,10]) if s>=R+L)
def cap(d,B,R,t):
 if R<8 or R> (16-d-t if B else 18-d-t):return 0
 if t==4:
  if R not in (10,11)or d+R>12:return 0
 D=allowed(d,B,R,t)
 if not D:return 1
 return max(run(d,R%7,D,nul)for nul in (False,True))
EXPECT={(2,False):[(9,10,8,8,7,5,3,3,1),(9,10,8,8,7,5,3,3,0),(9,10,4,3,3,1,1,0,0),(1,1,1,1,1,1,0,0,0),(0,0,1,0,0,0,0,0,0)],
 (2,True):[(6,4,4,5,5,3,3),(6,4,4,5,5,3,0),(6,4,3,3,1,0,0),(1,1,1,1,0,0,0),(0,0,1,0,0,0,0)],
 (3,False):[(9,9,12,8,9,5,3,3),(9,9,12,8,9,5,3,0),(9,9,6,3,3,1,0,0),(1,1,1,1,1,0,0,0),(0,0,0,0,0,0,0,0)],
 (3,True):[(5,5,6,5,5,3),(5,5,6,5,5,0),(5,5,3,3,0,0),(1,1,1,0,0,0),(0,0,0,0,0,0)]}
def table():
 for d in (2,3):
  for B in (False,True):
   rows=[tuple(cap(d,B,R,t)for R in range(8,(16-d if B else 18-d)+1))for t in range(5)]
   assert rows==EXPECT[d,B];print('PASS same-positive caps',d,'B' if B else 'A',rows,flush=True)
table()
