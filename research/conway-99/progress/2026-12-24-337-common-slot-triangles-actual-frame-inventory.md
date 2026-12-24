# Across all slots: a finite actual capacity for 337 triangles on each matched 016 frame

Zhang, Yongxian

Let T_j count actual unordered radius-eight triangles of genuine 337s sharing a good slot and having exactly j edges among their three secondary positives. The [secondary-edge theorem](https://github.com/mxym/math/commit/8e615505ef386c1183023387f31f865aee34a131) gives j=0 or 1. Fix an actual matched three-cube frame, choose its common sign, and fix its exterior blind root q. The following are simultaneous bounds; the last column is optimized directly on a single physical core, not the sum of the two preceding maxima.

| scope | per specified X, j=0 / 1 | per frame sign and q, j=0 / 1 | joint all X |
|---|---|---|---:|
| **all Q together** | 81 / 5 | 588 / 92 | 660 |
| **all Q together**, no physical 018 | 56 / 4 | 364 / 84 | 436 |
| a single fixed Q | 70 / 3 | 376 / 64 | 424 |
| a single fixed Q, no physical 018 | 13 / 2 | 132 / 48 | 180 |

In particular the first two rows do **not** get multiplied by the 560 root slots. There are at most seven possible q per physical frame, and at most N016/6 such unoriented frames: the [true partner theorem](2026-12-24-rank38-016-joint-axis-and-frame.md) puts each of the N016/2 unoriented lines in at most one three-line A2. There are two choices of the common sign. One can use the actual number of frames, their blind roots and their per-X costs rather than uniform maxima. Thus 3(T0+T1) ≤ 7·660·N016 = 4620 N016 and 3T1 ≤ 644 N016; without 018 replace 660,92 by 436,84. Here 3(T0+T1) is exactly the number of different edges belonging to these **common-slot** triangles, by the [global matching-link theorem](https://github.com/mxym/math/commit/559676f39838224bdc862cc64d7e5bc4f89aa25d). Also 3T0+4T1 ≤ E8+E8adj and T1 ≤ E8adj with the [shared actual edge-inventory prices](https://github.com/mxym/math/commit/70f2fa01d41ecdc1e30888997fdc36339dcb1103). These are alternative upper prices for the *same* actual triangles. Edges outside such triangles are not bounded by these T inequalities and the global rank-38 contradiction remains open.

**Constant norm, constant projection.** With the signs, root and labelled secondary X fixed, each triangle has actual fields b_i=t+w_i on the three cubes. The common exterior negatives N have size 25 and q is the only common positive. The centred average y=(b_1+b_2+b_3)/3+1/3 belongs to the 44-dimensional minus-four eigenspace, with norm squared 62/3. The values on the 12 positive cube sites are −1/3 apart from +2/3 on X, those on the 12 negative cube sites are zero, and q has +4/3; q has no cube neighbours. These 25 data are unchanged even when its four zero neighbours Q vary. The original data are from the [three-cube reduction](https://github.com/mxym/math/commit/559676f39838224bdc862cc64d7e5bc4f89aa25d). At fixed X the difference of two y's is exactly the integer difference of their t's, hence equals that of the corresponding first b's; distinct triangles give distinct points, since the three w_i are fixed. The latter b's all have the very same positive pair, namely q and the selected point of the first cube.

The real projector is (3I−A+J/9)/7. If A0 is the adjacency on the 25 marked stations, put T=27I−9A0+J, u=3 y restricted there. Their projected squared length is 7 u^T T^{-1}u; after subtraction the squared radius is R=62/3−7u^T T^{-1}u in dimension at most 19. A negative R eliminates this particular footprint. The integer checker verifies invertibility and positivity for all cores and finds the minima of the projected squared lengths:

    j=0: 24241/2124; j=1: 8807/624; j=2: 39073/2124; j=3: 13727/480.

**Why the core lists cover.** Use the [matched-cube and 016 C8 Gram theorem](2026-12-20-dot-eight-cube/README.md). Each cube is K4,4 minus its bijective missing matching, and like shores in each two cubes have perfect matchings between them, with no other inter-cube edges. Label so the within-cube missing permutation of cube 0 and its two sign-preserving matchings to each other cube are identities. For a pair with both inter-shore-preserving matches identified, the two missing permutations give two matchings on the eight points of the signed positive 016 shore: precisely their union is the graph of pairs with one common signed negative. That graph is a single C8, so the relative permutation of the two missing matches is a 4-cycle. For groups 1 and 2 call their missing maps b,s; call the positive and negative inter-cube matching maps p,m from 1 to 2. Transport to group 2: its missing map is s and the transported map from 1 is m b p^{-1}; their relative permutation s^{-1}m b p^{-1} is a 4-cycle. The pairs with cube 0 require b and s themselves to be 4-cycles. Simultaneous conjugation puts b=(1,2,3,0) in zero-based image notation, still allowing its centralizer. This gives 232 labelled shape representatives; no assumption of any automorphism of the full graph is made. The 64 choices per core produce 6264/6264/2088/232 cases by j. In group 0 the U⊕V labelling uses indices 0..3 and b sends 0→1→2→3→0.

**One slot.** Write r for half squared Euclidean distance between two of the residual vectors in this class; this is the same integer radius as for the two genuine corresponding 337s. At r=7 two same-positive 337s give two actual Hoffman cocliques, both avoiding their common positive pair and intersecting precisely on the Fano-blind set ([source](https://github.com/mxym/math/commit/4b98843e3a16ccb6428fc7a6937bb5b8f9689d1d)). If Q is fixed, the difference is zero on the entire q-star, contradiction. The [same-P radius-eight true-230 argument](2026-12-24-double-slot-r10-three.md) similarly forbids r=8 at fixed slot. Hence d=9 universally, or 10 without 018 (all possible norm-18 differences are physical signed units). All r≤D=floor(2R). For m points m² R≥2Σr≥d m(m−1). For the larger R at j=0 we also use (d−r)(D−r)≤0 on all off-diagonals. Writing x=R−r for their dot product, its constant spherical coefficient is R²/19+(R−d)(R−D), with other coefficients nonnegative when d+D≥2R. Thus m≤dD divided by that constant whenever positive. The fixed-Q count takes the better of valid prices for each X.

**All slots.** The differences may now have r=7,8 but pay a joint local degree budget at the same first b. Each vertex has at most one r7 neighbour in this family by the [unconditional same-P matching](https://github.com/mxym/math/commit/998773d7). If k,l are its r7,r8 neighbor counts, the [actual matching links and cross-distances](https://github.com/mxym/math/commit/559676f39838224bdc862cc64d7e5bc4f89aa25d) give, with n=k+l and c=9 or 11 (without 018),
    
    H = 10n(n−1)−4 floor(l/2)+2(c−10)kl,
    H ≤ n²R;     H+14k+16l ≤ (n+1)²R.

Enlarge R to the upper multiple S=ceil(8R)/8 by adjoining a common coordinate sqrt(S−R); all interpoint distances are unchanged and actual dimension is at most 20. In this sphere D=floor(2S). Take the short polynomials in x=S−r specified by their integer roots in r: (t), (t,D), or either augmented by (j,j+1). Retain only those nonpositive at all integers r=d,...,D and with nonnegative monic Gegenbauer coefficients (constant f0>0). The spherical addition theorem, or [Delsarte–Goethals–Seidel](https://doi.org/10.1007/BF03187604), makes every such nonconstant harmonic sum nonnegative over ordered pairs including diagonals. Therefore

    m f0 ≤ f(0) + max_admissible(k,l) [k f(7)+l f(8)]

where f(r) on the right is the product of integer factors (t_i−r). For the polynomials enumerated f(7),f(8) are nonnegative when there are such distances (if t=7<8 the value f(8) can be negative; the exact feasible degree maximum remains valid). No pair is double-counted beyond the two orientations in this ordered-pair calculation. The inexpensive integer replay tests both absence regimes and sums the separate X capacities on the same actual frame before maximizing. All caps are upper, not examples attaining them.

```python
from itertools import permutations,product,combinations
from collections import Counter
from fractions import Fraction as F
Id=(0,1,2,3);A4=list(permutations(Id));c4=(1,2,3,0)
def comp(a,b):return tuple(a[j] for j in b)
def inv(a):return tuple(a.index(i)for i in Id)
def conj(a,g):return comp(comp(g,a),inv(g))
cycles={conj(c4,g)for g in A4};Z4=[g for g in A4 if conj(c4,g)==c4]
def cores():
 for s,p,m in product(cycles,A4,A4):
  if comp(inv(s),comp(m,comp(c4,inv(p)))) not in cycles:continue
  if min(tuple(conj(a,g)for a in (s,p,m))for g in Z4)!=(s,p,m):continue
  A=[[0]*25 for i in range(25)]
  def edge(i,j):A[i][j]=A[j][i]=1
  for i,J in enumerate((Id,c4,s)):
   for j,k in product(Id,Id):
    if J[j]!=k:edge(8*i+j,8*i+4+k)
  for i,j,J in ((0,1,(Id,Id)),(0,2,(Id,Id)),(1,2,(p,m))):
   for sgn in (0,1):
    for v,z in enumerate(J[sgn]):edge(8*i+4*sgn+v,8*j+4*sgn+z)
  yield A
def adj(T):
 n=len(T);V=[r+[int(i==j)for j in range(n)]for i,r in enumerate(T)]
 d=1
 for i in range(n):
  p=V[i][i];assert p>0
  for j in range(n):
   if i==j:continue
   a=V[j][i];V[j]=[(p*x-a*y)//d for x,y in zip(V[j],V[i])]
  d=p
 B=[r[n:] for r in V]
 assert all(sum(a*B[k][j]for k,a in enumerate(T[i]))==d*(i==j)for i in range(n)for j in range(n))
 return B,d

from functools import lru_cache
from math import prod,ceil
@lru_cache(maxsize=None)
def cwide(S,d): # S rounded up, embedded one extra dimension. d=9 or no018 10.
 dim=20
 if S<0:return 0
 D=int(2*S)
 if D<7:return 1
 c=9 if d==9 else 11
 deg=[]
 for k in (0,1):
  for l in range(80):
   n=k+l
   H=10*n*(n-1)-4*(l//2)+2*(c-10)*k*l
   if H<=n*n*S and H+14*k+16*l<=(n+1)**2*S:deg.append((k,l))
 assert deg and (10-S)*79>14
 best=None;bestroot=None
 def row(ts):
  nonlocal best,bestroot
  a=[F(1)]
  for t in ts:
   w=[F(0)]*(len(a)+1)
   for j,v in enumerate(a):
    w[j]+=(t-S)*v;w[j+1]+=v
    if j:w[j-1]+=v*S*S*j*(dim+j-3)/((dim+2*j-4)*(dim+2*j-2))
   a=w
  if a[0]<=0 or any(v<0 for v in a):return
  f=lambda r:prod(t-r for t in ts)
  if any(f(r)>0 for r in range(d,D+1)):return
  m=(f(0)+max(k*f(7)+l*f(8) for k,l in deg))//a[0]
  if best is None or m<best:best=m;bestroot=ts
 # use all integer transitions from seven upward, not only rho or higher
 for t0 in range(7,d+1):
  for tt in ((t0,),(t0,D)):
   row(tt)
   for j in range(t0,D):
    row(tt+(j,j+1))
 # Absolute polynomial of fourth degree should cover worst.
 assert best is not None,(S,d)
 return best
def one_slot(R,d):
 if R<0:return 0
 D=int(2*R)
 if D<d:return 1
 a=[]
 if R<d:a.append(d//(d-R))
 f0=R**2/19+(R-d)*(R-D)
 if f0>0 and d+D>=2*R:a.append(d*D//f0)
 return min(a)
def wide():
 from math import ceil
 M=Counter();joint=[[] for _ in range(4)];lo={};n=Counter()
 for A in cores():
  T=[[27*(i==j)-9*A[i][j]+1 for j in range(25)]for i in range(25)];B,det=adj(T)
  u=[-(i%8<4)for i in range(24)]+[4];v=[sum(a*b for a,b in zip(row,u))for row in B];h=sum(a*b for a,b in zip(u,v));S=[[0,0]for _ in range(4)]
  for x in product(Id,repeat=3):
   X=[8*i+x[i]for i in range(3)];e=sum(A[i][j]for i,j in combinations(X,2))
   R=F(62,3)-F(7*(h+6*sum(v[i]for i in X)+9*sum(B[i][j]for i in X for j in X)),det)
   n[e]+=1;sc=F(62,3)-R;lo[e]=min(lo.get(e,sc),sc)
   if e>=2:continue
   for k in range(4):
    d=(9,10)[k%2]
    if k>=2:m=one_slot(R,d)
    else:m=cwide(F(ceil(8*R),8),d) if R>=0 else 0
    S[k][e]+=m;M[k,e]=max(M[k,e],m)
  for b in range(4):joint[b].append(tuple(S[b]))
 assert list(n[e]for e in range(4))==[6264,6264,2088,232]
 assert [lo[e]for e in range(4)]==[F(24241,2124),F(8807,624),F(39073,2124),F(13727,480)]
 ans=[]
 for k,L in enumerate(joint):
  ans.append((M[k,0],M[k,1],max(a for a,b in L),max(b for a,b in L),max(a+b for a,b in L)))
 print(ans)
 assert ans==[(81,5,588,92,660),(56,4,364,84,436),(70,3,376,64,424),(13,2,132,48,180)]
 print("PASS")
wide()
```
