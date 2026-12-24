# Physical sum receipts for double-root 337 pairs, including the two-to-one 460 price

Zhang, Yongxian

Let b,b' be an unordered pair of distinct physical unit 337s in the same genuine double-root cell [1c50ad8b](https://github.com/mxym/math/commit/1c50ad8b): same P={p,q}, same two eligible independent zero quartets Qp,Qq. With i=|Qp intersect Qq|, the number of common zero neighbors of P, only i=0,1 can occur. Write J for the combined number of the two common neighbors among the near mate sets Mp,Mq, and h for the number of contacts from Qp to Qq. We prove i=1 implies **r<=14**, and a whole-graph oriented unit charge-four cost-60 field pays **at most two** radius-17 double pairs. In the sparse i=J=h=0 type one sum determines its source pair uniquely. All inverses are on physical fields, not on extensions, and apply to cells of multiplicity two as well.

## The one sum, the same-sum inverse, and the case of one common zero

With D_x=(3I-A)e_x set gamma=b+b'-D_p-D_q. This field has charge four and cost 94-2r: each b has dot 13 with each of D_p,D_q, the two nonadjacent station columns have sum-square 50, and (b+b')²=148-2r. At p,q it is -1. On their common neighbors it is 2 at a common zero and 0 at a common negative. On private near seats it is +1 on the private zeros and -1 elsewhere. Outside the two closed stars, it is 0,-1,-2 according to membership in zero, one, or both varying negative sets X,X'.

