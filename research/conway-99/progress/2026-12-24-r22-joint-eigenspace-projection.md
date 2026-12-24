# Projecting the common q-star: a joint toll with no Fano population multiplier

Zhang, Yongxian

Continue the radius-22 exceptional groups of the [global line invoice](2026-12-24-global-blind-line-invoice.md). Work with the actual **unanchored slots** of its fixed basis. Let k=10−d, h=d−6, and fix an actual low field V, root q, and unordered partition of the 2h sites where V=-1 on N(q), into the two independent exclusive parts. Add Z={V=-2} to get the two q-slots. They have different globally assigned baselines a_j,a_k. Write U=d_q−1−V and orient the slots for the duration of this argument.

A same-sign receipt needs U=b_j+a_k=a_j+b_k, which specifies the two centers. An opposite-sign receipt needs U=a_j+a_k=b_j+b_k. The latter equality cannot coexist with the former: then b_j=a_j, despite all central fields and baselines being disjoint. Thus every fixed field/root/partition gives **at most one same-sign receipt or a family of opposite-sign receipts, never both**.

In that opposite case let X=a_j−a_k, and for each candidate put f=b_j−a_k=a_j−b_k. The further direction is ±(X−f), of cost 44. One has X²=2(22+d), f²=X·f=2d. The actual f are distinct, oriented by the specified q-slot split, and all f and X are neutral minus-four fields with **exactly the same** closed-star restriction w at q: value zero at q, h values +1 on one exclusive part, h values −1 on the other part, and zero elsewhere. In particular they cannot be opposite copies of the same line.

Here is the exact real projection which removes the fixed local data. The orthogonal projection to the real minus-four space is Π=(3I−A+J/9)/7 by A²=12I−A+2J. Restriction to C={q}∪N(q), followed by its adjoint, has matrix Π[C,C]. On the subspace with zero value at q and sum zero over its 14 neighbors, this is (3I−P)/7 on those neighbors, where P is their matching permutation. This subspace is invariant (the root entry remains zero), and Π[C,C] is invertible on it. Its inverse Eigenvalues on the P=+1 and P=−1 parts are respectively 7/2 and 7/4. The common minimum-norm lift w_0 in the eigenspace is Π[:,C](Π[C,C]|_subspace)^(-1)w; subtracting it from any field with restriction w leaves a field orthogonal to w_0. If e entire matching edges lie among the 2h exclusive sites, all of them are oppositely colored since both actual fours are independent. Consequently w·w=2h, w·Pw=−2e and
```
L=||w_0||² = (21/8) w·w + (7/8) w·Pw = 7(3h−e)/4 .
```
Let X'=X−w_0 and f_j'=f_j−w_0. Their squared norms are 2(22+d)−L and 2d−L; X'·f_j'=2d−L; and f_i'·f_j'=f_i·f_j−L. If distinct f_i·f_j≤K, Cauchy on X' against the sum of n such fields gives
```
n [(2d−L)²−(2(22+d)−L)(K−L)] ≤ (2(22+d)−L)(2d−K).
```
At d=7 use K=4 (distinct signed Fano lines). At d=8, any distinct 016 pair has product ≤6 except possibly +8, of which an oriented 016 has at most two partners; see the [016 overlap/partner bounds](2026-12-24-rank38-016-joint-axis-and-frame.md). Thus use K=6 in the same inequality and replace the final 2d−K=10 by 14: the sum of the ordered exceptional cross-product surpluses is at most 4n. At d=9,10, the corresponding b_j for distinct f_j share exactly the designated genuinely unanchored q-slot on that side, since b_j=a_k+f_j. A radius-seven pair would force a neutral anchor at precisely that slot by the [blind Fano transport](2026-12-24-unanchored-r7-and-two-ends.md). Thus ||f_i−f_j||²=||b_i−b_j||²≥16; take K=2d−8 both times. The latter sharpening need not hold for an all-337 basis that ignores a real natural anchor.

All denominators below are positive. Taking floors yields the following per-fixed-partition opposite-family bounds. The same-sign bound one can be absorbed by these numbers due to the mutual exclusion above.
```
d=7,  h=1: e=0,1      -> 3,6
d=8,  h=2: e=0,1,2    -> 2,3,5
d=9,  h=3: e=0,1,2,3  -> 1,1,2,5
d=10, h=4: e=1,2,3,4  -> 1,1,1,2
```
For fixed V,q there are at most 2^e binom(2h−2e,h−e)/2 independent unordered h+h partitions. If a mate of a z∈Z belongs to the exclusive sites there are none. The e profiles of partition counts for h=1,2,3,4 in the indicated order are respectively (1,1), (3,2,2), (10,6,4,4), (20,12,8,8); at h=4 at least one full matching edge is occupied. Multiply the tables **for the same e**; the maxima per actual V,q are 6,10,20,20. At k=3, the three real positive sites of the unit charge-five field −1−V are all neighbors of q; there is at most **one** such q, since two vertices cannot have three common neighbors. At k=2,1,0 the previous limits of 2,14,55 roots apply. The new graph-wide single price for all selected extra comparisons at radius 22, with both orientations and both sign classes already included, is therefore
```
E_22 ≤ D_22 + 6U561 + 20U559 + 280U557 + 1100U444 .
```
This is an alternative to, not an additional allowance on top of, the two earlier P_same,P_opp inventories. In particular the coefficient of N014 is now zero and neither N016 nor N020 need be spent on these radius-22 excesses. Replace P_same+P_opp by this combined four-term price in the earlier unrestricted V-budget. For the newer [multiple-anchor price](https://github.com/mxym/math/commit/71770d904bb61e224864799b6bdd4c6402670f47) the verified right-hand side additionally retains 877270Δ, using its actual union increment and the **same untrimmed basis**. This is a reduction of the physical upper cost, not a proof that it already suffices to beat the numerical lower demand.

A short exact replay of the table:
```python
from fractions import Fraction as F
from math import comb
for d in range(7,11):
    h=d-6
    K,J={7:(4,10),8:(6,14),9:(10,8),10:(12,8)}[d]
    row=[]
    for e in range(max(0,2*h-7),h+1):
        L=F(7*(3*h-e),4); a=2*(22+d)-L
        D=(2*d-L)**2-a*(K-L); assert D>0
        n=int(a*J//D); parts=2**e*comb(2*h-2*e,h-e)//2
        row.append((e,n,parts))
    print(d,row,max(n*z for _,n,z in row))
```
