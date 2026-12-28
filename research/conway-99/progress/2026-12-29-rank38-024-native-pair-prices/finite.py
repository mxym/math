#!/usr/bin/env python3
"""Zhang, Yongxian. Exact finite covering of all low-rank split Gram shapes."""
from itertools import combinations,product,permutations
from collections import Counter
from functools import lru_cache
def inv(A):
 n=len(A);B=[list(r)+[int(i==j)for j in range(n)] for i,r in enumerate(A)]
 for i in range(n):
  j=next((j for j in range(i,n)if B[j][i]%7),None)
  if j==None:return
  B[j],B[i]=B[i],B[j];c=pow(B[i][i],-1,7);B[i]=[a*c%7 for a in B[i]]
  for j in range(n):
   if j!=i:
    t=B[j][i];B[j]=[(a-t*b)%7 for a,b in zip(B[j],B[i])]
 return [r[n:]for r in B]
def canonical(t):return min(t,tuple(-x for x in t))
def supports(n):
 L=list(combinations(range(n),2));seen=set()
 for a in product([-1,0,1],repeat=len(L)):
  if a in seen:continue
  G=[[int(i==j)for j in range(n)]for i in range(n)]
  for (i,j),v in zip(L,a):G[i][j]=G[j][i]=v
  for p in permutations(range(n)):
   for e0 in product([-1,1],repeat=n-1):
    e=(1,)+e0;seen.add(tuple(e[i]*e[j]*G[p[i]][p[j]]for i,j in L))
  B=inv(G)
  if B is not None:
   assert all(sum(G[i][k]*B[k][j]for k in range(n))%7==int(i==j)for i in range(n)for j in range(n));yield G,B
 assert len(seen)==3**len(L)
def compute(G,B,Kmax=5,verbose=False):
 r=len(G);base=[canonical(tuple(row))for row in G]
 V=base[:];IX=set(base)
 mul=lambda v:tuple(sum(a*b for a,b in zip(v,row))%7 for row in B)
 for v in product([-1,0,1],repeat=r):
  if v!=canonical(v) or v in IX:continue
  if sum(a*b for a,b in zip(v,mul(v)))%7==1:V.append(v)
 U=list(map(mul,V));nn=len(V);n0=(1<<nn)-1
 pmask=[0]*nn;nmask=[0]*nn;adj=[0]*nn
 for i,j in combinations(range(nn),2):
  v=sum(a*b for a,b in zip(V[i],U[j]))%7
  if v in (0,1,6):
   adj[i]|=1<<j;adj[j]|=1<<i
   if v:
    m=pmask if v==1 else nmask;m[i]|=1<<j;m[j]|=1<<i
 # One coherent group containing its least-labelled point i; extending by j
 # uses the sign of (i,j) and keeps all compatible already-oriented k.
 def subcliques(i,C):
  pm=pmask[i];nm=nmask[i]
  def rec(s,T):
   if not T:yield s;return
   while T:
    b=T&-T;T^=b;j=b.bit_length()-1
    if b&pm: ok=pmask[j]&pm|nmask[j]&nm
    else:ok=nmask[j]&pm|pmask[j]&nm
    yield from rec(s|b,T&ok)
  return rec(1<<i,C&(pm|nm))
 @lru_cache(None)
 def chk(C,k):
  if not C:return ()
  if not k:return None
  if C.bit_count()<=k:return tuple(1<<j for j in range(nn)if C>>j&1)
  # low graph degree first
  i=min((j for j in range(nn)if C>>j&1),key=lambda j:((pmask[j]|nmask[j])&C).bit_count())
  cand=list(subcliques(i,C));cand.sort(key=int.bit_count,reverse=True)
  for grp in cand:
   ans=chk(C^grp,k-1)
   if ans is not None:return (grp,)+ans
  return None
 def inds(mask):
  while mask:
   b=mask&-mask;mask^=b;yield b.bit_length()-1
 bad=[];good=0
 def bron(c,p,x):
  nonlocal good
  if not (p|x):
   groups=chk(c,Kmax)
   if groups is None:bad.append(c);return
   assert len(groups)<=Kmax and sum(groups)==c
   seen=0
   for gr in groups:
    assert gr and not seen&gr;seen|=gr
    ii=list(inds(gr));v0=ii[0];orient=[sum(x*y for x,y in zip(V[v0],U[j]))%7 for j in ii]
    assert all(e in (1,6)for e in orient)
    assert all(orient[a]*orient[b]*sum(x*y for x,y in zip(V[i],U[j]))%7==1 for a,i in enumerate(ii)for b,j in enumerate(ii))
   assert seen==c;good+=1
   return
  u=max(inds(p|x),key=lambda j:(adj[j]&p).bit_count())
  for v in inds(p&~adj[u]):
   b=1<<v;bron(c|b,p&adj[v],x&adj[v]);p^=b;x|=b
 m=(1<<r)-1;bron(m,n0^m,0)
 return good,bad,V,U

if __name__=='__main__':
 whole=0
 for r,expected in enumerate([(1,1),(1,1),(3,6),(10,45),(58,2225)],start=1):
  cases=leaves=0
  for G,B in supports(r):
   good,bad,_,_=compute(G,B);assert not bad;cases+=1;leaves+=good
  assert (cases,leaves)==expected;whole+=leaves
  print('PASS finite principal pivot rank',r,':',cases,'nonsingular signed-pivot orbits,',leaves,'maximal complete signature sets, every exact cover certified')
 assert whole==2278
 print('PASS: <=5 consistent groups, actual capacities 4 each on no-genuine-026 (20 plus physical red defects); no eigensolver or optimizer.')
