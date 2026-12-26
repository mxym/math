from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod
def det(A):
 if len(A)==0:return 1
 if len(A)==1:return A[0][0]
 return sum((-1)**j*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(len(A)))
def inv(A):
 S=[[F(a) for a in row]+[F(int(i==j)) for j in range(len(A))] for i,row in enumerate(A)]
 for i in range(len(S)):
  k=next(k for k in range(i,len(S)) if S[k][i]);S[i],S[k]=S[k],S[i]
  s=S[i][i];S[i]=[v/s for v in S[i]]
  for j in range(len(S)):
   if j!=i and S[j][i]:s=S[j][i];S[j]=[a-s*b for a,b in zip(S[j],S[i])]
 return [row[len(A):] for row in S]
def sectors(h):
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 res=defaultdict(set)
 for a in range(h+1):
  for b in range(h+1-a):
   for c in range(h+1-a-b):
    n=(a,b,c,h-a-b-c)
    M=[[14*(i==j)+K[i][j]*n[j] for j in range(4)] for i in range(4)]
    J=inv(M); I=range(4)
    D=det(M)
    S=[[int(D*sum(J[i][k]*K[k][j] for k in I)) for j in I]for i in I]
    for y in product(*[range(-x,x+1,2) for x in n]):
     v=sum(y[i]*y[j]*S[i][j] for i in I for j in I)
     res[n].add(F(h*D-v,56*D))
 return res
