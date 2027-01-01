"""Exact through-edge cosets; API spectrum(G,Qmax), check(G). No external dependencies."""
import math,itertools,json,sys
from fractions import Fraction as F
from collections import Counter
class Invalid(ValueError):pass
def need(v,msg):
 if not v:raise Invalid(msg)
def inner(G,u,v):return sum(a*sum(x*y for x,y in zip(row,v))for a,row in zip(u,G) if a)
def kernel(K):
 A=[list(map(F,row))for row in K];n=len(A);piv=[]
 for c in range(n):
  i=len(piv);p=next((j for j in range(i,n)if A[j][c]),None)
  if p is None:continue
  A[i],A[p]=A[p],A[i];q=A[i][c];A[i]=[x/q for x in A[i]]
  for j in range(n):
   if j!=i and A[j][c]:
    q=A[j][c];A[j]=[x-q*y for x,y in zip(A[j],A[i])]
  piv.append(c)
 N=[]
 for c in range(n):
  if c in piv:continue
  v=[F(0)]*n;v[c]=1
  for i,p in enumerate(piv):v[p]=-A[i][c]
  N.append(v)
 return N
def basis(G):
 n=len(G);need(n<=18,'more than 18 through axes');need(all(len(row)==n for row in G),'size')
 need(all(G[i][i]==16 and all(G[i][j]==G[j][i] in (-2,0,1,2,4) for j in range(i)) for i in range(n)),'through products')
 need(all(row.count(-2)<=1 for row in G),'unmatched opposed invoices')
 K=[[2*x-7 for x in row]for row in G];N=kernel(K);groups={}
 for i in range(n):
  sig=tuple(v[i] for v in N)
  if any(sig):groups.setdefault(sig,[]).append(i)
 B=list(groups.values())
 need(len(B)==len(N),'overlapping candidate nullspace rows')
 for C in B:
  need(len(C)>=8 and len(C)%4==0 and all(sum(row[i]for i in C)==0 for row in K),'invalid balanced component')
 drop={C[-1]for C in B};I=[i for i in range(n)if i not in drop]
 H=[[K[i][j]for j in I]for i in I]
 def canon(v):
  v=list(v)
  for C in B:
   q=v[C[-1]]
   for i in C:v[i]-=q
  return tuple(v[i]for i in I)
 std={canon([int(i==j)for j in range(n)])for i in range(n)}
 need(len(std)==n,'coincident ordinary roots')
 return H,B,std,canon
def ellipsoid(H,cap):
 n=len(H);L=[[F(i==j)for j in range(n)]for i in range(n)];D=[]
 for i in range(n):
  d=F(H[i][i])-sum(L[i][t]**2*D[t]for t in range(i));need(d>0,'not positive definite');D.append(d)
  for j in range(i+1,n):
   L[j][i]=(H[j][i]-sum(D[t]*L[i][t]*L[j][t] for t in range(i)))/d
 c=[0]*n
 def rec(i,tot):
  if i<0:
   q=inner(H,c,c);assert tot==q and 0<=q<=cap;yield tuple(c),q;return
  off=sum((L[j][i]*c[j]for j in range(i+1,n)),F(0));a,b=off.numerator,off.denominator
  rem=b*b*(cap-tot)/D[i];R=math.isqrt(rem.numerator//rem.denominator)
  lo=-((R+a)//b);hi=(R-a)//b
  for c[i] in range(lo,hi+1):
   x=tot+D[i]*(c[i]+off)**2
   assert x<=cap
   yield from rec(i-1,x)
 yield from rec(n-1,F(0))
def spectrum(G,cap=32):
 H,B,std,canon=basis(G);T={}
 for v,q in ellipsoid(H,cap):T.setdefault((sum(v)%4,q),set()).add(v)
 return H,B,std,T
def check(G,complete=True,no018=False):
 H,B,std,T=spectrum(G,32);Z=lambda s,q:T.get((s,q),set())
 need(all(q>= {0:28,1:21,2:24,3:21}[s] for s,q in T if q),'shorter than a physical minimum')
 roots=sorted(Z(1,25));need(std<=set(roots),'missing physical root')
 if complete:need(set(roots)==std,'extra required ordinary through edge')
 DG=[[(inner(H,a,b)+7)//2 for b in roots]for a in roots]
 need(all(2*DG[i][j]==inner(H,a,b)+7 for i,a in enumerate(roots)for j,b in enumerate(roots)),'nonintegral root pair')
 basis(DG) # Required new through ordinary roots form a family too, even if input was partial.
 fano=sorted(Z(1,21));need(len(fano)<=2,'three Fano axes share an actual edge')
 for i,a in enumerate(fano):
  for b in fano[:i]:need(inner(H,a,b)+7 in (4,8),'impossible through Fano pair')
  for b in roots:need(abs(inner(H,a,b)+7)<=8,'impossible mixed Fano-ordinary angle')
 need(len(Z(2,24))<=4,'more than four genuine 121s on an edge')
 if no018:need(not Z(1,29),'required true 018 through edge')
 nr=set()
 for i,vi in enumerate(roots):
  for j,vj in enumerate(roots[:i]):
   if DG[i][j]==-2:
    p=tuple(a+b for a,b in zip(vi,vj));need(p not in nr,'near receipt reused');nr.add(p);p=tuple(-x for x in p);need(p not in nr,'reflected near receipt reused');nr.add(p)
 assert nr<=Z(2,28)
 return dict(rank=len(H),blocks=list(map(len,B)),ordinary=len(roots),fano=len(fano),true018=len(Z(1,29)),positive121=len(Z(2,24)),positive123=len(Z(2,28)),certified_unspent123=(len(Z(2,28)-nr) if complete else None),positive125=len(Z(2,32)))
if __name__=='__main__':
 G=json.load(sys.stdin)
 try:
  print(json.dumps(check(G,complete='--partial' not in sys.argv,no018='--no018'in sys.argv),sort_keys=True,indent=2))
 except Invalid as err:
  print('Necessary through-edge conditions fail:',err);sys.exit(1)
