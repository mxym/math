from fractions import Fraction as F
from itertools import combinations,product,permutations
from math import lcm
from functools import lru_cache
n=12
edgs=list(combinations(range(3),2))
def graph(sig):
 k={3:3,6:4}[len(sig)];n=4*k;edgs=list(combinations(range(k),2));e=set()
 for i in range(0,n,2):e.add((i,i+1))
 for (i,j),z in zip(edgs,sig):
  ty=z//4
  for s,u,w,v in product(range(2),repeat=4):
   if (ty and s!=w)or ((s==w)==bool(ty) and (u^v)==(z//2%2 if s==0 else z%2)):
    e.add((4*i+2*s+u,4*j+2*w+v))
 return e
def translate(x,p,fr,flip):
 # Interpret each block under a common sign reversal, swaps within its edges,
 # and permutation of the three representations.
 q=graph(x);a=lambda u,v:int(tuple(sorted((u,v)))in q);v=[]
 for i,j in edgs:
  ty=x[edgs.index(tuple(sorted([p[i],p[j]])))]//4;d=[]
  for s in (0,1):
   b=s if ty else s^1
   r0=4*p[i]+2*(s^flip)+fr[2*i+s];r1=4*p[j]+2*(b^flip)+fr[2*j+b]
   d.append(1-a(r0,r1))
  v.append(4*ty+2*d[0]+d[1])
 return tuple(v)
def reps():
 seen=set();rep=[]
 for x in product(range(8),repeat=3):
  if x in seen:continue
  orb={translate(x,p,fr,f)for p in permutations(range(3))for fr in product(range(2),repeat=6)for f in range(2)}
  assert x in orb and not seen&orb;seen|=orb;rep.append(x)
 assert len(seen)==512 and len(rep)==10;return rep
def invert(M):
 n=len(M);T=[[F(v)for v in a]+[F(i==j)for j in range(n)]for i,a in enumerate(M)]
 for i in range(n):
  j=next((j for j in range(i,n)if T[j][i]),None)
  if j is None:return None
  T[i],T[j]=T[j],T[i];a=T[i][i];T[i]=[v/a for v in T[i]]
  for j in range(n):
   if j!=i and T[j][i]:
    a=T[j][i];T[j]=[u-a*v for u,v in zip(T[j],T[i])]
 return [a[n:]for a in T]
def model(x):
 if isinstance(x,str):
  assert x in ('shared0','shared4')
  k=int(x[-1]);n=11;panels=((0,1,2,3),(0,4,5,6),(7,8,9,10));ed=set()
  for P in panels:
   for i in (0,2):ed.add(tuple(sorted((P[i],P[i+1]))))
  for t in [(1,5,6),(4,2,3)]:
   for i,j in combinations(t,2):ed.add(tuple(sorted((i,j))))
  tmp=graph((k,0,0))
  for P in panels[:2]:
   for i,j in product(range(4),repeat=2):
    if (i,4+j)in tmp:ed.add((P[i],panels[2][j]))
 else:n={3:12,6:16}[len(x)];ed=graph(x)
 q=lambda i,j:tuple(sorted([i,j]))in ed
 H=[[22 if i==j else -5 if q(i,j)else 4 for j in range(n)]for i in range(n)]
 G=[[22 if i==j else 1 if q(i,j)else 8 for j in range(n)]for i in range(n)]
 J=[]
 for i in range(n):
  I=J+[i];V=invert([[H[a][b]for b in I]for a in I])
  if V:J=I
 V=invert([[H[a][b]for b in J]for a in J]);D=lcm(*(v.denominator for row in V for v in row));V=[[int(v*D)for v in row]for row in V]
 cube=[(i,j,k) for i,j,k in combinations(range(n),3)if q(i,j)and q(i,k)and q(j,k)]
 B=[]
 for w in range(1<<len(J)):
  y=[9*((w>>i)&1)-2 for i in range(len(J))];z=[sum(a*b for a,b in zip(row,y))for row in V]
  v=[sum(H[j][i]*a for j,a in zip(J,z))for i in range(n)]
  if not all(a in (-2*D,7*D)for a in v):continue
  e=sum(a*b for a,b in zip(y,z))
  if e>28*D:continue
  b=sum((a==7*D)<<i for i,a in enumerate(v));c=99 if e<=D else min(99,27*D//(e-D))
  if not c:continue
  ok=True
  for I in cube:
   if not all(b>>i&1 for i in I):continue
   pr=[18+7*(b>>i&1)-sum(G[j][i]for j in I)for i in range(n)]
   if not all(a in(1,8)for a in pr)and pr not in G:ok=False;break
  if ok:B.append((b,c))
 return G,B

