# Physical nonunit 028 exchanges form matching blocks, not arbitrary short-edge forests

Zhang, Yongxian

Continue [the original-class 028 transfer](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). D,L,H are the unoriented ordinary 016,024,020 stocks. T counts actual unoriented signed-unit 026s; g=G121, B=G337 count positive-charge fields; M=T+4g+B is the original norm-26 pool. Original native C014=0 at rank 38. Put S=C123−99 for the full **native unit 123** stock, E its total number of positive edges, C=C028/2, N=6S−E for nonunit native 028 lines and U=C−N for genuine signed-unit native 028 lines. The earlier identity says I=2U≥0. All directions in the following true-026 graph are physical, not just their finite labels.

## One actual native 123 is a matching

The graph-theoretic statements assume all ordinary cost-26 axes are unit (in particular g=0, as on the four-absence face). For b native unit123, its six positives induce either an independent set or a single edge. Indeed the 17 negatives have total incidence 36+2e to its six positives by the field equation. Counting pairs among their positive neighbors gives ≥2(36+2e)−3·17=21+4e, whereas the 15 positive pairs can have at most 30−e common neighbors. Thus e≤1.

Each p with b_p=1 supplies the nonunit native 028 direction δ_p=d_p−b with value +2 at p. A pair of distinct actual 026 lines contributes an r14 edge in this direction precisely when it has representatives x,x−δ_p of the same residue with x_p=1 and b·x=−7. Indeed a difference δ_p gives x·δ_p=14 and x_p=1. Conversely the indicated two conditions give the required product and the other endpoint has square 26. Rank-38 nativity guarantees the two have the same residue. For each other b-positive site t, its new value is x_t+1+A_pt; since the new field is unit, x_t cannot be +1. Hence, for a fixed original 026 line, there is at most one b-label p: the sign of the representative is fixed by b·x=−7, and then p is the only common positive. Replacing x by δ_p−x gives its other line with the same sign convention, and the switch is an involution without fixed physical lines. Thus over **the entire graph** all nonunit r14 edges from b constitute a matching. They are not an independent use of six arbitrary dense graphs.

If p is isolated among b's positives, ±δ_p has just one double and (b,p) is recovered uniquely after choosing the sign with a positive double. If p has the unique positive neighbor q then δ_p has doubles +2 at p, −2 at q. The only other recovery is (b',q), where b'=d_p+d_q−b. It is native cost23, positive on p,q, and not a literal station. This is a fixed-point-free reflection on all b with a positive edge: d_p+d_q has coordinates −1 at private neighbors and cannot equal 2b. Its positive edge is the same pq. Consequently each physical nonunit 028 belongs to **exactly one block**, either a singleton b with no positive edge, or a reflection pair {b,b'} with a positive edge. In a paired block the central labels of the two matchings describe just two shared axes, δ_p(b)=−δ_q(b') and δ_q(b)=−δ_p(b'); they are counted once. Every realized central edge is an isolated component, since it already exhausts both matchings at each endpoint.

## Full blocked graph, including all four-by-four dark labels

Write a,b0 for the physical positive edge in a reflected block, to distinguish its endpoints from the field b. Let C_b,C_b' be the four other positives of each field. These sets are independent and all darks miss both central sites. On C_b the other field b' has value −1 and conversely, since d_a+d_b0 is zero there. In particular the two dark sets are disjoint. For c in C_b, k in C_b' put α=d_c−b and β=d_k−b'. Then
```
b·b'=−5,    b'·α=b·β=0,    α·β=7−7A_ck .
```
Each matching has degree at most one per vertex. Suppose a noncentral vertex has both matchings active. Orient its representative x to b·x=−7, x_c=1. If b'·x=−7 write σ=+1 and x_k=1; if b'·x=+7 write σ=−1 and x_k=−1. Its two neighboring lines have representatives x−α and x−σβ. Since b'=d_a+d_b0−b and no central site can give a second positive for b, the pair of central values x_a,x_b0 is −1,−1 for σ=+1, and 0,0 for σ=−1.

