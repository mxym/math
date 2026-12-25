from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from functools import lru_cache
pc=int.bit_count
bits=lambda I:sum(1<<j for j in I)
def inds(a):
 while a:
  l=a&-a;a-=l;yield l.bit_length()-1
# columns of the all-rank C8 mother.
Y=(43,149,101,89,86,202,178,172);X=tuple(bits(j for j,b in enumerate(Y)if b>>i&1)for i in range(8))
def C8(d):return tuple(bits((i,j))for i,j in combinations(range(8),2)if pc(d[i]&d[j])==1)
EX=C8(X);EY=C8(Y);assert len(EX)==len(EY)==8
@lru_cache(None)
def aut():
 s=[]
 for p in permutations(range(8)):
  q=[bits(p[i]for i in inds(b))for b in Y]
  if set(Y)==set(q):s.append((p,tuple(Y.index(x)for x in q)))
 return s
def pa(a,p):return bits(p[i]for i in inds(a))
def pat(k):
 R=[bits(s)for s in combinations(range(8),8-k)];seen=set();s=aut()
 for c,d in product(R,repeat=2):
  if(c,d)in seen:continue
  seen.update((pa(c,p),pa(d,q))for p,q in s)
  yield c,d
@lru_cache(None)
def lists(q,m,side):
 ps=(EX,EY)[side];A=tuple([0]+[1<<i for i in range(8)]+list(ps));c=Counter({i:z for i,z in enumerate(q)if z})
 def rec(m,i,c):
  if not m:
   if not c:yield ()
   return
  if sum(c.values())>2*m or any(y>m for y in c.values()):return
  for j in range(i,len(A)):
   z=A[j]
   if any(not c[t]for t in inds(z)):continue
   dd=c.copy()
   for t in inds(z):
    dd[t]-=1
    if not dd[t]:del dd[t]
   for t in rec(m-1,j+int(pc(z)==2),dd):yield(z,)+t
 return tuple(rec(m,0,c))
def choose(d,c,N,x,m,side):
 Q=[int(i==x)if c>>i&1 else 2-pc(d&N[i])for i in range(8)]
 if min(Q)<0:return ()
 return tuple(tuple(sorted(z,key=lambda y:(pc(y),y)))for z in lists(tuple(Q),m,side))
def raw(k):
 m=k-3
 for c,d in pat(k):
  for a,b in product(inds(c),inds(d)):
   for aa in choose(d,c,X,a,m,0):
    for b0 in choose(c,d,Y,b,m,1):
     if tuple(map(pc,aa))!=tuple(map(pc,b0)):continue
     for bb in sorted(set(permutations(b0))):
      if any(pc(x)!=pc(y)for x,y in zip(aa,bb)):continue
      zz=list(zip(aa,bb))
      if zz!=sorted(zz,key=lambda p:((pc(p[0]),p[0],p[1]))):continue
      if any(pc(x&y)+pc(u&v)>2 for (x,u),(y,v)in combinations(zz,2)):continue
      if any(sum(x>>i&u>>j&1 for x,u in zz)>2-(X[i]>>j&1)for i,j in product(range(8),repeat=2)):continue
      yield c,d,a,b,tuple(zz)
def ex(c,d,a,b,Z):
 # cx,dy paired shores, negative edge a-U+, b-U-.
 m=len(Z); A=255^c;B=255^d
 L=tuple(sum(bool(z[side]&(1<<e))<<j for j,z in enumerate(Z)).bit_length()-1 for side,e in((0,a),(1,b)));la,lb=L
 # Count of common positives outside K for each pair of literal negatives.
 d0={};d1=[{},{}];d2=[{},{}]
 for i,j in combinations(range(m),2):
  h=1+int(lb in(i,j))-pc(A&Z[i][0]&Z[j][0]);w=1+int(la in(i,j))-pc(B&Z[i][1]&Z[j][1])
  if h!=w or not 0<=h<=2:return
  d0[i,j]=h
 for side,shore,other,vertex,N,end,l,old in ((0,c,B,a,X,a,la,1),(1,d,A,b,Y,b,lb,0)):
  for i,j in combinations(inds(shore),2):
   nb=N[i]&N[j];h=1+int(end in(i,j))-pc(other&nb)
   if not 0<=h<=2-pc(nb):return
   if h:d2[side][bits((i,j))]=1
  for u in range(m):
   for x in inds(shore):
    edge=bool(Z[u][side]>>x&1)
    if edge!=(u==l and x==end):return
    need=1 if edge or (u!=l and x!=end)else 2
    h=need-pc(other&Z[u][old]&N[x])
    if not 0<=h<=2:return
    if h:d1[side][u,x]=h
 two=[tuple(d2[v])for v in range(2)]
 if len(two[0])!=len(two[1]):return
 if sum(d0.values())+sum(d1[0].values())+len(two[0])!=13-m:return
 for perm2 in permutations(two[1]):
  hi=list(zip(two[0],perm2))
  if any(x==u or y==v for x,y in hi for u,v in Z if pc(u)==2):continue
  # Choose medium positive parent pairs by U and compatible row/column degrees.
  opts=[]
  for j in range(m):
   xl=[i for (u,i),v in d1[0].items()if u==j for _ in range(v)]
   yl=[i for (u,i),v in d1[1].items()if u==j for _ in range(v)]
   if len(xl)!=len(yl):break
   opts.append(sorted({tuple(sorted(zip(xl,p)))for p in permutations(yl)}))
  if len(opts)!=m:continue
  for pp in product(*opts):
   c2=Counter((i,j)for xx,yy in hi+list(Z)for i in inds(xx)for j in inds(yy))
   c2.update((i,j)for ll in pp for i,j in ll)
   if any(v>2-(X[i]>>j&1)for (i,j),v in c2.items()):continue
   neg=list(Z);pos=[(0,0,bits((i,j)))for(i,j),v in d0.items()for _ in range(v)]+[(1<<x,1<<y,1<<j)for j,op in enumerate(pp)for x,y in op]+[(x,y,0)for x,y in hi]
   yield tuple(pos)
def mother(c,d,a,b,Z,P):
 m=len(Z);n=16+m+len(P);Nb=list(x<<8 for x in X)+list(Y)+[0]*(m+len(P))
 for j,(x,y,z)in enumerate([(x,y,0)for x,y in Z]+list(P),16):
  q=x|(y<<8)|(z<<16);Nb[j]=q
  for i in inds(q):Nb[i]|=1<<j
 return tuple(Nb)
def cgood(N):return not any(pc(N[i]&N[j])>2-(N[i]>>j&1)for i,j in combinations(range(len(N)),2))