For fixed gamma,P there is at most one unordered source pair. Indeed the sum b+b'=gamma+D_p+D_q determines the two near zero sets, since every compatible decomposition agrees coordinatewise on both stars. It also determines the common negatives and the symmetric difference outside. A different unordered partition into two varying negative sets would yield a third source a in the same double cell with r(a,b)+r(a,b')=r(b,b'): on each of the 2r switch sites a agrees with one of b,b', elsewhere with both. These two distances would each be at least ten, whereas r<=17. This proof applies even if the inverse is not algorithmically exhibited by scanning all partitions.

If i=1, gamma has exactly one double positive y and six other +1 sites, three in each quartet, all nonadjacent to y. Every candidate root is adjacent to y and sees its own triple, and no other of the six. A root is uniquely determined by its triple: two vertices do not have three common neighbors. Given a second distinct partition of the six, either its roots agree with the first pair, or a new root can meet each of the first two triples in at most one point (the roots already share y). It cannot then see three of them. Hence gamma by itself determines P and the pair.

Shift to W=gamma-D_y, of charge three and cost 73-2r. The six single positives stay +1. The anomaly budget sum_x W_x(W_x+1)/2=(73-2r-33)/2=20-r is at least six, giving **r<=14**. When r=14 these are all the anomalies and W is an actual unit 345 with six positives. More generally W has no positive double; let n be its actual number of +1 sites, with 6<=n<=20-r. Exactly six are not adjacent to y: the originals. Every other positive is a newly raised neighbor of y. The roots p,q are now zero and each sees exactly its original three private positives. Indeed a newly positive common neighbor of p and y would have to be their unique matching mate at y in N(p), a private negative seat in gamma, raised only to zero. Likewise at q. The other common neighbor of p,q was an original common negative, hence 0 in gamma and in W since the common neighbors do not meet. So for any inverse P the original y is its *unique negative common neighbor*, and gamma now follows.

The number of possible physical roots for fixed W is at most floor(n(n-1)/3): every such root uses three unordered pairs of the n positives, each pair with at most two common neighbors. For each fixed p, there are at most binom(n-3,3) candidate complementary triples, each identifying at most one q. There are also at most nine q's: p is zero with exactly three positive neighbors in W, so it sees negative mass 9, hence at most nine possible negative y. Given y, its six non-neighbor positives are fixed, the other triple is determined, and q follows. Consequently W has at most
```
floor( floor(n(n-1)/3)*min(9,binom(n-3,3))/2 )
```
source pairs. At n=6,7,8,9,10 these upper bounds are 5,28,81,108,135. Do not add the fixed-gamma and fixed-W bounds on the same pair.

## Eight single positives, and candidate roots as a separated family

If i=0 the positive set Z of gamma comprises precisely eight single sites. Each candidate root uniquely determines a four-element part of Z, and the other root is uniquely determined by its complementary part. Different partitions must be exactly 2 by 2 across their two blocks; otherwise a triple of positive sites would see two candidate roots, impossible by codegree. Roots from different candidate pairs thus share two positive neighbors and are nonadjacent; roots in the same pair are already nonadjacent. In particular all candidate roots are independent. There are at most four root pairs: each partition consumes twelve pair-neighbor incidences among the positives (six for each of its two distinct roots); all positive pairs together allow only 2 binom(8,2)=56, and a root cannot occur twice.

For the possible four-partition extreme assign to each positive vertex its four binary block choices. Two sites with identical or Hamming-distance-one signatures would have >=3 common roots, impossible. Eight signatures form an independent half of the connected regular 4-cube, hence exactly a parity part (all edges from the half exhaust 32 cube edges, so its complement is independent and the bipartition unique). An edge inside Z must cross every partition, so only complementary binary words can be joined, a matching. If Z is in fact independent, both the eight roots and the eight positives are independent with four opposite incidences at every site in these two shores. The difference 1_roots-1_Z has norm16 and Rayleigh quotient -4, hence is an actual integral 016, but a pair of complementary positive vertices sees no common neighbor in its opposite shore. This violates the rank-free C8 deficiency deck for every true 016, in which each opposite count is one or two ([signed height-four axis packing](2026-12-21-short-height-four-axis-packing.md)). Thus already no four-partition extreme exists in the h=0 case, without a shell-absence assumption.

In fact there is a stronger source-sensitive bound. At every candidate root x of another genuine partition we have gamma_x=-1, and x sees neither p nor q. Thus x is negative in exactly one original source and zero in the other: x lies in exactly one of X,X'. Its neighbors include all four positives of its own block, two from each of the original two quartets. Those are exactly its four original root parents and are distinct. It has **no fixed negative neighbor** of the original root stars. It has no original positive neighbor, so as a negative site it must see two negatives of its own varying set. All other candidate roots are independent, so these two internal edges at each such x do not overlap an internal edge counted from another candidate root within the same negative set. Count separately in X and X', each having 1+J+h edges by 1c50ad8b. If there are n different genuine partitions of this gamma, uniformly over *any* one chosen inverse,
```
 4(n-1) <= 2(1+J+h).
```
This applies even if X and X' meet: the two internal edge budgets are counted separately, while every other root has exactly one assignment. In the hardest zero-pattern i=J=h=0 there is therefore at most one inverse in the **entire graph**.

At radius 17 the two varying 17-sets are disjoint, so gamma is signed unit (eight positives, 52 negatives). We must have i=0. Also J+h<=2: for each of (J,h)=(3,0),(2,1),(1,2),(0,3) use the spectral 3-by-3 Gram K of 1c50ad8b at i=0 with w=(8,8,-4) and t=K^{-1}w. All coefficients of t are positive, so a larger J or h only shrinks the bound. The four resulting bounds for rho are respectively 26-7 w^t K^{-1}w, each strictly below 17/2, whereas two sources at r17 have rho=17/2. The elementary verifier below checks the comparisons exactly. Thus 2(1+J+h)<=6 and n<=2. The same Gram argument gives h<=4 for every i=0 repeat, and the present station shift gives the stronger i=1 radius cap even when its coarse Gram bound would not.

## Native rank-38 stock interface

Set H[-a,t] to the *whole graph* number of marked incidences with a +1 site of a physical charge +a, cost t field, in the sign convention that the input atlas sees (-a,t,-1). Write W and C for the extension-average and native zero-class station rows. The rank-38 incidence normalization is
```
 H[-a,t] = 99 [344 W(-a,t,-1) - 343 C(-a,t,-1)]
```
when the shell is isotropic, 9t-11a²=0 mod 7. On a nonisotropic shell the second term is absent. This is the same marked full-inventory correction as [the original single-station chart](2026-12-22-rank38-single-station-mod4/README.md) and the [rank-38 maximal-extension class count](../unpublished-neighbor-sieve/shared-norm-18/rank38-three-hit-sets.md). Use actual incidence stock when known; a raw root includes nonunit sources too, conservatively. In particular the complete genuine radius-17 double contribution satisfies
```
 D17 <= H[-4,60]/4
     = (99/4) [344 W(-4,60,-1)-343 C(-4,60,-1)] .
```
Each qualifying unit field has eight plus marks exactly, and pays at most twice. The substock i=J=h=0 has multiplicity one and may use H[-4,60]/8 when considered alone. It must **not** be added as an independent inventory to the universal bound.

For r=14,13,12,11,10, the i=1 doubles are bounded by alpha_r H[-3,73-2r], where in that order the prices alpha_r are **5/6, 4, 81/8, 12, 27/2**. Indeed the maxima of the displayed source count divided by n are reached at the allowed n=20-r in this range. The cost-53 shell at r=10 is isotropic, the others are not; these are all actual available station rows of the original 138 atlas. In particular D14[i=1] <= 5(99*344/6) W(-3,45,-1). Earlier true-020/022/024 allocations, the selected forest and full-slot comparison bounds measure some of these same physical pairs; these estimates supplement them by taking joint restrictions or minima, not by adding the same field twice. No graph or rank exclusion is claimed; many i=0, r<17 cases remain.

```python
from fractions import Fraction as F
from itertools import product
from math import comb
def solve(J,h):
 K=[[58,-56,-32],[-56,280-18*h,16-9*J],[-32,16-9*J,58]]
 w=[8,8,-4];M=[[F(x) for x in row+[y]]for row,y in zip(K,w)]
 for j in range(3):
  z=M[j][j];assert z; M[j]=[x/z for x in M[j]]
  for i in range(3):
   if i!=j:
    z=M[i][j];M[i]=[x-z*y for x,y in zip(M[i],M[j])]
 t=[row[-1]for row in M];return t,26-7*sum(x*y for x,y in zip(w,t))
for J,h in [(3,0),(2,1),(1,2),(0,3)]:
 t,u=solve(J,h);assert min(t)>0 and 2*u<17
t,u=solve(0,5);assert min(t)>0 and 2*u<10
N=[(n*(n-1)//3)*min(9,comb(n-3,3))//2 for n in range(6,11)]
assert N==[5,28,81,108,135]
assert [F(a,n)for a,n in zip(N,range(6,11))]==[F(5,6),4,F(81,8),12,F(27,2)]
assert ((9*60-11*16)%7)==0 and [t for t in (45,47,49,51,53)if (9*t-11*9)%7==0]==[53]
print("PASS direct two-source radius filters, physical root inverse prices and native-class flags.")
```