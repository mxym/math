# Whole stock prices for ordinary 020 and native 028, and genuine connectivity receipts

Zhang, Yongxian

## Two unconditional rank-38 inequalities

Let D=G016/2, L=G024/2, H=G020/2 denote actual unoriented neutral axes; all three short shells consist of signed units. C=C028/2 is the entire physical **native** unoriented norm-28 stock (not all ordinary norm-28 vectors). The mixed norm-26 pool is M=G026/2+G337=T+4G121+G337 with T the genuine unit unoriented 026 population; positive-charge 121 and 337 fields count once. With no absence whatsoever, the actual character prices are
```
M−H−5C+300D+1000L ≥ 8446,
M−H−5C+1000D+4000L ≥ 8547.
```
In particular when only D=L=0 the mixed population exceeds 8,428+H+5C by at least 119. If G121 or G337 is present the excess is **not necessarily pure**; do not claim the neutral geometric inverses below for mixed pairs.

## Pure face: no 016, 024, 121 or 337

On this face M=T. The new unconditional (within the face) integer bounds are
```
T−H ≥ 11339,        T−H−C ≥ 10833,        T−H−5C ≥ 8549.
```
These are upper prices on the **real stocks**, not a guess that a native axis has at most five splittings. They complement the [previous T≥11363 result](https://github.com/mxym/math/commit/2c975824da638a135d7771a00c023a5ddd717edb). Some sharper endpoint constraints:
| range of the genuine T | H (all unoriented 020) | C (all native unoriented 028) |
|---|---:|---:|
| T≤11,363 | ≤1 | ≤498 |
| T≤12,000 | ≤353 | ≤674 |

The four cap witnesses are checked after *removing* the cap row, so each also yields a global affine upper bound on its stock as a function of T. The rational slopes are printed on replay. The endpoint bounds do not assert that exact T=11,363 is attainable. None of these prices rules out the entire four-absence face.

## Which connections still need a real payment?

Normalize 026 fields in each of the 8,428 bins to its one chosen finite residue v. On actual distinct pairs in that bin write r=||x−y||²/2∈{14,21,28,35,42}. **No pruning** is used. At r=28,35,42 the ordinary sums have squares 48,34,20. If x+y=z+w in projective orientation, the doubled residue 2v determines the same bin and fixes the sum orientation. A different splitting uses four distinct endpoints, and equal norms imply that (x−z) and (x−w) are orthogonal. Their half-squared radii add to r. The opposite sides have equal radii. Thus the three possibilities for the two shorter sides are
```
r28 → 14+14;    r35 → 14+21;    r42 → 14+28 or 21+21.
```
Contract all r14 and r21 edges in each bin. A multiply split ordinary 048 or 034 now has **zero** new connectivity: both cross sides are short, so all four endpoints of any two splittings are already connected. For a multiply split 020 at least one side is short on each such rectangle. Adding just one representative edge therefore connects the ends of *every* other splitting of that 020: compare each with the representative, pair corresponding ends by the short opposite sides. If both sides are short it adds nothing. Consequently every genuine 020 costs at most one extra **forest edge** even before any vertex deletion. This does not bound its number of decompositions or its raw edge count.

More precisely choose a spanning forest of each bin by taking first r14 and r21 edges to connect their components, then enough r42 representatives and single-splitting r28/r35 edges. Let f21 be the number of retained short r21 edges, let n_d count retained r14 edges with unoriented native difference d, and let s48,s34 count the distinct single-splitting ordinary 048,034 axes actually used. If b is the number of occupied bins, this covers exactly T−b forest edges. For every nonnegative integer j the remaining receipts satisfy
```
f21 + sum_d max(n_d−j,0) + s48 + s34 ≥ T−8428−H−jC.
```
Indeed the discarded first j uses per native d cost at most jC, and all r42 contributions at most H. Different r35 or r28 singleton sums are actual distinct eligible ordinary axes; a large undifferentiated 034 or 048 shell is not the actual right-hand stock. The three exact joint prices now require respectively **2911, 2405, 121** such net receipts for j=0,1,5 (regardless of how a permissible forest was chosen). In particular even granting five free uses of every actual native 028 and every genuine 020 once still leaves a positive gap. It is **not** a contradiction: r21, heavily reused native 028s and singleton ordinary 034/048 can still pay. The 32,100 pruned-slot excess refers to a different incidence count.

**Independent replay:** `python3 -I verify.py ATLAS_DIR BASE_PY`. The existing 221-coordinate generator is the exact same Git blob as the [previous four-absence proof](https://github.com/mxym/math/commit/2c975824da638a135d7771a00c023a5ddd717edb); it pins the two input atlas hashes. The nine small exact duals are included, using only the already established unrestricted rows and the explicit face equalities: no numerical solver, newly conjectured row or sample graph is needed.

