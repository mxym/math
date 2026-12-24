# Exclusion of the entire zero-complementary-edge four-high branch

Zhang, Yongxian

**Theorem.** Within the selected rank-42, no-Fano, no-018/no-020/no-024 face with 48 actual Hoffman hosts, each host has at most **36 high partners** and consequently at least **11 low partners**. In its four-high K₄ setting this excludes the entire **e=0** case, where none of the three complementary old-double-seat pairs is adjacent. This does **not** exclude e=1,2,3, the entire four-high case, the entire rank, or the original graph problem.

By the preceding high cap only 37 needs to be eliminated. Assume a real C has 37 high and ten low partners. The same exact ADE, local and determinant screen now leaves 40 necessary types for k=1 and 17 for k=2; k=0 was already excluded at 35. The accompanying standard-library checker enumerates their complete lists; we give each terminal relaxation below.

## E₈ projection bounds with ten real lows

Use the already proved norm-two/norm-four low-field dichotomy whenever an E₈ and another root component occur. For k=1, if ≥28 high roots are selected in E₈, then a simultaneous mixed-shell pair is impossible by the preceding exact 27/27/20 bounds. With all normals norm four, at ≥28 the zero-product 14-element orbit was already excluded; the last zero-product 560-element orbit is now also excluded by the exact two-resource search (upper bound 27, 4,787 visited nodes). Product one had capacity 25. Therefore all projected directions have mutual absolute products two or three; the balanced-sign and negative-residual argument rules out seven actual lows, let alone ten. If all normals have norm two, the earlier E₇-perpendicular and orthogonal-pair arguments cap any nonparallel pair at 24. Thus all ten normals are ±e. Each sign can occur only five times, so both occur five times. For five lows with one signed normal, their residuals have squared norm four and mutual products ≤−1; zero total squared norm forces every pair product exactly −1 and hence all underlying physical low fields have product +1. Their singleton trace sites on C must consequently all be different. Every selected root with r·e=+1 contains all five positive singleton sites in its eight-trace; at most one such root exists since two distinct eight-traces of real high hosts meet in at most four. The negative layer likewise has at most one, and at most one of ±e can be selected. This contradicts even four E₈ roots. Therefore at k=1, ten real lows cannot coexist with ≥28 selected E₈ roots.

For k=2 with ≥30 E₈ roots, any root normal also fails: with zero or one doubled line the 28-line tight frame permits at most 29 roots; if ≥2 lines are doubled, there are at most 18 occupied lines, and at most four double lines by k=2, giving at most 22 roots. Selecting ±e itself allows at most 29. So only norm-four normals would remain, and already at ≥30 the ordinary low-pair orbit and signed-residual bound permits at most six actual lows. No k=2 type with ≥30 E₈ partners can occur here.

## Remaining root types

After the previous paragraph only two k=1 types survive. The type 4A₁+3A₂+E₈ requires 27 selected E₈ roots. The prior four-sign-class contradiction applies already at ≥25: norm saturation forces ±e, and integrality freezes the three A₂ signs up to simultaneous reversal, admitting only four physical lows. The only other type is A₁+E₆+E₇. The exhaustive maximal-product-one-seed algorithm from the earlier E₇ computation, now with the established no-affine-line bound at most **two** pairs per unordered sum, excludes 14 roots in E₆ and 22 in E₇. There are six/seven complete seed orbits respectively. This bounds the total at 1+13+21=35.

For k=2, once the E₈ rows have been removed, the six types are D₁₁, A₁+D₁₁, A₅+E₇, D₅+E₇, A₁+A₅+E₇, and 3A₁+A₄+E₇. Every E₇ row has total strictly less than 37 by the prior E₇≤25 and the usual A/D capacities. It remains to show that D₁₁ cannot even supply 36 selected roots.

Recall its 11-point simple support with common-neighbor count ≤4; only leaf edges may double. The previous stage already excluded 37 roots. If a≥1 leaves are present and we demand 36, the core requires at least 36−2a edges on 11−a vertices. Checking the balanced lower bound on Σd(d−1) versus the upper 4(11−a)(10−a), or the simpler complete-graph bound, excludes every a≥1.

