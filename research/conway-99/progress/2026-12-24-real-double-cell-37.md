# Universal size 37 for a physical double-root 337 cell; two shared zeros forbid any repeat

Zhang, Yongxian

A cell consists of two distinct positive vertices p,q of a unit 337, together with its two actual eligible zero quartets Q_p,Q_q. Count distinct physical fields with this exact pair of slots, not just a particular set of selected edges. No lattice rank and no absent shell is assumed. Every such cell has **at most 37 sources**. If exactly one of the common neighbors of p,q is zero there are at most five. If both are zero **there is at most one**. For m sources in a cell the sum of the half distances over unordered pairs is at most (326/33)m²/2. In particular among any 3,4,5,6,10 sources there is a genuine double pair at distance at most 14,13,12,11,10 respectively.

## Coordinates and a small exact spectral test

The eligible positives p,q are nonadjacent. N(p) and N(q) intersect in two nonadjacent vertices C, since an adjacent pair could not have both p and q as common neighbors. Write i for the number of zero entries in C, and J for the combined number of incidences of C with M_p,M_q, the four mate seats of the respective quartets. Thus 0<=J<=4-2i. Put h=1_{Qp}^t A 1_{Qq}. The two quartets are individually independent. A cell fixes P={p,q}, fixes 18+i negative seats N0 in its two neighborhoods (there are ten at each root and 2-i shared), and all other values on the union of the two closed neighborhoods. Its 71 outside vertices can only be zero or negative. Write X for their varying negative subset, |X|=k=17-i. Thus half distances are k-|X intersect X'|. For two distinct fields in a true double cell one has 10<=r<=17, including the exclusions r=7,8,9 by the genuine double-root switch and midpoint [3dec5e69](https://github.com/mxym/math/commit/3dec5e69).

In a family of m sources let x_j be the proportion selecting each of the 71 vertices. Set rho=k-sum x_j²=37-||mean(b)||². Then sum r=m² rho/2 exactly. Every subfamily retains all the conditions. Since r>=10, m<=floor(10/(10-rho)) whenever an upper bound rho<10 is available.

The vector v=mean(b)+1/3 lies in the -4 eigenspace; rho=26-||v||². The projector onto that eigenspace is Pi=(27I-9A+J_all)/63. Use test vectors F=(1_P,1_{Qp}+1_{Qq},1_C). Write K for their 63Pi Gram, w=3(<v,F_j>)=(8,8,-4+3i). Counting their overlaps and adjacency gives exactly
```
K = [[58, -56-18i, -32],
     [-56-18i,280+54i-18h,16+54i-9J],
     [-32,16+54i-9J,58]] .
```
For instance the two root-to-quartet contacts count 8+2i, the two C overlaps with the summed quartet indicator total 2i, and its adjacency into C equals J by the near matching. For any t, subtracting 21 Pi(sum t_j F_j) gives the exact identity
```
rho = 26-7(2w^t t - t^t K t) - ||v-21Pi(sum t_j F_j)||² .
```
At i=0 take t=(136,43,22)/597, and at i=1 take t=(1173,341,154)/4734. With these positive weights h,J only decrease the upper bound; the respective bounds are 2038/199 and 6563/789. The latter gives m<=5. At i=0,h>=1 the first choice already gives m<=37 and rho<326/33. At i=0,J>=1 one can take t1=(316/1311,692/9177,24/437), positive. At J=1,h=0 the result before error correction is 4290/437 (already <326/33); when J>=2 or h>=1 the corresponding further deduction gives m<=37.

