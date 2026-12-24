"""Exact rank-20 obstruction. Python 3.10+ standard library only; no solver, external data or numerical linear algebra."""
"""Rank-21 cutoff for the selected no-018, no-020, no-024 rank-42 face. Standard library."""
from math import lcm,isqrt,prod
def types(n):
 T=sorted([(j,'A'+str(j),j+1,j+1)for j in range(1,n+1)]+[(j,'D'+str(j),4,(4 if j%2 else 2))for j in range(4,n+1)]+[(6,'E6',3,3),(7,'E7',2,2),(8,'E8',1,1)])
 def f(left,off):
  if left==0:yield []
  for i in range(off,len(T)):
   if T[i][0]>left:break
   for t in f(left-T[i][0],i):yield [T[i]]+t
 yield from f(n,0)
def bipbound(n):
 best=0
 for a in range(1,n):
  b=n-a
  for m in range(a*b+1):
   q,r=divmod(m,b);s,t=divmod(m,a)
   if r*(q+1)*q+(b-r)*q*(q-1)<=a*(a-1) and t*(s+1)*s+(a-t)*s*(s-1)<=b*(b-1):best=max(best,m)
 return best

from functools import lru_cache
from collections import Counter
from math import isqrt,prod
@lru_cache(None)
def acap(n,k):
 m=0;g=3**k
 for a in range(1,(n+1)//2+1):
  b=n+1-a
  for u in range(a*b+1):
   h,r=divmod(u,b);q,s=divmod(u,a)
   if r*(h+1)*h+(b-r)*h*(h-1)<=g*a*(a-1) and s*(q+1)*q+(a-s)*q*(q-1)<=g*b*(b-1):m=max(m,u)
 return m
@lru_cache(None)
def dcap(n,k):
 m=0;g=3**k
 for a in range(n):
  b=n-a
  for u in range(n-1,n*(n-1)//2+1): # underlying simple edges, coarse connected condition
   if not b:continue
   q,r=divmod(2*u-a,b)
   if q<2 or q>n-1 or q==n-1 and r:continue
   if r*(q+1)*q+(b-r)*q*(q-1)>g*n*(n-1):continue
   m=max(m,u+(min(a,b)if k==0 else a))
 return m
@lru_cache(None)
def ccap(name,k):
 if name[0]=='A':return acap(int(name[1:]),k)
 if name[0]=='D':return 5 if name=='D4' and k==0 else dcap(int(name[1:]),k)
 n=int(name[1:]);return {6:11,7:15,8:36}[n]if not k else n*(n+1)//2
def chi(a,p):
 return 0 if not a%p else 1 if pow(a%p,(p-1)//2,p)==1 else -1
def cvol(T,p):
 # determinant character of nondegenerate quotient of reduced ADE bilinear space
 r=1
 for n,name,det,exp in T:
  if det%p:r*=det
  elif name[0]=='A':r*=n
  elif name=='E6'and p==3:r*=4  # D5 principal minor determinant four
  else:assert False
 return chi(r,p)
def ptest(T,p,k):
 names=[a[1]for a in T];s=sum(a[2]%p==0 for a in T);rank=20-s;d=21-2*k if p==3 else 20
 # station genuine 2D nonsingular 7 residual determinant QR => main20 det nonQR, E3 descends through k hyperbolic planes
 ambient=-1*(-1)**k if p==3 else -1
 force=('A2'in names)if p==3 else ('A6'in names)
 if rank>d-2*force:return False
 if rank==d and cvol(T,p)!=ambient:return False
 if force and rank==d-2 and cvol(T,p)!=ambient*chi(-1,p):return False
 return True

from math import gcd,lcm
def factors(n):
 r=Counter();i=2
 while i*i<=n:
  while n%i==0:n//=i;r[i]+=1
  i+=1
 if n!=1:r[n]+=1
 return r
def factors_H(t):
 # invariant elementary cyclic p-powers of H*/H; D_even gives two cyclic 2 factors
 P={}
 for n,name,d,x in t:
  for v in ([2,2]if d==4 and x==2 else [d]):
   for p,o in factors(v).items():P.setdefault(p,[]).append(o)
 return P

from fractions import Fraction as F
from functools import reduce
@lru_cache(None)
def val_u(x,p):
 n,d=x.numerator,x.denominator;v=0
 while n%p==0:n//=p;v+=1
 while d%p==0:d//=p;v-=1
 m=8 if p==2 else p
 return v,(n*pow(d,-1,m))%m
@lru_cache(None)
def hilb(x,y,p):
 vx,a=val_u(F(x),p);vy,b=val_u(F(y),p)
 if p==2:return (-1)**(((a-1)//2*((b-1)//2)+vx*((b*b-1)//8)+vy*((a*a-1)//8))%2)
 return chi(-1,p)**(vx*vy%2)*chi(a,p)**(vy%2)*chi(b,p)**(vx%2)
@lru_cache(None)
def dg(name):
 n=int(name[1:])
 if name[0]=='A':return tuple(F(i+1,i)for i in range(1,n+1))
 if name[0]=='D'or name=='E8':return (F(1),)*n
 # A_(n-1) chain plus its branch leaf; final pivot det E_n/det A_(n-1)
 return tuple(F(i+1,i)for i in range(1,n))+(F(3 if n==6 else 2,n),)
@lru_cache(None)
def ht(names,p):
 diag=sum((dg(z)for z in names),());d=F(1);h=1
 for a in diag:h*=hilb(d,a,p);d*=a
 return h
def hh(names,detH,a,b,c):
 g=a*c-b*b
 for p in {2,3,7,*factors(detH)}:
  u=F(7,3)*a;v=F(7*g,3*a)
  if ht(names,p)*hilb(u,v,p)*hilb(detH,g,p)!=(-1 if p in (3,7)else 1):return False
 return True

def fullbforms(T,k):
 n=prod(a[2]for a in T);sc=F(3**1,3**(2*k));exp=21*lcm(*(x[3]for x in T));P=factors_H(T)
 if (n*sc).denominator!=1:return
 N=int(n*sc)
 for u in range(1,isqrt(N//363)+1):
  if N%(u*u):continue
  g=N//(u*u)
  if any(p not in(3,7)and factors(g)[p]>sum(sorted(v,reverse=True)[:2])for p,v in P.items()):continue
  for a in range(22,isqrt(4*g//3)+1,2):
   if a==24:continue
   for b in range(a//2+1):
    c,r=divmod(g+b*b,a)
    if r or c<a or c%2 or c==24 or a+c-2*b==24:continue
    if exp%(g//gcd(gcd(a,b),c)):continue
    yield a,b,c


expected=[
 {('A1','A2','A2','A3','A4','E8'),('A2','A2','A2','A3','A3','E8')},
 {('A1','A2','A2','A2','A3','A4','E6'),('A1','A2','A2','A2','A3','A10'),('A2','A2','A2','A2','A3','A3','E6')},set()]
TS=list(types(20));assert len(TS)==3058
for k in range(3):
 W=set();ct=Counter()
 for T in TS:
  nn=tuple(z[1]for z in T);dh=prod(t[2]for t in T)
  if nn==('A20',)or not ptest(T,3,k)or not ptest(T,7,k)or sum(ccap(x,k)for x in nn)<32:continue
  ct['prime-cap']+=1
  if F(3*dh,3**(2*k))<363:continue
  ct['Hermite']+=1
  if any(hh(nn,dh,*s)for s in fullbforms(T,k)):W.add(nn)
 print('k, prime-cap, determinant size, binary genus:',k,ct['prime-cap'],ct['Hermite'],len(W))
 assert (ct['prime-cap'],ct['Hermite'])==[(179,62),(296,110),(23,1)][k]and W==expected[k]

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

for typ,t in [('D4',6),('E6',12),('E7',16)]:cap(typ,t)

from itertools import combinations
from functools import lru_cache
from collections import Counter
def ccolor(typ,target):
 R,inp=positive_roots(typ);n=len(R);adj=[sum(1<<j for j in range(i+1,n)if inp(R[i],R[j])>=0)for i in range(n)]
 sums=[[tuple(x+y for x,y in zip(a,b))for b in R]for a in R]
 bits=tuple(sum(1<<j for j in range(1<<(target-1))if j>>k&1)for k in range(target));FULL=(1<<(1<<(target-1)))-1
 @lru_cache(None)
 def allows(a,b,c,d):
  # XOR of roots a,b vs c,d distinguishes parity-odd cases; also sums 2 vs 0 differ
  return (bits[a]^bits[b]^bits[c]^bits[d])|(bits[a]&bits[b]&~bits[c]&~bits[d])|(bits[c]&bits[d]&~bits[a]&~bits[b])
 ct=Counter()
 def rec(S,C,legal):
  ct['nodes']+=1
  if len(S)==target:return S
  while len(S)+C.bit_count()>=target:
   bit=C&-C;C^=bit;i=bit.bit_length()-1;M=legal;m=len(S)
   for a,b,c in combinations(range(m),3):
    if sums[S[a]][i]==sums[S[b]][S[c]]:M&=allows(a,m,b,c)
    if sums[S[b]][i]==sums[S[a]][S[c]]:M&=allows(b,m,a,c)
    if sums[S[c]][i]==sums[S[a]][S[b]]:M&=allows(c,m,a,b)
    if not M:break
   if M:
    y=rec(S+(i,),C&adj[i],M)
    if y:return y
  return ()
 sol=rec((),(1<<n)-1,FULL)
 print('colored root target',typ,target,'witness',sol,dict(ct),flush=True);assert not sol and ct['nodes']==901

ccolor('E6',15)

import itertools
from itertools import combinations,product
from functools import lru_cache
from collections import Counter
def tobits(it):
 r=0
 for i in it:r|=1<<i
 return r
def bititer(x):
 while x:
  f=x&-x;yield f.bit_length()-1;x^=f
E=[]
for i,j in combinations(range(8),2):
 for a,b in product((-2,2),repeat=2):
  v=[0]*8;v[i]=a;v[j]=b;E.append(tuple(v))
for a in product((-1,1),repeat=8):
 if a.count(-1)%2==0:E.append(a)
n=len(E);idx={a:i for i,a in enumerate(E)};IP=[[sum(x*y for x,y in zip(a,b))//4 for b in E]for a in E];assert n==240
ref=[[idx[tuple(y-IP[i][j]*x for x,y in zip(a,b))]for j,b in enumerate(E)]for i,a in enumerate(E)]
G=[tobits(j for j,v in enumerate(row)if v in(0,1))for row in IP];F=[tobits(j for j,v in enumerate(row)if v==1)for row in IP];Z=[tobits(j for j,v in enumerate(row)if v==0)for row in IP];ALL=(1<<n)-1
def orbitreps(C,st):
 S=set(bititer(C));rr=[]
 while S:
  seed=min(S);S.remove(seed);q=[seed];rr.append(seed)
  while q:
   k=q.pop()
   for r in st:
    x=ref[r][k]
    if x in S:q.append(x);S.remove(x)
 return rr
seeds={}
def maxclqprefix(S,C,st):
 if len(S)>=3:seeds.setdefault(len(S),[]).append(tuple(S))
 for i in orbitreps(C,st):
  maxclqprefix(S+[i], C&F[i], [r for r in st if IP[r][i]==0])
maxclqprefix([0],F[0],list(bititer(Z[0])));print('maximal clique seed orbits upper census:',{k:len(v)for k,v in seeds.items()},flush=True)
ID={};ells=[]
ss=[[ID.setdefault(tuple(x+y for x,y in zip(a,b)),len(ID))for b in E]for a in E]
par=[[]for _ in ID]
for i in range(n):
 for j in range(i):
  if IP[i][j] in(0,1):par[ss[i][j]].append((i,j))
@lru_cache(None)
def fourterm(a,b):
 # conflicts (i,j) which cannot both be selected once a,b selected, due any pair-sum relation
 R=par[ss[a][b]].copy()
 t=tuple(x-y for x,y in zip(E[a],E[b]))
 for i,d in enumerate(E):
  x=idx.get(tuple(z-y for z,y in zip(d,t)))
  if x is not None:R.append((i,x))
 return [(i,j)for i,j in R if min(i,j)>=0 and len({a,b,i,j})==4 and IP[i][j]>=0]
def solve(S,TARGET):
 common=ALL;adj=ALL
 for a in S:common&=G[a];adj&=F[a]
 C=common&~adj;G0=G.copy()
 def step(k,u):
  for i,j in fourterm(*sorted((k,u))):
   G0[i]&=~(1<<j);G0[j]&=~(1<<i)
 for a,b in combinations(S,2):step(a,b)
 for a in S:C&=G0[a]
 cnt=0
 def dfs(s,C,g):
  nonlocal cnt;cnt+=1
  if len(s)>=TARGET:return True
  if C.bit_count()+len(s)<TARGET:return False
  col=[];ords=[];X=C;i=0
  while X:
   i+=1;Q=X
   while Q:
    f=Q&-Q;v=f.bit_length()-1;X^=f;Q&=~f&~g[v];col.append(i);ords.append(v)
  for v,b in reversed(list(zip(ords,col))):
   if b+len(s)<TARGET:return False
   N=C&g[v];C^=1<<v
   if N.bit_count()+1+len(s)<TARGET:continue
   gp=g.copy()
   for a in s:
    for i,j in fourterm(*sorted((a,v))):
     gp[i]&=~(1<<j);gp[j]&=~(1<<i)
   for a in s:N&=gp[a]
   N&=gp[v]
   if dfs(s+(v,),N,gp):return True
  return False
 res=dfs(S,C,G0);print('seed',S,'possible',res,'nodes',cnt,flush=True);return res
for k,ss0 in seeds.items():
 for S in ss0:
  if solve(S,20):raise Exception('20 found')

from itertools import product,combinations,permutations
from functools import lru_cache
from collections import Counter
def genmat(a,b,goal):
 pairs=list(combinations(range(a),2));opts=[]
 for col in product((-1,0,1),repeat=a):
  w=a-col.count(-1)
  if not w:continue
  res=sum(1<<(3*k+col[j]-col[i]+1)for k,(i,j)in enumerate(pairs)if col[i]>=0 and col[j]>=0)
  opts.append((w,res,col))
 opts.sort(reverse=True);rows=set();ct=Counter()
 def dfs(S,off,used,n):
  ct['nodes']+=1
  if len(S)==b:
   if n==goal and all(any(col[i]>=0 for col in S)for i in range(a)):rows.add(tuple(sorted(S)))
   return
  for j in range(off,len(opts)):
   w,u,r=opts[j]
   if n+w*(b-len(S))<goal:break
   if n+w+(b-len(S)-1)>goal or u&used:continue
   dfs(S+(r,),j if not u else j+1,used|u,n+w)
 for i,(w,u,r)in enumerate(opts):
  if r!=tuple(sorted(r,reverse=True))or r.count(0)>r.count(1):continue
  dfs((r,),next(j for j,p in enumerate(opts)if p[0]<=w),u,w)
 print('all with one normalized maximum column',a,len(rows),ct,flush=True)
 P=list(permutations(range(a)))
 @lru_cache(None)
 def go(col,pm,fl):return tuple((-1 if col[j]<0 else 1-col[j]if fl else col[j])for j in pm)
 def orb(r):return {tuple(sorted(go(col,pm,fl)for col in r))for pm in P for fl in (0,1)}
 R=[]
 while rows:
  x=min(rows);o=orb(x);R.append(min(o));rows-=o
 print('all color matrix orbits',a,len(R),flush=True)
 return R

def site_masks(A,s):
 b=len(A);a=len(A[0]);edges=[(i,j)for j,col in enumerate(A)for i,v in enumerate(col)if v>=0];nr=len(edges);idx={e:k for k,e in enumerate(edges)}
 vals=set()
 for t in product(range(3),repeat=a-1):
  u=(0,)+t;op=[]
  for j,col in enumerate(A):
   q=set()
   for v in range(3):
    yy=[((s*x+u[i]-v)%3,idx[i,j])for i,x in enumerate(col)if x>=0]
    if all(z<2 for z,k in yy):q.add(sum(z<<k for z,k in yy))
   op.append(q)
  for r in product(*op):vals.add(sum(r))
 return tuple(sorted(vals)),edges

U=[genmat(a,11-a,21)for a in(3,4,5)];assert list(map(len,U))==[0,0,5]
P=list(combinations(range(21),2))
proofs=[[86,141,180,203],[41,108,125,141],[42,62,101,121,141,180],[42,62,82,121,137,168],[42,130,134,149]]
for A,pp in zip(U[-1],proofs):
  ct=[site_masks(A,s)[0]for s in(1,-1)];ds=[];k=len(pp)//2
  for vv in ct:
   ds.append(min(sum((v>>P[j][0]&1)*(v>>P[j][1]&1)for j in pp)for v in vv))
  assert min(ds)>=k and 12*k>4*len(pp)
  print('A10 orbit, active sign cardinalities, minimum contacts, upper support:',list(map(len,ct)),ds,4*len(pp)//k)
print('No rank-20 high span at 32 partners on the specified face.')