With no leaves 36 roots are 36 simple edges. The complement now has 19 edges and degree sum 38, with the same exact inequality dᵢ+dⱼ≥5+2[ij is an edge]+codeg(i,j). Its minimum degree is ≥2; a vertex of degree ≤1 would require all ten others to have degrees ≥4. At most one vertex has degree two, and the vertices of degree ≤3 are independent. Let q be the number of vertices of degree ≥4. The low-degree sum is ≥32−3q, so q≤6 by the total 38, and q≥5 because the independent low sum cannot exceed 19. If there is a degree-two vertex, its two neighbors and the neighbor triples of every degree-three vertex are disjoint by the inequality. Those triples are thus on at most q−2≤4 points and any two may meet in at most one, which is impossible (there are at least four degree-three vertices). If all low degrees are three, the 11−q triples on q points have pairwise overlap ≤1. At q=5 they would consume 18 different point-pairs among ten. At q=6 they would consume all fifteen pairs: impossible since through each point the five available pairs would need to come in twos from the triples. Hence D₁₁ has at most 35 selected roots at k=2, and the last two types fail. This proves the 36-high bound.

## The integer contradiction for e=0

The four old hosts are pairwise high. Their total number of low contacts to the 44 outside hosts is therefore at least **4×11=44**. In the e=0 branch we already know n₃=0, n₄≤1, n₂≤18, and n₁≤4: doubled-B colors were excluded, so each color has at most one one-low host. Each nⱼ counts an outside host low to exactly j old hosts, with no repeated incidence. Consequently

    44 ≤ n₁+2n₂+4n₄ ≤ 4+36+4 = 44.

Equality forces n₁=4, n₂=18 and n₄=1 simultaneously. But the published [four-one-small plus all-small theorem](2026-12-24-M48-Y4-K4-saturated-four-single.md) proves n₂≤16 whenever n₁=4 and n₄=1 in this branch; its full checker and the 27 named base tables were independently replayed in commits ac1672ff0e36a51fb291dc9dc9631d07117a0a20 and 47f5b3dca3f382f0118e4e189dce5d81f0df014f. The contradiction covers **every** e=0 inventory without supposing a particular number of all-large outsiders.

## Exact standard-library replay

