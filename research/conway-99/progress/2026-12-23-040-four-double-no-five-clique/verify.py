#!/usr/bin/env python3
"""All five-axis 4-double ordinary cliques: form the odd-site sign tables, then exact local codegree propagation. Standard library only."""
from itertools import combinations,product
from collections import Counter,deque
from functools import lru_cache
def quad_check():
 # Relabel the eight deficit rows to place the first two orthogonal balanced columns as follows.
 a,b=15,51
 C=[c for c in range(256) if c.bit_count()==4 and (a^c).bit_count()==(b^c).bit_count()==4]
 cnt=0; kinds=set()
 for c,d in product(C,repeat=2):
  if (c^d).bit_count()!=4:continue
  R=[sum(((col>>j)&1)<<i for i,col in enumerate((a,b,c,d))) for j in range(8)]
  special=[(t,sum(1-2*((x&t).bit_count()%2) for x in R)) for t in range(1,16)]
  special=[(t,k) for t,k in special if k]
  assert len(special)==1 and special[0][0].bit_count() in (3,4) and abs(special[0][1])==8
  assert len(set(R))==8
  kinds.add(special[0][0].bit_count());cnt+=1
 assert kinds=={3,4}
 print('8-row deficits checked',cnt,sorted(kinds))
def transform(F): # unnormalized Walsh transform (self-inverse up to n)
 a=list(F);step=1
 while step<len(a):
  for i in range(0,len(a),2*step):
   for j in range(i,i+step):
    x,y=a[j],a[j+step];a[j],a[j+step]=x+y,x-y
  step*=2
 return a