For the remaining near-hard J=1,h=0 case, let U consist of the four respective two-root triangle mates of the two common sites C. All four are distinct: a mate common to the two neighborhoods would belong to C itself, and a site adjacent to both common sites would be a third common neighbor beyond p,q. A private near seat is adjacent to C exactly when in U. Exactly one of U is zero in this case, the other three negative. Of the 16 private negatives, the other 13 thus share the same indicator data for P, C, Z=1_{Qp}+1_{Qq} and the same adjacencies into P,C. At these sites the sole variable term of 21Pi(sum t_j F_j) is -3t_Z psi, with integer psi=A Z. The 16 private negatives have total psi=22: the total on all vertices is 112, outside is 80+J=81, roots contribute eight, C contributes J, and quartets contribute zero (h=0). For the outside total in general, the Qp far total outside N[p] is 48, q itself uses i, and its twelve private neighbors use 8-i-j_p by A²=12I-A+2J_all and the j_p internal near mates. The analogous q expression gives 80+J. Each of the three negative U sites has psi<=1: its common parent is negative and not in either Q, its own near mate is that common point, and only one other parent at the opposite root remains. Thus the 13 integer psi values sum to 19..22. Their centered squared deviations are >=36/13 by balancing consecutive integers. The true v is constant there, hence the projector error term is >=9(692/9177)²·36/13. This gives m<=37 also in this case.

For i=2 append F4=1_U. All four U sites are negative. Their contacts with P and C are four each. Z and U have disjoint support, with at least eight contacts as each U-site sees its common zero vertex counted twice in Z. Their internal edges have nonnegative count. Thus K is bounded entrywise by
```
[[58,-92,-32,-28],[-92,388,124,-40],[-32,124,58,-28],[-28,-40,-28,124]] .
```
For the positive t=(344,89,61,53)/1041 and w=(8,8,2,-8) this gives rho<=1644/347<5. Two fields would have r<=3288/347<10, impossible.

## The hard cell has precisely one internal negative edge

It remains to treat i=J=h=0. Now the double-neighborhood zero set Z consists of eight independent distinct sites, four per root. For clarity the following counts can first be obtained generally. In the 26-site union N(p) union N(q) the number of edges is 36: seven link edges per root and 22 between the two twelve-site private parts. For the last count each private neighbor of p sees two q-neighbors by codegree, and in total two of these 24 contacts are with C (the two p-side mates). The union of the zero quartets has 8-i sites. The sum of its degrees within the 26-site union is 24-4i-J: common zero sites have degree 2 (their two distinct mates); each private zero has one near mate and two opposite-root neighbors, counting a common site twice exactly when that mate is in C. Its internal edge count equals h (common zero sites meet neither quartet). Thus e(N0)=12+4i+J+h. In any 337's full 35-site negative set N, the degree of a negative y into N is 2+number of positive neighbors, by (A+4I)b=-6·1. Hence e(N)=45, and the sum of those degrees over N0 is 2(18+i)+20. It follows that e(X)=1+2i+J+h. In the hard cell the varying 17-set X therefore induces exactly **one edge**.

For a doubly remote site y put c_y=its number of neighbors in C, and psi_y=its number in Z. The former is 0 or 1 since C already have the two common neighbors p,q. Exactly 20 remote sites have c=1, since each common site has two root and two mate neighbors, leaving ten remote. Each remote y sees two N(p) parents and two N(q) parents, counting a common parent twice. In the hard cell these distinct near contacts include 4-psi_y-c_y negatives. If chosen into X, y has two negative neighbors in total, so its degree within X equals psi_y+c_y-2. Consequently **15 isolated** members have psi+c=2, and the **two endpoints** of the unique edge have psi+c=3; no other remote pool can be used. Each of C has four negative neighbors in the full N, two being its negative private near mates; thus exactly four of X have c=1 (the two remote neighborhoods of C are disjoint).

## Finite census and two independent bounds on the same cell size

Let e count the contacts of Z with U in this hard case. U consists of four negative private mates with at most one Z neighbor each (the other opposite-root parent), hence 0<=e<=4. Write a_j,b_j for the remote counts with psi=j and c=0,1. The ranges are j=0..4 for a, j=0..2 for b since a common parent already fills one of the two parents at each root. The 51 a-sites and 20 b-sites have total psi 64+e and 16-e. Indeed sum_remote psi=80. Also Z^t A² 1_C=32 because these disjoint sets are nonadjacent, by i=J=0. The roots contribute 16 to sum psi·c, the near sites U contribute e and the rest outside these are remote, giving exactly 16-e. There are at most six a4-sites, since each needs two Qp parents and each such pair determines a unique far site.

