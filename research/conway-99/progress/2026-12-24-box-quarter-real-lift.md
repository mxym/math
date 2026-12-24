# A quarter-price on nonnative 024 boxes, using the actual real lifts

Zhang, Yongxian

On the rank-38 face with raw G016=G026=0, retain the physical E6,E8,T0,T1 conventions of the [third-price theorem](https://github.com/mxym/math/commit/e9c7dbe98859a9cbaaa6f7001d749d1dc2a049ad). Then
```
E6 <= 9 G024/2 + T0 + T1/4,
B + (2239139/2160231)T0 + (289429/8640924)T1
  - (11867800/213862869)E8 >= 843941271446/71287623.
```
If B=T0=0, this requires **379,648 distinct nonnative boxes**. In particular there are at least 18,983 physically splittable unoriented nonnative 028 lines (37,966 signed). By the [simultaneous two-anchor supply caps](https://github.com/mxym/math/commit/804e19c29b156049cb5af68f645b82226d2d2716), it also requires **G020≥478, G024≥858, G018≥7338**, counting signed fields. These are necessary populations in a subcase, not a conclusion about existence of the entire graph.

**Reduction.** At each genuine 024 anchor q discard projective duplicates at a total cost at most its native boxes. On the remaining norm-one projective points of the standard five-space over F7 join two at finite product ±1, an actual nonnative box. The scaled finite products 0,±1,±2 correspond respectively to ordinary half-split products 0,∓2,±3. Distinct real lifts t all have squared norm 12. A triangle of ±2 products with positive sign product is forbidden by the full no-A3 theorem. We shall prove n−e/4≤9.

Delete vertices of degree at least four; this does not decrease n−e/4. In the remaining subcubic graph fix a maximum independent base, size l≤9 from the [half-price proof](https://github.com/mxym/math/commit/f55c9a0dc833af3bd6861b4a99df18bee1aa8558). When l≤3 the elementary random-order bound l≥Σ1/(1+d_v) gives n−e/4≤(5/2)l (check (1+d)(1−d/8) for d=0,1,2,3). For 5≤l≤9 the 93 finite base orbits are the same as in the third-price proof. The checker regenerates them by actual isometries and augments an extra candidate at one to three tangent neighbors in the base, with compatible pair products and valid triangle signs. Every selected subgraph of this enumeration has degree at most three. It also checks every independent subset of added candidates: if its size exceeds the number of base neighbors in its union, adjoining untouched base vertices would beat l; conversely an independent set larger than l requires such a subset. Record 4n−e at *every* visited node. The five maximum-orthogonality groups (5,4,3,2,1) have 6,8,15,63,1 base orbits and 6,68720,636142,1248006,213445 augmentation nodes. None exceed 36. The size-five fully nonorthogonal base is unique up to Witt, as proved with Gram 3I−2J in the third-price proof.

**Why the last case needs real geometry.** For l=4 pure finite signed compatibility alone admits counterexamples, so it is not used on its own. If a subcubic graph with l≤4 has 4n−e≥37, it contains a K4 component **and** two triangles, all three mutually edge-disjoint with no edges from one to another. Here is the elementary accounting. A connected graph other than K4 with a cycle, maximum degree at most three, has n≤3α by Brooks' theorem (cycles also have a 3-coloring). Its e≥n therefore gives 4n−e≤9α. Equality requires a connected unicyclic component, n=3α. Removing a vertex on the cycle leaves a forest and α≥ceil((n−1)/2), so equality is possible only for a triangle. A tree of any size has 4n−e=3n+1<9α by bipartiteness. Consequently there is at least one K4 component. With exactly one, the remainder must have α=3 and achieve equality throughout, hence consists of three triangles. With at least three K4s the claim is immediate. With exactly two K4s the remaining graph has α≤2 and price at least 17. It contains a triangle: otherwise R(3,3)=6 gives n≤5, with n≤4 price at most 16. A 5-vertex triangle-free graph of independence ≤2 must be C5 (all degrees two, also by the complementary argument), price 15. Select one K4, a triangle in the other K4, and a triangle in the remainder.

**Exhaustive K4 normalization.** Move one point to (1,0,0,0,0) and orient the other three to have first coordinate 1. They equal (1,e),(1,f),(1,g) with e,f,g nonzero isotropic in a four-dimensional split space. Normalize e arbitrarily by transitivity. Stabilizing e, f is classified by whether it is a specified scalar multiple of e, independent perpendicular, or has a specified nonzero inner product. These are full Witt classes for the ordered pair, also for a singular two-span. For each of the seven resulting allowed f classes the code enumerates **all** g, retaining the four tangent vertices. For each core, on the projective norm-one sphere it tests all pairs of remote tangent triangles, enforcing allowed products and signed triangles throughout. Among 549 cores, **529 have no such pair**. For the other twenty the fourth-coordinate vectors e,f,g all lie on the same isotropic line. The finite-only exception is real, which is why another test follows.

**Collinear cores.** Write the four residue points as a+s_i e with four distinct scalars. An external point with no tangent edge to this core has all four products in {0,±2}; in F7 four distinct values cannot fit this set. Thus every external point is perpendicular to e. In e-perp/⟨e⟩ all four core residues become the same norm-one point w. This three-space has nonsquare determinant (remove a hyperbolic plane from the square five-space), and can be written diag(1,1,3) with w the first unit vector. It has 28 norm-one projective classes; exactly nine have products 0 or ±2 with w. At a fixed projected class, orient the actual lifts by one projected representative. Any two distinct such lifts have ordinary product −2; between distinct projected classes the ordinary product is uniquely determined by their projected product. Thus a class of multiplicity m has real mean with squared norm 14/m−2. The Gram of all such means, with the fixed four core lifts at w, must be positive semidefinite. In particular w's mean has squared norm 3/2.

Enumerate the unordered multisets of three points, allowing repeated projected classes, for each prospective external triangle. Require all three distinct *lifts* to have absolute ordinary product two, the signed no-A3 rule, and the real mean Gram above positive semidefinite. Exactly 21 multisets survive. Distinct remote triangles with no edges between them cannot share a projected class (sharing would be tangent), so identical multisets cannot give two such triangles. Among all pairs, imposing cross products 0,±3, the no-A3 rule and the joint real positivity leaves **zero**. All PSD checks are exact rational elimination, rejecting a zero pivot with any nonzero remaining entry. This contradicts the necessary configuration and finishes l=4.

Summing the per-q price with removed duplicates handled by T0 gives the first inequality. As in the third-price theorem, reduce the T1 coefficient by (3/4)·(182255500/2160231)·16·99/(17200·140) from its original 162274/2160231. Use E8≥T1/24 on B=T0=0. The integer ceiling and both actual shelf capacities with oriented parity are verified at the end. Run `python -I base.py` and `python -I small.py` in one directory; alternatively execute `base.py 1` through `base.py 5` separately. No numerical solver or third-party module is needed.


## A stronger combined actual-anchor consequence

Each physical 020/024 axis pair specifies at most one physical box by the [two-axis uniqueness theorem](https://github.com/mxym/math/commit/8f7b2863ca716b0e7acec7b99475dd96496e2a73). For x=G020/2 and y=G024/2, T0+T1<=xy. The same 138-coordinate identity used above gives 7x+y<=8 G018−56588. On B=T0=0, the quarter-price forces 7x+y>=ceil(sqrt(28*379648))=3261 by AM-GM, hence G018>=7482 (even). This improves the linear supply consequence 7338 without imposing additional assumptions. It is not a complete exclusion.

## Reproducible source files
Save the following blocks as `base.py` and `small.py` in the same directory and run the commands above. The independent replay checks every chart and prints the exact results.

### base.py
```python
from itertools import product,combinations
from collections import Counter
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def sgn2(x):return 1 if x==2 else -1
def walk(alpha):
 out=[]
 av=range(alpha)
 V=[v for v in product(range(7),repeat=5) if next((x for x in v if x),7)<=3 and dot(v,v)==1 and all(v[i]in (0,2,5)for i in av)and any(v[i]for i in av)]
 n=len(V);ms=[sum(1<<i for i in av if v[i])for v in V]
 NN=[];PL=[];MI=[];O=[]
 for i,v in enumerate(V):
  nbs=pl=mi=o=0
  for j,w in enumerate(V):
   if i==j:continue
   u=dot(v,w)
   if not u:o|=1<<j
   elif u not in (2,5)or any(v[k] and w[k]and sgn2(v[k])*sgn2(w[k])*sgn2(u)>0 for k in av):continue
   elif u==2:pl|=1<<j
   else:mi|=1<<j
   nbs|=1<<j
  NN.append(nbs);PL.append(pl);MI.append(mi);O.append(o)
 D=Counter();best=[]
 def dfs(K,C):
  nonlocal best
  D[len(K)]+=1
  if alpha+len(K)>=5:out.append(tuple(tuple(int(j==i)for i in range(5))for j in range(alpha))+tuple(V[j]for j in K))
  if len(K)>len(best):best=K
  while C:
   z=C&-C;i=z.bit_length()-1;C^=z
   W=C&NN[i];bad=False
   for j in K:
    if PL[i]>>j&1:W&=~((PL[i]&PL[j])|(MI[i]&MI[j]))
    if MI[i]>>j&1:W&=~((PL[i]&MI[j])|(MI[i]&PL[j]))
   # independent subset uses at least its size many removed basis axes
   Osel=[j for j in K if O[i]>>j&1]
   for l in range(1,min(alpha+1,len(Osel))+1):
    for T in combinations(Osel,l):
     if all(O[j]>>k&1 for j,k in combinations(T,2)):
      union=ms[i]
      for j in T:union|=ms[j]
      if union.bit_count()<l+1:bad=True;break
    if bad:break
   if not bad:dfs(K+[i],W)
 dfs([],2**n-1)
 assert (n,alpha+len(best))=={5:(20,9),4:(20,8),3:(62,7),2:(182,8)}[alpha]
 print("base",alpha,n,alpha+len(best),sorted(D.items()),flush=True);return out

# Distinct projective lifts only; a coincident line is a native-box duplicate dealt with first.
Z=[v for v in product(range(7),repeat=5) if next((x for x in v if x),7)<=3 and dot(v,v)==1]
assert len(Z)==1225
idx={v:i for i,v in enumerate(Z)};zlen=len(Z)
SG=[(0,1,2,3,-3,-2,-1)[i] for i in range(7)]
X=[bytes(SG[dot(j,k)]+3 for k in Z)for j in Z]
# x dot y: byte 3 is zero, 5/1 are the signed real ±3, 4/2 are tangent.
def masks(c,T):return sum(1<<i for i,x in enumerate(c)if x in T)
NN=[masks(x,(1,3,5))for x in X];TA=[masks(x,(2,4))&~(1<<i)for i,x in enumerate(X)]
pos=[masks(x,(5,))for x in X];neg=[masks(x,(1,))for x in X]
def nxt(js,y,C): # filter candidates C for positive nonzero triangle with y and any prior point j
 for j in js:
  if X[j][y]==5:C&=~((pos[j]&pos[y])|(neg[j]&neg[y]))
  if X[j][y]==1:C&=~((pos[j]&neg[y])|(neg[j]&pos[y]))
 return C
def norm(v):return v if next(i for i in v if i)<=3 else tuple(-i%7 for i in v)
def getgens(a):
 out=[]
 for i in range(5):out.append([idx[norm(tuple((-x)%7 if j==i else x for j,x in enumerate(v)))]for v in Z])
 for i in range(4):
  if i+1!=a:out.append([idx[norm(tuple(v[i+1] if j==i else v[i] if j==i+1 else x for j,x in enumerate(v)))]for v in Z])
 for v in [(1,2),(1,1,1)]:
  if len(v)>5-a:continue
  g=(0,)*a+v+(0,)*(5-a-len(v));q=2*pow(dot(g,g),-1,7)%7
  out.append([idx[norm(tuple((x-q*dot(w,g)*g[j])%7 for j,x in enumerate(w)))]for w in Z])
 return out

def orbitB(a):
 B={tuple(sorted(idx[v]for v in L))for L in walk(a)}
 gens=getgens(a);out=[]
 while B:
  v=B.pop();todo=[v];size=1
  for x in todo:
   for g in gens:
    y=tuple(sorted(g[v]for v in x))
    if y in B:B.remove(y);todo.append(y);size+=1
  out.append((v,size))
 return sorted(out)

def cand2(B):
 import itertools as it
 Q=(1<<zlen)-1
 for i,j in enumerate(B):Q=nxt(B[:i],j,Q)
 out={}
 for l in (1,2,3):
  for key in it.combinations(range(len(B)),l):
   C=Q
   for k,b in enumerate(B):C&=TA[b]if k in key else NN[b]
   while C:
    z=C&-C;C^=z;x=z.bit_length()-1;out[x]=key
 return out

ALL=[g|t for g,t in zip(NN,TA)]
def exact(B,deg2_only=True):
 k=len(B);C=cand2(B);D={i:sum(1<<j for j in a) for i,a in C.items()};P=sum(1<<x for x in D);B=list(B)
 old=[0]*k;vis=0;best=4*k;arg=[];SUMM=0
 def go(L,R,P,score,inds):
  nonlocal vis,best,arg,SUMM
  vis+=1
  if score>best:best=score;arg=L
  while P:
   z=P&-P;P^=z;u=z.bit_length()-1;Nei=sum(1<<i for i,x in enumerate(L)if(TA[u]>>x)&1)
   neigh=C[u]+tuple(k+i for i in range(len(L))if(Nei>>i)&1)
   if len(neigh)>3 or any(R[j]>=3 for j in neigh):continue
   extra=[];m1=1<<len(L)
   for oldmask,hit,size in inds:
    if Nei&oldmask:continue
    h=hit|D[u]
    if h.bit_count()<=size:break
    extra.append((oldmask|m1,h,size+1))
   else:
    ns=R+[len(neigh)]
    for j in neigh:ns[j]+=1
    W=nxt(B+L,u,P&ALL[u]);go(L+[u],ns,W,score+4-len(neigh),inds+extra)
 go([],old,P,4*k,[(0,0,0)])
 return best,vis,arg
def orth1(size):
 # Max independent base size is <=5 when it has no orthogonal pair.
 # At size 5 it has signed Gram 3I-2J, rank four, nullspace 1, hence spans
 # a nondegenerate four-space and every realization is Witt equivalent.
 def search(K,C):
  if len(K)==size:return K
  while C:
   z=C&-C;C^=z;i=z.bit_length()-1
   W=nxt(K,i,C&(neg[i]|pos[i]))
   y=search(K+[i],W)
   if y:return y
 start=idx[(1,0,0,0,0)]
 return search([start],pos[start]|neg[start])
import sys
if __name__=='__main__':
 for a in ([int(sys.argv[1])]if len(sys.argv)>1 else[5,4,3,2,1]):
  reps=orbitB(a)if a>1 else[(tuple(orth1(5)),1)]
  tot=0;best=0
  for B,m in reps:
   sc,nodes,_=exact(B);assert sc<=36;tot+=nodes;best=max(best,sc)
  print('PASS beta',a,len(reps),'orbits',tot,'nodes','maximum',best,flush=True)
  assert (len(reps),tot)=={5:(6,6),4:(8,68720),3:(15,636142),2:(63,1248006),1:(1,213445)}[a]

```

### small.py
```python
import runpy
from pathlib import Path
B=runpy.run_path(str(Path(__file__).with_name("base.py")))
Z,X,TA,NN,idx,nxt=(B[k]for k in ("Z","X","TA","NN","idx","nxt"))
from collections import Counter
o=idx[(1,0,0,0,0)];U=[i for i in range(len(Z))if i!=o and X[o][i]==4]
assert len(U)==384
# X's byte=4 is ordinary scaled product +1. Anti convention first coordinate <=3
def bil4(x,y):return dot(x[1:],y[1:])
def orb4(i,j):
 e=Z[i][1:];f=Z[j][1:];b=sum(x*y for x,y in zip(e,f))%7
 if b:return 6+b
 k=next(k for k in range(4)if e[k]);s=f[k]*pow(e[k],-1,7)%7
 if s and all((v-s*u)%7==0 for u,v in zip(e,f)):return s-1
 return 6
v=U[0];D={}
for j in U:
 if j!=v and X[v][j]in(2,4):D.setdefault(orb4(v,j),j)
print('styles',D,flush=True)

S=Counter();vis=0
def complete(Base,P,parts,allow=0):
 global vis
 vis+=1
 if not parts:return True
 m=parts[0]
 def clique(K,Pcur,others):
  if len(K)==m:
   return complete(Base+K,others,parts[1:],allow)
  while Pcur:
   z=Pcur&-Pcur;Pcur^=z;i=z.bit_length()-1
   P1=nxt(Base+K,i,Pcur&TA[i]);O1=nxt(Base+K,i,others&NN[i])
   if clique(K+[i],P1,O1):return True
  return False
 return clique([],P,P)

from fractions import Fraction as F
def col(K):
 a=Z[K[1]][1:];j=next(i for i in range(4) if a[i]);return all(all((b[k]*a[j]-b[j]*a[k])%7==0 for k in range(4))for b in [Z[v][1:]for v in K[2:]])
D1=Counter()
for j in D.values():
 for k in U:
  if k in(v,j)or X[j][k]not in(2,4)or X[v][k]not in(2,4):continue
  core=[o,v,j,k];C=NN[o]&NN[v]&NN[j]&NN[k]
  A=complete(core,C,[3,3]);D1[(col(core),A)]+=1
print(D1)

assert D1=={(False,False):529,(True,True):20}
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from fractions import Fraction as F
def dot(x,y):return (x[0]*y[0]+x[1]*y[1]+3*x[2]*y[2])%7
V=[x for x in product(range(7),repeat=3)if dot(x,x)==1 and next((i for i in x if i),7)<=3]
o=V.index((1,0,0));Y=[i for i,x in enumerate(V)if dot(x,V[o])in(0,2,5)]
R=[[-99 if h not in(0,1,2,5,6)else(0,-2,3,-99,-99,-3,2)[h]for h in [dot(x,y)for y in V]]for x in V]
def psd(K):
 d=Counter(K);s=list(d);L=[[F(14,d[x])-2 if x==y else F(R[x][y])for y in s]for x in s]
 for i in range(len(L)):
  g=L[i][i]
  if g<0:return False
  if g==0:
   if any(L[i][j] for j in range(i+1,len(L))):return False
  else:
   for j in range(i+1,len(L)):
    for k in range(j,len(L)):
     L[k][j]=L[j][k]=L[j][k]-L[i][j]*L[i][k]/g
 return True
def chk(K):
 return all(R[x][y]*R[x][z]*R[y][z]!=27 for x,y,z in combinations(set(K),3))

TT=[]
for S in combinations_with_replacement(Y,3):
 K=(o,)*4+S
 if all(abs(R[x][y])==2 for x,y in combinations(S,2))and chk(K)and psd(K):TT.append(S)
total_good=0
for s,z in combinations(TT,2):
 if all(abs(R[x][y]) in(0,3) for x in s for y in z)and chk((o,)*4+s+z)and psd((o,)*4+s+z):total_good+=1
print('three-space',len(V),len(Y),len(TT),total_good)
assert(len(V),len(Y),len(TT),total_good)==(28,9,21,0)
from math import ceil
p=F(162274,2160231)-F(3,4)*F(182255500,2160231)*16*99/(17200*140);C=F(843941271446,71287623);e=F(11867800,213862869)
assert p==F(289429,8640924)
t=ceil(C/(p-e/24));g20,g24=2*ceil(F(t,1591)),2*ceil(F(t,886))
n=ceil(F(113176+7*g20+g24,16));n+=n%2
assert(t,g20,g24,n)==(379648,478,858,7338)
print('PASS: T1>=379648, oriented shelves >=478,858,7338.')

```
