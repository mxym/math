# The selected M48/Y4 four-high case is impossible in every complementary-edge mask

Zhang, Yongxian

**Theorem.** In the specified rank-42, no-Fano, no-018/no-020/no-024 M48/Y4 palette, there cannot be **four** native 22-point Hoffman hosts each meeting all four fixed native 444 sets in the high value 16. The zero complementary-edge mask was [excluded earlier](https://github.com/mxym/math/commit/fb70dbafaae3393ba66bde9f359069195e5031af); this proof excludes **all the nonzero masks**, including the case without an all-small host. This is not a proof against arbitrary four-cliques of hosts with pairwise intersection eight, against M48/Y4 with fewer four-high hosts, against all rank 42, or against the Conway 99 graph.

As a direct corollary the original four 444 sets against these 48 hosts have at most **102 high flags**, since every host not four-high has at most two. If the four-mark core has d=6 it has no four-high host already; the proof here concerns d=13. No attainment of the bounds is claimed.

## Exact inputs and what is counted

Write C₀,…,C₃ for the four purported old four-high hosts. They are mutually high (pair intersection eight). Among the 99 physical points one has all four old labels (p), twelve occupy triples (three Sᵢ missing each i), six occupy pairs (one Qᵢⱼ each), and the four single-label pools Xᵢ each have nine points. The remaining points split into the 20 old-empty X points and the 24 points of O. The only adjacencies among the nineteen named points p,S,Q are possible edges between complementary Q pairs. Permuting labels reduces the nonzero masks to binary masks **1,3,7**, respectively one, two, three edges. The double-transposition subgroup acts transitively on the old labels while preserving any such mask. This derives from the [four-high geometry](2026-12-24-M48-Y4-four-high-hosts.md) and the [25/44 physical station tables](2026-12-24-M48-Y4-K4-bin-station-cap.md).

For each of the 44 actual outside hosts let j be the number of its one-point contacts with the four Cᵢ. All other contacts are 8. The established limits are: at most two one-small hosts per choice of its small label, at most three two-small hosts per unordered pair of small labels, at most one three-small host per choice of its unique large label, and at most one all-small host. The [thirteen-low theorem](https://github.com/mxym/math/commit/4bd99283b1435211be021bfb77169379592b7d69) says that each Cᵢ has at least thirteen actual low partners. As every other old C is high, these lows all come from the outsiders. The total is at least 52, so the number t of three-small hosts must be **2, 3, or 4** (8+2·18+3+4=51).

Use the complete surviving individual named-profile orbits from the earlier [one-small](2026-12-24-M48-Y4-K4-eight-high-clique.md) and [three-small](2026-12-24-M48-Y4-K4-three-small-four.md) proofs; they are necessary profiles, not claimed occurrences. The checker regenerates their old indexing, restores every permutation preserving the edge mask, and then expands the named S memberships. The one-small orbit indices at masks 1,3,7 are (2,4,5,9,16), (2,4,5,6,9,16), (1,3,4,9). For three-small they are (11,12,13), (11,12,13), (6,7). Two-small hosts with small pair {i,j} have exactly one point each in Sᵢ,Sⱼ, the complementary Q, five points in each complementary X pool, three old-empty, six O. All nine assignments of the two named seats are allowed in the test. Two distinct hosts from that channel meet in eight (at least the Q and one common point of each nine-pool).

Let f∈{0,1} record the presence of an all-small outsider. It has no I point by the angular chart, four O points and at most one Q through each name. Its actual Q set is a matching not containing both ends of a physical edge. If f=1, the 25-station single-host calculation excludes every nonempty such Q set: the squared residual 22−vᵀG⁻¹v is strictly negative for each. The remaining footprint has one point in each Xᵢ, fourteen old-empty and four O. This single-host test is included for all three masks.

## Real Gram and trace tests

For a host H the negative indicator has squared norm 22. Take the positive-definite Gram G of the 25 real anchors: the constant 1, the signed field s=1_I−1_O, the four negative old indicators, and the nineteen station vectors (3 Id−A)eₓ on the named points. Its products v with −1_H are −22, either 4 or −3 according to the known h flag, its four old intersection sizes, and 4−7[ x∈H ]. All of G is defined explicitly in the checker, including both endpoints of each possible physical edge. Consequently, if proposed host indicators have Gram P with off-diagonal entries 1 or 8, the real residual matrix **P−VᵀG⁻¹V must be positive semidefinite**. Equality is handled, never rounded away.

For each pair of proposed hosts, take their exact named intersection and add the ordinary sharp two-set overlap intervals in each remaining physical bin of size 9,9,9,9,20,24. If the proposed pair and both its contacts with an old Cᵢ are high, their triple intersection is three or four; intersect the allowed Xᵢ overlap interval with the exact 3/4 bounds after subtracting the named part in Cᵢ. The set of full intersection choices is the subset of {1,8} surviving these tests and the two-column residual Gram requirement. Three hosts through p cannot all meet only in p, by native fourth-host completion and the [I-center exclusion](2026-12-24-M48-Y4-K4-native-fan-centers.md). No such restriction is imposed on triples not all through this point. Further correlations may be omitted since the search is a relaxation used only to prove impossibility.

Fix the set L of the t unique large labels of the three-small hosts. For t=3 it is sufficient to fix the omitted label, for t=4 there is no choice. For each f, enumerate all profile assignments and allowed true pair intersections, keeping every PSD initial Gram. Within each three-site S class, keep one representative of each *complete membership pattern* relative to all earlier named hosts, not merely its number of occupied seats. This uses permutations of labels in necessary data (not a presumption that an actual graph admits an automorphism). The original raw group/action and each previous host are retained when a new one is added. Repeated profiles and repeated numerical vectors are allowed for distinct physical hosts.

For a fixed old color i, put aᵢ for its number of one-small partners and bᵢⱼ for the number of two-small partners with small pair {i,j}. Its degree requirement is exactly the necessary inequality

    aᵢ + Σ_(j≠i) bᵢⱼ ≥ 13−t+[i∈L]−f.

For each base, independently for each i, test 0,1,2 actual same-i one-small hosts, enumerating all compatible named memberships and all possible full Gram entries. Hosts of that same small color meet each other in eight since each occupies at least three of the four points {p}∪Sᵢ. With these rows fixed, compute, for each of the three two-small channels of i separately, the largest allowed count 0,1,2,3. In a channel each selected candidate may use any of its nine named assignments and any allowed full-contact vector to the current fixed base. Using the same candidate twice or three times is explicitly tested: such off-diagonal full contacts are eight, not 22. Determine which one-, two- or three-element multiset can coexist in a PSD augmentation, and give the color the sum of these three individually maximal counts. This is an **upper bound** on the physical simultaneous supply because different channels are not required to agree with one another. If not even this relaxed sum meets the threshold, that old color cannot occur. Failure at just one of the four required colors eliminates the whole base. Thus no chosen colored host or angle can be discarded merely because a different realization also exists.

## Exhaustion

If t=2 and f=0 the maximum low incidence is 8+36+6=50<52, so an all-small host is required. At either of the two large colors i the threshold above equals 11, requiring two one-small and **all three** two-small channels saturated. For this test only that one three-small host and the all-small host need be fixed. On restoring all labelings and full-contact choices their extensions to two one-small hosts give the following counts, split by the single three-small footprint:

| mask | exact four-row base counts | bases permitting (3,3,3) |
|---:|---|---:|
| 1 | 2, 2, 11, 1 | 0 |
| 3 | 9, 16, 5, 16, 5 | 0 |
| 7 | 22, 16, 22, 16, 22, 16 | 0 |

For t=3 or 4 the following counts are named necessary *initial Gram tables*, not graph counts, and need not be disjoint graph-isomorphism classes. All **6,017** are eliminated by the old-color threshold.

| mask | three-small; f=0 | three-small; f=1 | four-small-labels represented by four three-small hosts; f=0 | same; f=1 | passing |
|---:|---:|---:|---:|---:|---:|
| 1 | 119 | 73 | 251 | 95 | 0 |
| 3 | 273 | 153 | 694 | 146 | 0 |
| 7 | 554 | 353 | 2,391 | 915 | 0 |

**Independent numerical implementations.** The standalone Python checker has two exact backends for the decisive augmented PSD and channel-capacity computation. One takes a positive-definite principal block, its exact rational inverse, checks dependencies, then forms Schur residuals and their two- and three-row determinants. The other never uses that inverse: it transports every candidate through fraction-free symmetric Bareiss elimination with verified exact division and null-pivot handling, then checks pair overlaps and small PSD matrices by successive integral elimination. Both independently compute the possible added counts and fail every base, and their per-size extension statistics are compared. They share the documented physical inputs and named-profile generator; these are not two unrelated theoretical reductions. The checker also offers the alternate engines separately. Example: `python -I checker.py 7 both`; use `all both` for the three nonzero masks. All logic uses Python integers or rational fractions.

Together with the previous e=0 exclusion, this closes the entire specified **four-four-high-host** subcase. At most three four-high hosts remain possible in this M48/Y4 branch.

## Standalone exact checker (`checker.py`)

```python
"""Selected M48/Y4 four-high face: exact old-color low-incidence necessary domain.
Default replay runs both exact extension engines. Optional arguments: mask (1,3,7,all),
then backend (both,schur,bare). No external packages or floating-point decisions.
"""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
pairs=list(combinations(range(4),2))
def occ(b,k):return b>>k&1
def info(z):
 h,L,p,S,Q,X,Z,O=z;i=sum(S)+p;l=4-L.bit_count();return h,l,i,p,54-7*(2*l+i+p),Q.bit_count()
@cache
def named():
 Z=[]
 for h,L,p in product((0,2),range(16),range(2)):
  l=4-L.bit_count()
  for S in product(range(4),repeat=4):
   i=sum(S)+p;sc=54-7*(2*l+i+p)
   if sc not in (-2,5,12,19) or sc==19 and h!=0 or sc==-2 and (h,l)!=(0,4):continue
   o=i+(4 if h==0 else -3)
   if not 0<=o<=22-i:continue
   for Q in range(64):
    if any(occ(L,k)*occ(L,j)and not 3<=i-S[k]-S[j]+occ(Q,ki)<=4 for ki,(k,j)in enumerate(pairs)):continue
    X=tuple((8 if occ(L,k)else 1)-i+S[k]-sum(occ(Q,t)for t,jk in enumerate(pairs)if k in jk)for k in range(4))
    if min(X)<0 or max(X)>9:continue
    z=22-i-o-Q.bit_count()-sum(X)
    if 0<=z<=20 and (not p or z<=12):Z.append((h,L,p,S,Q,X,z,o))
 return Z

from fractions import Fraction as F
from math import lcm
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(A,x):return [dot(r,x)for r in A]
def inv(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  d=A[i][i];assert d>0;A[i]=[v/d for v in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    t=A[j][i];A[j]=[q-t*v for q,v in zip(A[j],A[i])]
 return [z[n:]for z in A]
def gram(e):
 T=[set(range(4))]+[set(range(4))-{j}for j in range(4)for t in range(3)]+[set(x)for x in pairs]
 A=[[0]*25 for i in range(25)]
 def put(i,j,x):A[i][j]=A[j][i]=x
 for j,h in enumerate([-9,1,2,2,2,2]+[1]*19):put(0,j,-11*h)
 put(1,1,37)
 for j in range(4):
  put(1,2+j,-10)
  for k in range(j,4):put(2+j,2+k,22 if j==k else 8)
 for i,t in enumerate(T):
  put(1,6+i,9 if i<13 else 2)
  for j in range(4):put(2+j,6+i,4-7*(j in t))
  for j in range(i,len(T)):
   if i==j:v=23
   elif t&T[j]:v=2
   else:
    U=t if 0 in t else T[j];v=2-7*occ(e,next(x for x in U if x)-1)
   put(i+6,j+6,v)
 return A
def vector(z):
 h,L,p,S,Q,X,Z,O=z
 return [-22,4 if not h else -3,*[8 if occ(L,j)else 1 for j in range(4)],4-7*p,*[4-F(7*k,3)for k in S for _ in range(3)],*[4-7*occ(Q,j)for j in range(6)]]
import json,zlib,base64,itertools
def eper(e,perm):
 def oldbit(i,j):
  p={i,j};q=p if 0 in p else set(range(4))-p
  return occ(e,next(v for v in q if v)-1)
 return sum(oldbit(perm[0],perm[j])<<(j-1) for j in (1,2,3))
def transform(z,pm):
 h,L,p,S,Q,X,E,O=z
 return h,sum(occ(L,j)<<i for i,j in enumerate(pm)),p,tuple(S[j]for j in pm),sum(occ(Q,pairs.index(tuple(sorted((pm[k],pm[l])))))<<i for i,(k,l)in enumerate(pairs)),tuple(X[j]for j in pm),E,O

from itertools import permutations
L1={1:[2,4,5,9,16],3:[2,4,5,6,9,16],7:[1,3,4,9]}
L3={1:[11,12,13],3:[11,12,13],7:[6,7]}
def forms(e,l,live):
 P=[pm for pm in permutations(range(4))if eper(e,pm)==e]
 T=sorted({min(transform(z,pm)for pm in P)for z in named()if 4-z[1].bit_count()==l})
 return sorted({transform(T[x],pm)for x in live for pm in P})


def setup(e):
 global G,den,I
 G=inv(gram(e));den=lcm(*(x.denominator for row in G for x in row));I=tuple(tuple(int(den*y)for y in row)for row in G)
 projvec.cache_clear();inn.cache_clear();pair.cache_clear()
S=tuple(frozenset(range(1+3*i,4+3*i))for i in range(4))
old=tuple(frozenset({0}|set.union(*(set(S[j])for j in range(4)if i!=j))|{13+t for t,pa in enumerate(pairs)if i in pa})for i in range(4))
sizes=(9,9,9,9,20,24)
def build(h,L,M,x):
 v=(-22,(4 if h==0 else -3),*[8 if occ(L,k)else 1 for k in range(4)],*[4-7*(t in M)for t in range(19)])
 return v,frozenset(M),tuple(x),L
@cache
def one(i,b):
 a=not b;M={0}|set(S[i])|{13+j for j,pa in enumerate(pairs)if i not in pa and a}
 if a:M.remove(1+3*i)
 return build(0 if a else 2,15^(1<<i),M,[0 if i==k else (3 if a else 4)for k in range(4)]+[0 if a else 5,7 if a else 1])
@cache
def four(M):
 X=[1-sum(occ(M,j)for j,pa in enumerate(pairs)if k in pa)for k in range(4)]
 return build(0,0,{13+j for j in range(6)if occ(M,j)},X+[18-sum(X)-M.bit_count(),4])
@cache
def two(i,j,a,b):
 peers=tuple(k for k in range(4)if k not in(i,j))
 return build(0,sum(1<<k for k in peers),{1+3*i+a,1+3*j+b,13+pairs.index(peers)},[5*int(k in peers)for k in range(4)]+[3,6])
@cache
def projvec(v):return tuple(mv(I,v))
@cache
def inn(r,s):return dot(projvec(r[0]),s[0])
@cache
def pair(r,s):
 u=r[1]&s[1];R=[];a=22*den-inn(r,r);b=22*den-inn(s,s)
 for k in (1,8):
  lo=hi=len(u)
  for j,(p,q,N)in enumerate(zip(r[2],s[2],sizes)):
   ml=max(0,p+q-N);mh=min(p,q)
   if j<4 and k==8 and occ(r[3]&s[3],j):
    A=len(old[j]&u);ml=max(ml,3-A);mh=min(mh,4-A)
   if ml>mh:break
   lo+=ml;hi+=mh
  else:
   x=k*den-inn(r,s)
   if lo<=k<=hi and x*x<=a*b:R.append(k)
 return tuple(R)
# Fraction-free PSD completion, allowing zero pivots only with zero row.
from math import gcd
def okay(M):
 while M:
  a=M[0][0];col=M[0][1:]
  if a<0:return False
  if a==0:
   if any(col):return False
   M=[row[1:]for row in M[1:]];continue
  NN=[[a*v-M[0][i+1]*col[j]for j,v in enumerate(row[1:])]for i,row in enumerate(M[1:])]
  if not NN:return True
  d=0
  for r in NN:
   d=gcd(d,*r)
  if d>1:NN=[[x//d for x in r]for r in NN]
  M=NN
 return True
def walks(rows,base=()):
 n=len(rows);D=[[inn(r,s)for s in rows]for r in rows];P=[[pair(r,s)for s in rows]for r in rows]
 def go(A):
  m=len(A)
  if m==n:yield A;return
  for z in product(*(P[m][k]for k in range(m))):
   AA=tuple(tuple((*r,z[i]))for i,r in enumerate(A))+(tuple((*z,22)),)
   if any(0 in rows[i][1] and 0 in rows[j][1] and 0 in rows[k][1] and AA[i][j]==AA[i][k]==AA[j][k]==1 for i,j,k in combinations(range(m+1),3)):continue
   if not okay([[den*value-D[i][j]for j,value in enumerate(r)]for i,r in enumerate(AA)]):continue
   yield from go(AA)
 return go(base)

def virtual(z,arr=None):
 h,L,p,S,Q,X,E,O=z;M={0}if p else set()
 for j,s in enumerate(S):
  V=arr[j]if arr else (range(s));M|={1+3*j+t for t in V}
 M|={13+j for j in range(6)if occ(Q,j)}
 return build(h,L,M,X+(E,O))
@cache
def formD(i,j):return next(z for z in named()if z[1]==15^(1<<i)^(1<<j))
def Drows(i,j,labels):return tuple(two(i,j,a,b)for a,b in labels)
@cache
def basicPats(n,A,B):
 P=lambda a: [pm for pm in permutations(range(3)) if all(pm[i]==i for i in a)]
 R=set()
 for p in combinations_with_replacement(tuple(product(range(3),repeat=2)),n):
  R.add(min(tuple(sorted((f[a],g[b])for a,b in p))for f in P(A)for g in P(B)))
 return sorted(R)
def tsat(base,A,i,j,n):
 U=[sorted({(x-1)%3 for r in base for x in r[1] if x in S[t]})for t in(i,j)]
 for pat in basicPats(n,tuple(U[0]),tuple(U[1])):
  ds=Drows(i,j,pat)
  if next(walks(base+ds,A),None) is not None:return True
 return False

@cache
def namedrows(z):
 opts=[list(combinations(range(3),s))for s in z[3]]
 return tuple(virtual(z,x)for x in product(*opts))
def twoones(e,i):
 W=[z for z in forms(e,1,L1[e])if z[1]==(15^(1<<i))];T=[]
 for ix,a in enumerate(W):
  ra=virtual(a)
  for b in W[ix:]:
   keys=set()
   for rb in namedrows(b):
    K=tuple(len(S[j]&ra[1]&rb[1])for j in range(4))
    if K in keys:continue
    keys.add(K)
    if 8 not in pair(ra,rb):continue
    T.append((ra,rb))
 return T

from functools import lru_cache
def canonrows(base,z):
 seen=set()
 for v in namedrows(z):
  key=tuple(sorted(tuple(int(x in r[1])for r in base+(v,))for x in S[i])for i in range(4))
  k=str(key)
  if k not in seen:seen.add(k);yield v

qset=tuple(j for j in range(64)if all(sum(occ(j,t)for t,p in enumerate(pairs)if i in p)<=1 for i in range(4)))
def goodQ(e,q):
 return not any(occ(e,a-1) and all(occ(q,pairs.index(tuple(sorted(P))))for P in ({0,a},set(range(4))-{0,a}))for a in (1,2,3))
def qtransform(q,pm):return sum(occ(q,pairs.index(tuple(sorted((pm[k],pm[l])))))<<i for i,(k,l)in enumerate(pairs))
def fronts(e,smallmask,q):
 P=[pm for pm in permutations(range(4))if eper(e,pm)==e]
 big=sum(1<<j for j in range(4)if j in smallmask)
 pmL=lambda m,pm:sum(occ(m,j)<<i for i,j in enumerate(pm))
 return (big,-1 if q is None else q)==min((pmL(big,pm),-1 if q is None else qtransform(q,pm))for pm in P)
def stage3(e,bigL,q):
 forms3=forms(e,3,L3[e]);T=tuple(tuple(z for z in forms3 if z[1]==1<<i)for i in bigL)
 def rec(ix,rows,A,zs):
  if ix==len(T):yield rows,A,zs;return
  for z in T[ix]:
   for v in canonrows(rows,z):
    rr=rows+(v,)
    for mm in walks(rr,A):yield from rec(ix+1,rr,mm,zs+(z,))
 row=(four(q),)if q is not None else ()
 A=((22,),)if row else ()
 return rec(0,row,A,())

def growones(rows,A,e,i,m=2):
 W=[z for z in formsFast(e,1)if z[1]==15^(1<<i)]
 def rec(R,aa,k,off):
  if k==m:yield R,aa;return
  for h in range(off,len(W)):
   for v in canonrows(R,W[h]):
    rr=R+(v,)
    for bb in walks(rr,aa):
     if k==1 and bb[-1][-2]!=8:continue
     yield from rec(rr,bb,k+1,h)
 yield from rec(rows,A,0,0)
@cache
def formsFast(e,l):return forms(e,l,L1[e]if l==1 else L3[e])

class Fast:
 def __init__(self,R,A):
  self.R=R;self.A=A;n=len(R);N=[[den*A[i][j]-inn(R[i],R[j])for j in range(n)] for i in range(n)];U=[[F(x)for x in row]for row in N];I=[]
  for i in range(n):
   d=U[i][i];assert d>=0
   if not d:
    assert not any(U[i][j]for j in range(i+1,n));continue
   I.append(i)
   for j in range(i+1,n):
    for k in range(i+1,n):U[j][k]-=U[j][i]*U[i][k]/d
  W=inv([[N[i][j]for j in I]for i in I])if I else []
  u=lcm(*(v.denominator for row in W for v in row));self.J=[[int(v*u)for v in row]for row in W];self.u=u;self.idx=I;self.dep=[(i,[N[i][j]for j in I])for i in range(n)if i not in I];self.mem={}
 def items(self,v):
  if v in self.mem:return self.mem[v]
  R,A=self.R,self.A;P=[pair(r,v)for r in R];T=[]
  for ang in product(*P):
   if 0 in v[1] and any(0 in R[i][1] and 0 in R[j][1] and A[i][j]==ang[i]==ang[j]==1 for i,j in combinations(range(len(R)),2)):continue
   x=[den*t-inn(v,r)for t,r in zip(ang,R)];b=[x[i]for i in self.idx];c=mv(self.J,b);n=self.u*(22*den-inn(v,v))-dot(b,c)
   if n<0 or any(dot(row,c)!=self.u*x[i]for i,row in self.dep):continue
   T.append((v,b,c,n,ang))
  self.mem[v]=T;return T
 def dmax(self,i,j,cut=3):
  T=[x for a,b in product(range(3),repeat=2)for x in self.items(two(i,j,a,b))]
  if not T:return 0
  if cut<=1:return 1
  # all these actual hosts include the complementary double and at least one
  # physical point of each of its two nine-pools: their mutual full angle is eight.
  M=[]
  for a,z in enumerate(T):
   M.append([])
   for h,y in enumerate(T[:a+1]):
    x=self.u*(8*den-inn(z[0],y[0]))-dot(z[1],y[2])
    M[a].append(x if x*x<=z[3]*y[3] and 8 in pair(z[0],y[0])else None)
  best=1
  for a in range(len(T)):
   for b in range(a+1):
    ab=M[a][b]
    if ab is None:continue
    best=2
    if cut<=2:return 2
    aa=T[a][3];bb=T[b][3]
    for c in range(b+1):
     ac=M[a][c];bc=M[b][c]
     if ac is None or bc is None:continue
     cc=T[c][3]
     if aa*bb*cc+2*ab*ac*bc-aa*bc*bc-bb*ac*ac-cc*ab*ab>=0:return 3
  return best
def cen(e,R,A,i,w,stat):
 for k in range(2,-1,-1):
  if 9+k<w:break
  for rr,aa in growones(R,A,e,i,k)if k else [(R,A)]:
   stat['k'+str(k)]+=1;ff=Fast(rr,aa);b=0
   for ix,j in enumerate([j for j in range(4)if j!=i]):
    need=w-k-b-3*(2-ix)
    if need<=0:b+=ff.dmax(*sorted((i,j)),3);continue
    d=ff.dmax(*sorted((i,j)),3);b+=d
    if d<need:break
   if b+k>=w:return True
 return False
def scan(e,L,q):
 n=len(L);m=int(q is not None);H=Counter();out=[]
 for R,A,z in stage3(e,L,q):
  H['all']+=1;ok=True
  for i in list(L)+[i for i in range(4)if i not in L]:
   if not cen(e,R,A,i,13-n+int(i in L)-m,H):ok=False;break
  if ok:out.append((R,A,z))
 H['passed']=len(out);print('degree13',e,L,q,dict(H),flush=True);return out

# Integer fraction-free elimination, independent of the rational inverse/reduced Gram method.
class Bare:
 def __init__(self,R,A):
  self.R=R;self.A=A;n=len(R);B=[[den*A[i][j]-inn(R[i],R[j])for j in range(n)]for i in range(n)];self.steps=[];d=1;self.mem={}
  for i in range(n):
   p=B[i][i];assert p>=0
   if not p:
    assert all(B[i][j]==0 for j in range(i+1,n));self.steps.append((0,0,()));continue
   row=tuple(B[i][i+1:]);self.steps.append((p,d,row))
   for j in range(i+1,n):
    for k in range(j,n):
     v=p*B[j][k]-B[j][i]*B[i][k];q,rem=divmod(v,d);assert rem==0;B[j][k]=B[k][j]=q
   d=p
 def red(self,r,vec=None):
  R=self.R;A=self.A;angle=[pair(t,r)for t in R];zz=[]
  for a in product(*angle):
   if 0 in r[1] and any(0 in R[i][1]&R[j][1] and A[i][j]==a[i]==a[j]==1 for i,j in combinations(range(len(R)),2)):continue
   y=[den*v-inn(t,r)for t,v in zip(R,a)];nn=22*den-inn(r,r);vals=[]
   for i,(p,d,row) in enumerate(self.steps):
    b=y[i];vals.append(b)
    if not p:
     if b:break
     continue
    nn,rem=divmod(p*nn-b*b,d);assert rem==0
    if nn<0:break
    for j,m in enumerate(row,i+1):
     q,rem=divmod(p*y[j]-b*m,d);assert rem==0;y[j]=q
   else:zz.append((r,tuple(vals),nn))
  return zz
 def xprod(self,a,b):
  if 8 not in pair(a[0],b[0]):return None
  c=8*den-inn(a[0],b[0])
  for (p,d,_),v,w in zip(self.steps,a[1],b[1]):
   if p:
    c,rem=divmod(p*c-v*w,d);assert rem==0
  return c if c*c<=a[2]*b[2]else None
 def chan(self,i,j):
  opt=[v for r in (two(i,j,x,y)for x,y in product(range(3),repeat=2)) for v in self.red(r)]
  if not opt:return 0
  n=len(opt);adj=[{}for _ in opt];haspair=False
  for a,b in combinations_with_replacement(range(n),2):
   c=self.xprod(opt[a],opt[b])
   if c is not None:adj[a][b]=adj[b][a]=c;haspair=True
  if not haspair:return 1
  for a in range(n):
   for b,x in adj[a].items():
    if b<a:continue
    for c in adj[a].keys()&adj[b].keys():
     if c<b:continue
     dd=[[opt[a][2],x,adj[a][c]],[x,opt[b][2],adj[b][c]],[adj[a][c],adj[b][c],opt[c][2]]]
     if okay(dd):return 3
  return 2
def recover(e,R,A,oldbig,qflag,stats):
 for i in list(oldbig)+[i for i in range(4)if i not in oldbig]:
  floor=13-sum(i!=l for l in oldbig)-qflag;works=False
  for k in (2,1,0):
   if k+9<floor:continue
   for R2,A2 in growones(R,A,e,i,k)if k else [(R,A)]:
    stats[k]+=1;g=Bare(R2,A2);v=k;J=[j for j in range(4)if j!=i]
    for j in J:
     v+=g.chan(*sorted((i,j)))
     if v+3*(len(J)-J.index(j)-1)<floor:break
    if v>=floor:works=True;break
   if works:break
  if not works:return False
 return True
def brute_all(e,ig,q):
 rows=Counter();total=0;out=0
 for R,A,z in stage3(e,ig,q):
  total+=1;out+=recover(e,R,A,ig,int(q is not None),rows)
 print('independent bare',e,ig,q,total,out,dict(rows),flush=True);return total,out

def verify(e,mode):
 setup(e)
 assert sum(1 for q in qset if goodQ(e,q) and 22*den-inn(four(q),four(q))>=0)==1
 assert 22*den-inn(four(0),four(0))>=0
 # A point-fixed V4 subgroup acts transitively on each old name for every edge mask.
 # Thus both a singleton old large label and the omitted label in a triple normalize.
 grp=[p for p in permutations(range(4))if eper(e,p)==e]
 assert {p[0]for p in grp}==set(range(4))
 armCounts={1:[2,2,11,1],3:[9,16,5,16,5],7:[22,16,22,16,22,16]}
 seen=[]
 for R,A,z in stage3(e,(0,),0):
  h=Counter()
  if mode in ('both','schur'):assert not cen(e,R,A,0,11,h)
  n=0
  if mode in ('both','bare'):
   for rr,aa in growones(R,A,e,0,2):
    n+=1;raw=Bare(rr,aa);assert any(raw.chan(0,j)<3 for j in (1,2,3))
  else:n=h['k2']
  if mode=='both':assert n==h['k2']
  seen.append(n)
 assert seen==armCounts[e];print('two three-small: complete single-special joint base counts',e,seen,'no possible',flush=True)
 C={1:{(3,0):119,(3,1):73,(4,0):251,(4,1):95},3:{(3,0):273,(3,1):153,(4,0):694,(4,1):146},7:{(3,0):554,(3,1):353,(4,0):2391,(4,1):915}}
 for nold in (3,4):
  L=tuple(range(nold))
  for flag in (0,1):
   cnt=0;cs=Counter();cb=Counter()
   for R,A,z in stage3(e,L,(0 if flag else None)):
    cnt+=1
    if mode in ('both','schur'):
     first=all(cen(e,R,A,i,13-nold+int(i in L)-flag,cs) for i in list(L)+[i for i in range(4)if i not in L])
     assert not first
    if mode in ('both','bare'):assert not recover(e,R,A,L,flag,cb)
   assert cnt==C[e][nold,flag]
   if mode=='both':assert all(cs['k'+str(k)]==cb[k]for k in (0,1,2))
   print('mask, three-small, all-small, starting Grams, passing Grams',e,nold,flag,cnt,0,'extension tests',dict(cs),dict(cb),flush=True)
if __name__=='__main__':
 import sys
 mask=sys.argv[1]if len(sys.argv)>1 else 'all';mode=sys.argv[2]if len(sys.argv)>2 else 'both'
 assert mask in ('1','3','7','all') and mode in ('both','schur','bare')
 for e in ((1,3,7)if mask=='all'else (int(mask),)):verify(e,mode)
 print('PASS: every nonzero complementary-edge mask of the selected four-high face excluded.')

```