The key second moment is exact on the 99 sites: sum psi²=224 from Z^t A² Z for eight independent zeros. Roots contribute 32, zero seats and C none. The sixteen private negative seats have total psi=24, including e on the four U, each 0 or 1. The other twelve have integer values of sum 24-e and squared sum at least 48-3e by balancing. Thus the additional necessary remote condition is
```
sum_j j²(a_j+b_j) <= 144+2e .
```

For one source let t be the number of its two edge endpoints with c=1. Since exactly four chosen stations have c=1, the counts in pools (a2,b1,a3,b2) are exactly (11+t,4-t,2-t,t). The same formulas hold with real mean t for a family. Cauchy in each finite pool gives
```
sum x_y² >= (11+t)²/a2 + (4-t)²/b1 + (2-t)²/a3 + t²/b2 .
```
Means must lie between zero and the pool size; a zero pool requires a zero numerator. For each feasible integer census the verifier minimizes this one-variable quadratic on the resulting closed interval by a rational vertex and endpoints. The universal minimum over the 3993 feasible relaxed censuses is 235/33. Thus rho<=326/33<10; no example at this bound is asserted. The other root types' bounds above were all smaller.

Also condition on the unique actual internal edge. With u=0,1,2 of its endpoints in the b2 pool, the remaining 15 sites in a2,b1 have counts 11+u,4-u. Distinct sources with this fixed edge have distances only on these 15 sites. The exact variance identity and r>=10 again give the upper size of this subfamily from
```
rho_edge <= 15 - (11+u)²/a2 - (4-u)²/b1 .
```
The number of possible internal edges of these three types is at most binom(a3,2), a3 b2, floor(b2²/4), respectively. The last bound uses a real triangle obstruction: any three b2 sites include two adjacent to the same C member. If those two were joined, that member is already their unique common neighbor; the third remote site cannot complete a triangle. Apply Mantel on this induced host graph. Every source has exactly one internal edge, so summing its edge-conditioned capacity is legitimate. For each census take the minimum of this sum and its unconditional variance bound, **not** their sum. The exact upper bounds by e=0,1,2,3,4 are respectively 19,25,30,35,37. No feasibility is claimed for a census attaining any bound.

## Interface to the whole-slot short-pair ledger