def histogram(F):
 w=transform(F);n=len(F)
 return tuple(q//n for q in w) if min(w)>=0 and all(q%n==0 for q in w) else None
@lru_cache(None)
def submasks(t):return tuple(s for s in range(t+1) if s&t==s)
def highchoices(F):
 """Given all proper Walsh coefficients determine every choice c at full support."""
 n=len(F); base=sum(F[:-1])
 for c in range((-base+24)%n-24,25,n):
  if histogram(F[:-1]+(c,)) is not None:yield c
def extend(f):
 k=len(f);n=2*k;g=list(f)+(k*[0])
 tri=[t for t in range(k,n) if t.bit_count()==3]
 quad=[t for t in range(k,n) if t.bit_count()==4]
 fifth=[t for t in range(k,n) if t.bit_count()==5]
 old={t for t in range(k) if t.bit_count()==3 and f[t]}
 def level3(i):
  if i==len(tri):
   yield from level4(0,[t for t in quad if not any(x&t==x for x in old)])
   return
  t=tri[i]
  yield from level3(i+1)
  if any((x&t).bit_count()>=2 for x in old):return
  old.add(t)
  for v in (-8,8):g[t]=v;yield from level3(i+1)
  g[t]=0;old.remove(t)
 def level4(i,U):
  if i==len(U):yield from level5(0);return
  t=U[i]
  for v in (-8,8):g[t]=v;yield from level4(i+1,U)
  g[t]=0
 def level5(i):
  if i==len(fifth):
   if n==64:
    for c in highchoices(tuple(g)):
     g[-1]=c
     yield tuple(g)
    g[-1]=0
   elif histogram(g) is not None:yield tuple(g)
   return
  t=fifth[i]
  for c in highchoices(tuple(g[s] for s in submasks(t))):
   g[t]=c;yield from level5(i+1)
  g[t]=0
 yield from level3(0)
@lru_cache(None)
def actions(n):
 h=n.bit_length()-1
 flips=[tuple(x^(1<<i) for x in range(n)) for i in range(h)]
 swaps=[tuple(x if ((x>>i)^(x>>(i+1)))&1==0 else x^(3<<i) for x in range(n)) for i in range(h-1)]
 return flips+swaps
def orbits(L):
 todo={histogram(f):f for f in L};reps=[]
 assert None not in todo
 while todo:
  H=next(iter(todo));reps.append(todo[H]);U={H};stack=[H]
  while stack:
   y=stack.pop();todo.pop(y,None)
   for a in actions(len(y)):
    z=tuple(y[i] for i in a)
    if z not in U:U.add(z);stack.append(z)
 return reps
def search(H):
 v=[x for x,n in enumerate(H) for _ in range(n)];h=5;J=range(24);K=range(h)
 opts=[]
 for s in J:
  pool=[t for t in J if (v[s]^v[t]).bit_count()>=h-1];O=[]
  for l in range(0,min(14,len(pool))+1,2):
   for S in combinations(pool,l):
    k=tuple(2-l//2+sum(not ((v[s]^v[t])>>i&1) for t in S) for i in K)
    if all(0<=x<=2 for x in k) and sum(k)+l<=14:O.append((frozenset(S),k))
  opts.append(O)
 Q={}
 for s,t in combinations(J,2):
  Q[s,t]=[];Q[t,s]=[0]*len(opts[t])
  for i,(A,k) in enumerate(opts[s]):
   mask=0
   for j,(B,l) in enumerate(opts[t]):
    if (t in A)!=(s in B):continue
    occupied=len(A&B)+sum(max(0,k[z]+l[z]-2) for z in K if not ((v[s]^v[t])>>z&1))
    if occupied>2-int(t in A):continue
    mask|=1<<j;Q[t,s][j]|=1<<i
   Q[s,t].append(mask)
 cnt=Counter();hit=[]
 def dfs(U,queue):
  cnt['node']+=1
  while queue:
   t=queue.pop()
   for s in J:
    if s==t:continue
    w=U[s];V=0
    while w:
     x=w&-w;w-=x
     if Q[s,t][x.bit_length()-1]&U[t]:V|=x
    if U[s]!=V:
     if V==0:return
     queue.add(s);U[s]=V
  if all(x.bit_count()==1 for x in U):
   cnt['assign']+=1
   R=[O[x.bit_length()-1] for O,x in zip(opts,U)]
   for i in K:
    t=[sum(k[i] for s,(S,k) in enumerate(R) if ((v[s]>>i)&1)==j) for j in range(2)]
    if t[0]!=t[1] or t[0] not in (8,10,12,14,16):return
   cnt['deg']+=1
   hit.append([x.bit_length()-1 for x in U])
   return
  s=min((s for s in J if U[s].bit_count()>1),key=lambda x:U[x].bit_count())
  w=U[s]
  while w:
   x=w&-w;w-=x;V=U[:];V[s]=x;dfs(V,{s})
 dfs([(1<<len(O))-1 for O in opts],set(J))

 return opts,cnt,hit
def negative(G):
 # Fraction-free Schur elimination. A negative pivot, or a zero diagonal
 # with a nonzero off-diagonal, proves that the quadratic form is indefinite.
 n=len(G);d=1
 for x in range(n):
  u=G[x][x]
  if u<0:return True
  if u==0:
   if any(G[x][y]!=0 for y in range(x+1,n)):return True
   continue
  for j in range(x+1,n):
   for k in range(j,n):
    z=u*G[j][k]-G[x][j]*G[x][k]
    v,r=divmod(z,d);assert r==0
    G[j][k]=G[k][j]=v
  d=u
 return False
def certificate(v,R):
 # Basis first 24 individual vertices; then (sum of +2 sites, sum of -2 sites) for each axis.
 J=range(24);K=range(5);rows=range(34);q=[1]*24+[2]*10
 A=[[0]*34 for _ in rows]; V=[[1 if x>>i&1 else -1 for i in K] for x in v]+[[4*(1-2*j) if i==x else 0 for x in K] for i in K for j in range(2)]
 for s,(N,k) in enumerate(R):
  for t in N:A[s][t]=1
  for i in K:
   j=(v[s]>>i)&1;t=24+2*i+j;A[s][t]=A[t][s]=k[i]
 for i in K:
  # total edges from positive doubles to negative M is 16-2e_i.
  a=sum(k[i] for s,(N,k) in enumerate(R) if not(v[s]>>i&1))
  e=(16-a)//2;x=24+2*i;assert 0<=e<=4 and 2*e==16-a
  A[x][x+1]=A[x+1][x]=e
 B=[[40*(27*(q[x] if x==y else 0)+q[x]*q[y]-9*A[x][y])-63*sum(i*j for i,j in zip(V[x],V[y])) for y in rows] for x in rows]
 return negative(B)
def main():
 quad_check()
 F=[(24,0,0,0,0,0,0,c) for c in (0,8)]
 for h in (4,5):
  batches=[t for f in F for t in extend(f)];F=orbits(batches)
  print('extensions',h,len(batches),len(F))
 assert len(F)==4
 counts=[]
 for f in F:
  H=histogram(f);v=[a for a,z in enumerate(H) for _ in range(z)];opts,stats,assign=search(H)
  rejected=sum(certificate(v,[o[i] for o,i in zip(opts,k)]) for k in assign)
  assert rejected==len(assign)
  counts.append((stats['assign'],stats['deg'],rejected))
 for row in sorted(counts):print('complete odd choices, degree balanced, negative Gram',*row)
 assert sorted(counts)==[(0,0,0),(0,0,0),(529,11,11),(2713,261,261)]
 assert not negative([[4,2,0],[2,1,0],[0,0,3]]) # legitimate PSD with exact zero pivot
 assert negative([[4,2,0],[2,1,1],[0,1,3]]) # zero diagonal with coupled off-diagonal
 print('PASS: all 272 aggregated Grams rejected exactly')
if __name__=='__main__':main()