```python
"""Rational ADE and complement determinant screen for 43 actual high partners."""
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
 m=0;g=(2 if k==1 else 4)
 for a in range(1,(n+1)//2+1):
  b=n+1-a
  for u in range(a*b+1):
   h,r=divmod(u,b);q,s=divmod(u,a)
   if r*(h+1)*h+(b-r)*h*(h-1)<=g*a*(a-1) and s*(q+1)*q+(a-s)*q*(q-1)<=g*b*(b-1):m=max(m,u)
 return m
@lru_cache(None)
def dcap(n,k):
 m=0;g=(2 if k==1 else 4)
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
from fractions import Fraction as Fr
GH=[1,1,Fr(4,3),2,4,8,Fr(64,3),64,256]
def paramt(T,p,k):
 names=[a[1]for a in T];s=sum(a[2]%p==0 for a in T);rank=sum(a[0]for a in T)-s;d=21-2*k if p==3 else 20
 ambient=-1*(-1)**k if p==3 else -1;force=('A2'in names)if p==3 else ('A6'in names)
 if rank>d-2*force:return False
 if rank==d and cvol(T,p)!=ambient:return False
 if force and rank==d-2 and cvol(T,p)!=ambient*chi(-1,p):return False
 return True
def ccap2(t,k):
 if k==1 and t=="E8":return 31
 if k==2 and t=="E8":return 35
 if k==1 and t=="E7":return 22
 if k==0 and t=='E8':return 17
 if k==1 and t=='E6':return 14
 if k==2 and t=='E6':return 16
 return ccap(t,k)


from math import ceil,gamma,pi,factorial
def bi(d):
 m=(d+3)//2
 return (Fr(2000,3141)**d*factorial(d//2+1)**2) if not d%2 else Fr(2**d)*Fr(factorial(2*m),4**m*factorial(m))**2/Fr(3141,1000)**(d-1)

for k in (1,2):
 for target in (37,):
  hist=Counter();fine=Counter();rest=[]
  for r in range(1,20):
   d=22-r
   for T in types(r):
    if not paramt(T,3,k)or not paramt(T,7,k)or sum(ccap2(z[1],k)for z in T)<target:continue
    hist[r]+=1
    Hdet=prod(z[2]for z in T);D=Fr(21**d*Hdet,(49*3**(1+2*k)))
    # effective min22, no24; power Blichfeldt's corrected not exact when d>8, use weak upper gamma^d <= (4/pi)^d Gamma(1+d/2)^2
    gh=GH[d]if d<len(GH)else bi(d)
    if d in (9,10):
     num={9:6010,10:5954}[d];gh=min(gh,Fr(4**d*num*num,100000**2))
    if D*gh<22**d:continue
    s2=sum(2 if typ.startswith('D')and dim%2==0 else int(det%2==0)for dim,typ,det,_ in T)
    # each even index in saturation abates length by at most 2, j>=2^ceil((s2-d)/2)
    j=2**max(0,(s2-d+1)//2)
    if D*gh<22**d*j*j:continue
    fine[r]+=1;rest.append((tuple(z[1]for z in T),target-sum((8 if z[1]=='D5' and k==1 else ccap2(z[1],k))for z in T if z[1]!='E8')))
  print('rank tests',k,target,len(rest),rest,flush=True)
  assert len(rest)==(40 if k==1 else 17)
  if k==1:
   rare=[(T,n)for T,n in rest if 'E8'not in T or n<28]
   assert set(rare)=={(('A1','E6','E7'),0),(('A1','A1','A1','A1','A2','A2','A2','E8'),27)}
  else:
   rare=[T for T,n in rest if 'E8'not in T or n<30]
   assert set(rare)=={('D11',),('A1','D11'),('A5','E7'),('D5','E7'),('A1','A5','E7'),('A1','A1','A1','A4','E7')}
   for T in rare:
    if 'E7'in T:assert sum(25 if t=='E7' else ccap2(t,2)for t in T)<37
for a in range(1,11):
 n=11-a;u=36-2*a
 if u<=n*(n-1)//2:
  q,s=divmod(2*u,n);assert s*(q+1)*q+(n-s)*q*(q-1)>4*n*(n-1)
print('D11 nonempty leaf cases at 36: core bounds strict')
"""Weyl-stabilizer coverage of full E7/E8: no acute 23/32-point family with all two-root sum classes of size at most three."""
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

def mx(M,q):
 st=list(bititer(M));v=st[0];seedz=[]
 def rec(S,C,R):
  if len(S)>=2:seedz.append(S)
  for j in orbitreps(C,R):rec(S+(j,),C&F[j],[t for t in R if IP[t][j]==0])
 rec((v,),F[v]&M,[r for r in st if IP[r][v]==0])
 ps=[[tuple(x+y for x,y in zip(a,b))for a in E]for b in E];id0={}
 ps=[[id0.setdefault(p,len(id0))for p in row]for row in ps];from collections import Counter
 for S in seedz:
  N=M;A=M
  for v in S:N&=G[v];A&=F[v]
  N&=~A
  U=Counter(ps[u][v]for u,v in combinations(S,2));hits=0
  def dfs(S,N):
   nonlocal hits;hits+=1
   if len(S)>=q:return True
   pos=[];c=[];W=N;u=0
   while W:
    W0=W;u+=1
    while W0:
     a=W0&-W0;k=a.bit_length()-1;W^=a;W0&=(~a)&~G[k];pos.append(k);c.append(u)
   for v,b in reversed(list(zip(pos,c))):
    if len(S)+b<q:return False
    N^=1<<v;J=[ps[v][i]for i in S]
    if any(U[j]==2 for j in J):continue
    for j in J:U[j]+=1
    if dfs(S+(v,),N&G[v]):return True
    for j in J:U[j]-=1
   return False
  assert not dfs(S,N),(len(st),q,S)
  print('ambient, target, seed, nodes',len(st),q,len(S),hits,flush=True)
mx(Z[0],22)

f=next(bititer(F[0]));Y=Z[0]&Z[f];assert Y.bit_count()==72;mx(Y,14)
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

Q4=set()
for i in range(8):
 for a in(-4,4):
  v=[0]*8;v[i]=a;Q4.add(tuple(v))
 for a in product((-1,1),repeat=8):
  v=list(a);v[i]*=3
  if sum(v)%4==0:Q4.add(tuple(v))
for s in combinations(range(8),4):
 for a in product((-2,2),repeat=4):
  v=[0]*8
  for i,z in zip(s,a):v[i]=z
  Q4.add(tuple(v))
Q4=sorted(Q4);assert len(Q4)==2160
SHELL=[E,Q4];zbook={}
def ip(a,b):return sum(x*y for x,y in zip(a,b))//4
def xorbs(Y,refids):
 S=set(Y);R=[]
 while S:
  h=min(S);S.remove(h);todo=[h];sz=0
  while todo:
   v=todo.pop();sz+=1
   for i in refids:
    t=ip(E[i],v)
    if not t:continue
    w=tuple(x-t*y for x,y in zip(v,E[i]))
    if w in S:S.remove(w);todo.append(w)
  R.append((h,sz))
 return R
ALLSET=tobits(range(240))
def cases():
 for iz,shell in enumerate(SHELL):
  z=shell[0];st=[i for i,r in enumerate(E)if ip(z,r)==0]
  for iw,WW in enumerate(SHELL[iz:],iz):
   for w,size in xorbs(WW,st):
    if w==z or w==tuple(-a for a in z):continue
    if ip(z,w)<0:continue
    M=tobits(i for i,r in enumerate(E)if abs(ip(z,r))in (1,2)and abs(ip(w,r))in (1,2));sg=[r for r in st if ip(w,E[r])==0]
    ky=(iz,iw,ip(z,w),size)
    yield ky,M,sg,z,w
X=list(cases());print('pair reps',len(X),[(ky,M.bit_count())for ky,M,sg,z,w in X],flush=True)

GID={};sid=[[GID.setdefault((0,tuple(a+b for a,b in zip(r,s))),len(GID))for r in E]for s in E]
def sub(x,y):
 w=tuple(a-b for a,b in zip(x,y));return (1,min(w,tuple(-a for a in w)))
did=[[GID.setdefault(sub(r,s),len(GID))if IP[i][j]==1 else -1 for j,s in enumerate(E)]for i,r in enumerate(E)]
def mc(M,sg,k,prior):
 best=prior;nodes=0;g=2*k
 ct=[0]*len(GID)
 def solve(C,U):
  nonlocal best,nodes;nodes+=1
  if len(U)>best:best=len(U)
  if len(U)+C.bit_count()<=best:return
  os=[];bc=[];W=C;c=0
  while W:
   Y=W;c+=1
   while Y:
    b=Y&-Y;j=b.bit_length()-1;W^=b;Y&=~b&~G[j];os.append(j);bc.append(c)
  for j,b in reversed(list(zip(os,bc))):
   if len(U)+b<=best:return
   C^=1<<j;ids=[sid[i][j]for i in U]+[did[i][j]for i in U if IP[i][j]==1]
   if any(ct[t]==g for t in ids):continue
   for t in ids:ct[t]+=1
   solve(C&G[j],U+(j,))
   for t in ids:ct[t]-=1
 for j in orbitreps(M,sg):solve(M&G[j],(j,))
 return best,nodes
for ky,M,sg,z,w in X:
 if ky==(1,1,0,560):
  bb,nn=mc(M,sg,1,27);assert bb==27;print('upper',ky,bb,nn,flush=True)

feas=[(a,b,c)for a in range(5)for b in range(19)for c in range(2)if a+2*b+4*c>=44];assert feas==[(4,18,1)];assert not any(not(a==4 and c==1 and b>16)for a,b,c in feas);print('all e=0 low-incidence inventories excluded')

```