Apply the same result to every subfamily. The displayed sum-of-distances implies that at multiplicities m=3,4,5,6,10 some pair has radius at most 14,13,12,11,10 respectively, as 326m/[33(m-1)] is strictly less than the next larger integer. In the double cells relevant to [the whole-slot count](https://github.com/mxym/math/commit/a9e56fe6), each unordered pair P of actual unanchored slots determines one disjoint cell with m_P sources. The exact two-root repeat D=sum binom(m_P,2) uses only these cells. For k=10,11,12,13,14 put d_k=9,5,4,3,2 respectively. Write D_le_k for *all* such double pairs at radii <=k, not selected repeat edges. Then
```
D_le_k >= sum_P T_{d_k}(m_P),
D <= d_k D_le_k + (d_k-1) (sum_P m_P)/2,
sum_P m_P <= B,   m_P <=37,   D <=18 sum_P m_P .
```
Here T_d is the sum of within-part pairs of a balanced d-partition, by Turán applied inside each physical cell to its graph of longer pairs; its quadratic lower estimate gives the second line. These are simultaneous distribution prices on the same D, not independent additions of Hoffman, 020 or 024 stocks. In particular every cell with at least ten sources must spend a real r10 pair, for which the actual [single-020-line inverse](https://github.com/mxym/math/commit/113ad20c) is available. This does not eliminate all two-source cells, bound D below the global contradiction threshold, or exclude rank 38.

Standard-library exact replay: `python3 -I verify.py`. The finite census includes supersets of realizable graphs, which is safe in the stated direction. It is necessary to retain the true total second moment and the grouped endpoint counts.

```python
"""Standard-library certificate for true 337 parallel-cell radius and capacity bounds."""
from fractions import Fraction as F
from itertools import product
from math import comb, floor
assert __debug__
def M3(i,J,h):
 return [[58,-56-18*i,-32],[-56-18*i,280+54*i-18*h,16+54*i-9*J],[-32,16+54*i-9*J,58]]
L=[([136,43,22],597,F(2038,199)),([1173,341,154],4734,F(6563,789))]
W0=[8,8,-4]
def price(M,w,t):
 return 26-7*(2*sum(a*b for a,b in zip(w,t))-sum(a*b*c for a,row in zip(t,M) for b,c in zip(t,row)))
for i,(nums,den,val) in enumerate(L):
 t=[F(v,den)for v in nums];v=[8,8,-4+3*i]
 assert price(M3(i,0,0),v,t)==val
 assert all(price(M3(i,J,h),v,t)<=val for J in range(5-2*i)for h in range(9-i))
v4=[8,8,2,-8];t4=[F(v,1041)for v in [344,89,61,53]]
K4=[[58,-92,-32,-28],[-92,388,124,-40],[-32,124,58,-28],[-28,-40,-28,124]]
assert price(K4,v4,t4)==F(1644,347)<5
t1=[F(316,1311),F(692,9177),F(24,437)]
assert price(M3(0,1,0),W0,t1)==F(4290,437)
t0=[F(v,597) for v in L[0][0]]
for J,h in product(range(5),range(9)):
 if J==h==0:continue
 rho=min(price(M3(0,J,h),W0,t) for t in [t0,t1])
 if (J,h)==(1,0):rho-=9*t1[1]**2*F(36,13)
 assert rho<10 and floor(10/(10-rho))<=37
def floorcap(eng,base):
 # radius is base-eng; m^2*(base-eng) >= 10m(m-1)
 return None if eng<=base-10 else floor(10/(eng-(base-10)))
mineng=[None]*5;best=[0]*5;nb=0
for e in range(5):
 for b2 in range((16-e)//2+1):
  b1=16-e-2*b2;b0=20-b1-b2
  for a4 in range(7):
   for a3 in range((64+e-4*a4)//3+1):
    for a2 in range((64+e-4*a4-3*a3)//2+1):
     a1=64+e-4*a4-3*a3-2*a2;a0=51-a1-a2-a3-a4
     if a0<0 or b0<0 or a1+4*a2+9*a3+16*a4+b1+4*b2>144+2*e:continue
     ns=[a2,b1,a3,b2];x=[11,4,2,0];sg=[1,-1,-1,1];lo,hi=0,2
     for n,c,s in zip(ns,x,sg):
      if s>0:lo=max(lo,-c);hi=min(hi,n-c)
      else:lo=max(lo,c-n);hi=min(hi,c)
     if hi<lo:continue
     slope=sum(F(c*s,n) for n,c,s in zip(ns,x,sg) if n)
     quad=sum(F(1,n)for n in ns if n)
     t=max(lo,min(hi,-slope/quad))
     eng=sum(F(c+s*t)**2/n for n,c,s in zip(ns,x,sg)if n)
     assert all(c+s*t==0 for n,c,s in zip(ns,x,sg)if not n)
     nb+=1
     if mineng[e] is None or eng<mineng[e]:mineng[e]=eng
     cap=floorcap(eng,17);assert cap is not None
     sub=0
     for u,num in enumerate([comb(a3,2),a3*b2,b2*b2//4]):
      if not num or a2<11+u or b1<4-u:continue
      edgeeng=F((11+u)**2,a2)+F((4-u)**2,b1)
      cap_e=floorcap(edgeeng,15)
      if cap_e is None:cap_e=cap
      sub+=num*cap_e
     best[e]=max(best[e],min(cap,sub))
assert min(mineng)==F(235,33) and max(best)==37
assert 17-min(mineng)==F(326,33)
rho=F(326,33)
assert all(rho*m/(m-1)<k+1 for m,k in [(3,14),(4,13),(5,12),(6,11),(10,10)])
print("PASS exact projected moments, i=2 disjoint, i=1 at most five; hard histograms",nb)
print("Exact hard-type minima:",*[str(x)for x in mineng])
print("Hard-cell caps by e:",best,"all true parallel cells at most 37")

```