def enumerateboards():
 # Gauge two matchings to identity. Quotient item by simultaneous permutation of the four subscripts.
 m=4; I=range(m)
 mats=[(1,0,3,2),(2,3,0,1),(3,2,1,0)]
 seen=set();bt=Counter()
 for u,v,w in product(mats,repeat=3):
  for pi in permutations(I):
   X=(u,v,w,pi)
   if X in seen:continue
   for s in permutations(I):
    sinv=[s.index(i) for i in I]
    seen.add(tuple(tuple(s[t[sinv[i]]] for i in I) for t in X))
   N=[set()for i in range(12)]
   for i in I:
    for a,b in ((i,u[i]),(4+i,4+v[i]),(8+i,8+w[i]),(i,4+i),(i,8+i),(4+i,8+pi[i])):N[a].add(b);N[b].add(a)
   S={0}; old=0
   while len(S)>old:old=len(S);S|=set.union(*(N[i] for i in S))
   if len(S)!=12:continue
   if any(len(N[i]&N[j])+int(i//4==j//4)>2-int(j in N[i]) for i,j in combinations(range(12),2)):continue
   # Rational Laplacian pseudoinverse = (L+J/12)^-1 - J/12
   X=inv([[3*(i==j)-int(j in N[i])+F(1,12) for j in range(12)]for i in range(12)])
   energy={}
   for i,j in combinations(range(12),2):
    if len(N[i]&N[j])+int(i//4==j//4)+1>2-int(j in N[i]): continue
    e=X[i][i]+X[j][j]+2*X[i][j]-F(4,12)
    diag=(F(37,12)-F(47,45)-e)/7
    energy[i,j]=diag
   yield N,energy

from functools import lru_cache
from math import isqrt,gcd
@lru_cache(None)
def sf(n):
 p=2;s=1
 while p*p<=n:
  k=False
  while n%p==0:n//=p;k=not k
  if k:s*=p
  p=3 if p==2 else p+2
 return s*n
def make(h):
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]; I=range(4)
 for a in range(h+1):
  for b in range(h+1-a):
   for c in range(h+1-a-b):
    n=(a,b,c,h-a-b-c);D=det([[14*(i==j)+K[i][j]*n[j] for j in I]for i in I])
    J=inv([[14*(i==j)+K[i][j]*n[j] for j in I] for i in I])
    M=[[int(D*sum(J[i][k]*K[k][j]for k in I)) for j in I]for i in I]
    E=defaultdict(list)
    for y in product(*[range(-x,x+1,2) for x in n]):
     if next((q for q in y if q),1)<0:continue
     v=sum(y[i]*y[j]*M[i][j] for i in I for j in I)
     E[F(h*D-v,56*D)].append(y)
    yield n,E
def hist12():
 T=set()
 for N,ef in enumerateboards():
  hist=Counter()
  for (i,j),v in ef.items():
   hist[v]+=2-int(j in N[i])-int(i//4==j//4)-len(N[i]&N[j])
  T.add(tuple(sorted(hist.items())))
 return sorted(T)
def g4pass():
 T=hist12();surv=[];cnt=Counter()
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]];I=range(4)
 for n,E in make(11):
  # sector invariants and trace min-max. All nonzero diagonal squareclasses the same.
  for h,x in enumerate(T):
   C=None; mats=[]; H={}
   for d,m in x:
    L=defaultdict(list)
    for v,Y in E.items():
     de=d-v
     if de<0:continue
     key=0 if not de else sf(de.numerator)*sf(de.denominator)
     L[key]+=[(y,de) for y in Y]
    if not L: C=set();break
    if 0 not in L:C=set(L) if C is None else (C&set(L))
    mats.append(L)
    if C==set():break
   if C==set():continue
   C=(set.union(*(set(L) for L in mats)) if C is None else C)-{0}
   for z in C:
    bins=[L.get(z,[])+L.get(0,[])for L in mats]
    if not all(bins):continue
    cnt['class']+=1
    vals=[(sum(m*min(b, key=lambda q:q[1])[1]for (d,m),b in zip(x,bins)),sum(m*max(b,key=lambda q:q[1])[1]for(d,m),b in zip(x,bins)))]
    if not(vals[0][0]<=1<=vals[0][1]):continue
    cnt['trace']+=1
    good=True
    for i,j in combinations(range(4),2):
     target=4*n[i]*n[j]*K[i][j]
     if not sum(m*min(a[i]*a[j] for a,_ in b)for (d,m),b in zip(x,bins))<=target<=sum(m*max(a[i]*a[j]for a,_ in b)for(d,m),b in zip(x,bins)):good=False;break
    if not good:continue
    for i in I:
     target=4*(14*n[i]+n[i]**2)
     if not sum(m*min(a[i]**2 for a,_ in b)for (d,m),b in zip(x,bins))<=target<=sum(m*max(a[i]**2 for a,_ in b)for(d,m),b in zip(x,bins)):good=False;break
    if good:
     cnt['mom']+=1;surv.append((n,h,z,bins))
 print('G4',cnt,[(a,b,z)for a,b,z,_ in surv[:10]],flush=True)
 assert cnt=={'class':36,'trace':16,'mom':8}
 return T,surv

def hists(N,ef):
 h=Counter()
 for (i,j),d in ef.items():h[d]+=2-int(j in N[i])-int(i//4==j//4)-len(N[i]&N[j])
 return tuple(sorted(h.items()))
def prismG():
 N=[{i^1}|{2*a+(i%2) for a in range(3) if a!=i//2}for i in range(6)]
 X=inv([[3*(i==j)-int(j in N[i])+F(1,6)for j in range(6)]for i in range(6)])
 return [[x-F(1,6)for x in row]for row in X]
def words(f,g):
 labels=tuple(c for c in range(3) for _ in range(2-sum(i//4==c for i in f)))
 W=tuple(2*i for i in labels);ts=tuple(c for c in range(3) for _ in range(2-sum(i//4==c for i in g)))
 for t in set(permutations(ts)):
  for signs in product(range(2),repeat=4):
   T=tuple(2*c+s for c,s in zip(t,signs)); yield W,T
def signs(n,x):
 K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]];I=range(4)
 J=inv([[14*(i==j)+K[i][j]*n[j]for j in I]for i in I])
 M=[[sum(J[i][k]*K[k][j]for k in I)for j in I]for i in I]
 def pair(A,B):
  w=isqrt(int(1260*A[1]));z=isqrt(int(1260*B[1]));y=A[0];t=B[0]
  v=sum(y[i]*M[i][j]*t[j]for i in I for j in I);u=set()
  low=sum(-m+abs(s+t0)for m,s,t0 in zip(n,y,t));high=sum(m-abs(s-t0)for m,s,t0 in zip(n,y,t))
  for g in range(low,high+1,4):
   for e in {w*z,-w*z}:
    d=F(g-v,56)+F(e,1260);u|={d,-d}
  return u
 return pair

def finish():
 T,S=g4pass();G=prismG();K=[[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]]
 expected=[(0,4,3,4),(3,4,0,4),(4,0,4,3),(4,3,4,0)]
 assert len(T)==15 and len(S)==8 and {(n,h,z)for n,h,z,b in S}=={(n,h,35)for n in expected for h in [9,14]}
 vectors=[
 [141,51,141,-7,36,-19,-33,36,-7,-2],
 [141,51,141,-33,36,-36,-7,19,-7,-2],
 [141,51,141,-7,19,-36,-7,36,-33,-2],
 [141,51,141,-7,36,-19,-33,36,-7,-2]]
 for n,h,z,bins in S:
  if h==14:
   I=[i for i in range(4) if n[i]]; cols=[]
   for a,rows in enumerate(bins):
    for y,de in rows:
     assert (1260*de).denominator==1
     cols.append([int(a==k)for k in range(3)]+[y[i]*y[j]for i in I for j in I if i<=j]+[int(1260*de)])
   rhs=[m for d,m in T[h]]+[4*(14*(i==j)*n[i]+K[i][j]*n[i]*n[j])for i in I for j in I if i<=j]+[1260]
   v=vectors[expected.index(n)]
   assert len(cols)==22 and len(rhs)==len(v)==10 and min(sum(a*b for a,b in zip(v,c))for c in cols)==0
   assert sum(a*b for a,b in zip(v,rhs))==-72
   continue
  D=dict(zip([v for v,m in T[h]],bins));Ns=[(N,ef)for N,ef in enumerateboards()if hists(N,ef)==T[h]]
  assert len(Ns)==1;N,ef=Ns[0]; f=(0,4);g=(0,3)
  assert ef[f]==F(67,420) and ef[g]==F(277,1260)
  assert all(2-int(j in N[i])-len(N[i]&N[j])-int(i//4==j//4)>0 for i,j in (f,g))
  X=inv([[3*(i==j)-int(j in N[i])+F(1,12) for j in range(12)]for i in range(12)])
  e12=sum(X[i][j]-F(1,12) for i in f for j in g);V=set()
  for w,t in words(f,g):
   co=len(set(f)&set(g))+sum(a==b for a,b in zip(w,t))
   for e in (0,1):
    if co<=2-e:V.add((F(1,12)-e-e12-sum(G[a][b]for a,b in zip(w,t)))/7)
  P=signs(n,bins)
  assert all(isqrt(int(1260*q))**2==1260*q for B in bins for _,q in B)
  U={x for y in D[ef[f]]for t in D[ef[g]]for x in P(y,t)}
  assert len(V)==32 and len(U)==20 and not V&U
 print("PASS all four-grid triangles: 15x364, 36 square classes, 16 trace, 8 moment survivors; 4 signed certificates -72 and 4 disjoint 32/20 sets.")
if __name__=='__main__':finish()