* If σ=−1, the k-coordinate of x−α is −2+A_ck. It must be unit, so c,k are adjacent.
* For adjacent c,k, α and β are orthogonal, and x−α−σβ as well as the two one-step neighbors have square 26. These four vertices are distinct even projectively (they share the same nonzero oriented residue). The four switches are real, exhaust the degrees on both matchings and yield exactly a square.
* If c,k are nonadjacent, only σ=+1 remains. On x−α both central coordinates are now 0, and for each t in C_b' one has (x−α)_t=x_t+A_ct−1≤0: only k could have started with x_t=1, and k misses c. Its b' product is still −7, so **the entire other matching is unavailable** at that endpoint. The other neighbor is symmetric. This is exactly a two-edge path. Its endpoints differ by α−β of square 42, hence are joined in the full short graph by a physical r21 edge (not one of the two r14s).

These statements cover all double-active vertices regardless of dark layout or the original bin; no longer alternating component is possible. A singleton block is a matching. Write i,P,Q for numbers of isolated edges, two-edge paths and squares over all nonunit blocks, ignoring isolated vertices. There are i+2P+4Q physical nonunit r14 edges, and their global forest can accept at most i+2P+3Q. Equivalently, if A0 and A1 count the actual (block, incident 026 line) flags in singleton and paired blocks respectively, the total rank is ≤A0/2+3A1/4. These flags need not be distinct between blocks.

**Joint r21 deduction.** Every two-edge path plus its endpoint r21 makes a triangle; each square makes a cycle with no r21. All P+Q cycles are independent over F2 on the **global** graph: every one contains a nonunit r14 edge of its own block component, not used by any other cycle. The uniqueness of the block proved above is necessary here. Even distinct paths with the same endpoint pair share only the r21 edge, not their witness r14 edges. Thus if J21 is the number of all actual same-direction 026 pairs at r21, the accepted counts in a forest jointly satisfy
```
f14_non + f21 ≤ (i+2P+4Q) + J21 − P − Q.
```
No factor counting native 042 *lines* substitutes for the physical pair count J21. This does not claim that every r21 pair is such an endpoint pair. More generally any actual native042 δ=u+v with u,v native028 can be bridged at every true-026 pair x,x−δ: x·δ=21 and x·u,x·v are multiples of seven ≤14, as larger products put x−u or x−v below the neutral minimum. The two products must be 14 and 7, giving a two-step r14 bridge. This last statement requires all cost-26 fields unit, as above.

## Global numerical scope and remaining actual demand

Only D=L=0, **not** B=g=0, is needed for the first two affine prices in the previous work. Remove both zero rows and move their coefficients to the target. On the larger two-absence face:
```
T + (994354228642936920/1013147579736689939) B
  + (3915560769338452631/1013147579736689939) g
≥ (11758039121301425177610 + 1127634284367483060 I)/1013147579736689939 .
```
The two costs are <1 and <4 respectively. Hence **M≥11606**, or ≥3178 excess uses of the 8428 norm-5 directions. Even after granting two uses to every *genuine* native 028 line, M−2U≥11606: its coefficient 2·1127634284367483060/1013147579736689939 exceeds two. If C222≥10 and C123≥202 then **M≥12235** on the same larger face, again with positive extra price for I. Pairs can involve nonunit 026s or positive-charge 337s once the two absences are dropped.

Additional exact prices with D=L=0:
```
M−H−2N−5U ≥ 9945,       M−H−4N−7U ≥ 8448.
```
With **no absences at all** the full-rank price is M+300D+1000L≥11528, improving the previous 11301.

On the sector g=B=0 as well, M=T and the true-026 forest has at least T−8428 net connections. Its r42 connections cost ≤H by the existing physical forest theorem; remaining r35/r28 long edges are not counted as free. Thus even after granting each nonunit native 028 direction two free r14 uses, each genuine native 028 five, and each 020 its r42 charge, at least **1517** other net receipts are necessary. With respective allowances four and seven, at least **20** still remain. These are uniform throughout the currently live T range, without an obsolete upper shelf. For example if Z counts all accepted r35/r28 plus all r14 genuine excess beyond five per line then
```
Z + (i+2P+4Q) + J21 − P − Q − 2N ≥1517 .
```
A sharper implementation may use actual accepted f14_non rather than its group rank, intersect the reported raw capacities, or use actual directions instead of upper allowances. No statement here rules out the entire face.

**Replay:** `python3 -I verify.py ATLAS_DIR BASE_PY`. The standard-library checker reconstructs all five 221-coordinate prices, removes the two zero rows rather than assuming their absence, and independently replays the switching and coverage arithmetic for the two possible projected signs and both adjacency values.

