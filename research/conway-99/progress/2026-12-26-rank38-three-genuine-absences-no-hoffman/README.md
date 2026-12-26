# Rank 38: no original Hoffman block when genuine 016, 026 and 337 are all absent

Zhang, Yongxian

**Results.** For a physical raw cost-26 neutral axis with a single double entry, at most eleven unordered splittings into true 018s form a red-free family. Red means that the two split-difference fields have absolute real scalar product 14. On rank 38 this gives the unrestricted inventory row
```
E5 <= 22 T + 55 g + V(16,26,30),
```
where T counts unoriented signed-unit 026s, g counts actual positive-charge 121s, and V counts physical boxes once, including any eligible category. In the absence of genuine 016, 026 and 337 this gives E5<=55g. Two rational 221-coordinate dual certificates then give g>=1524 on that face and g>=1556 if one native Hoffman block exists. But even one block requires g<=1540 when no 337 exists. The face therefore **has no native Hoffman block**. The remaining J=0 subface, the rank, and the full graph are not excluded. No absence of 018 is assumed.

## Exhaustive local board, without graph symmetry

In the [physical inversion](https://github.com/mxym/math/commit/5f21abfdbdc2d6eb9e20c8302c4f9a57eabd22f2), orient the single double +2. The axis is uniquely q=d_p-c where d_p=(3I-A)e_p and p is an isolated positive of the true 121 field c. There are 3g such unoriented axes, one per isolate. There are g opposite-double axes (the two main-edge ends and the reflected 121 identify the same oriented/unoriented object as in the inversion) and T genuine axes. The following board is just the [proved 121 isolated-positive star](../2026-12-26-121-positive-star-code/README.md). We give details to specify the cover.

The 14 neighbors of p are seven isolated mate edges. Six negative tips Y0,...,Y5 have zero mates M0,...,M5 and the remaining pair u,v is zero. The four other positives P0,...,P3 use the unordered star-parent pairs (Y0,Y1),(Y2,Y3),(Y4,Ma),(Y5,Mb); P0P1 is the one positive edge, P2,P3 the other isolates. Every exterior vertex has a unique nonmate pair of star parents, since every pair of nonadjacent vertices has exactly two common neighbors. The six negative tips occur exactly once amongst these four labels. The two zero witnesses are **different** M's: they see two positive vertices, and the [equality case for a neutral 121 site](../2026-12-20-cost21-six-exceptional-dark-witnesses.md) forces their mates to be negative. In particular they cannot be u or v. Thus a!=b, a!=4 and b!=5. Relabel the two YY pairs, their respective ends and the two YM positives freely. Of the 21 choices there are four orbits: (a,b)=(0,1),(0,2),(0,4),(5,4), sizes 4,8,8,1. This is relabeling named data, not imposing automorphisms on a graph.

Ten further independent negative vertices S0,...,S9 lie outside the star. A negative sees exactly two positives; the known multiplicities from the same [121 proof](../2026-12-20-cost21-six-exceptional-dark-witnesses.md) give their positive pairs, in order,
```
01, 02,02, 03,03, 12,12, 13,13, 23.
```
All ten have their two star parents in T*=(M0,...,M5,u,v). The required S-degrees are two for the ordinary M, three for Ma,Mb,u,v. These follow by counting the negative neighbors of each zero tip: its number of negative neighbors is its number of positive neighbors plus two, with its mate already negative except at u,v. These data specify the entire induced graph on the 29 named vertices once the ten two-parent labels are given. In particular there is no S-S edge or additional P-P, star-star or star-P/S edge.

Each of the eight T* rows is assigned a subset of the ten S labels of exactly its prescribed degree; each S occurs twice in total. Distinct rows have at most one S in common (u,v have none), and no row can contain the two S copies of the same positive pair (their two mutual common neighbors are already specified). At every step we may discard any induced pair with too many common neighbors (more than one if adjacent, more than two otherwise). We canonically name the two identical positive-pair receipts by order of first occurrence. They cannot occur simultaneously for the first time in any one row. After all rows have been assigned, sort the two copies inside each doubled type, act by just the stabilizer of the two exceptional labels in the permutations above and the swap of u,v, discard a board only in favor of its smaller relabeling. Every actual board has such a representative. The four exhaustive counts after this are 71616, 140154, 122588, 7436 respectively, total 341794.

## From a board to an integer Gram obstruction

The restriction of q has +2 at p; zero at the six Y; -1 on T* and P (12 sites); +1 on S (10 sites). This contains the entire support of q. For a split q=x+y put w=x-y; w²=46, w perpendicular to q. Both 018 fields are positive at p. Independence of their positive shores gives w=0 at each Y and w=0 at p. At all 22 singletons w is ±1; orientation w(M0)=+1 chooses one order for each unordered split. Since w is a neutral -4 eigenfield and w_p=0, its eight T* values sum to zero. On each of the real q-negative edges uv, P0P1, MaP2, MbP3 the two w values are opposite (the two negative tips must be distributed between x and y). Orthogonality to q says the number of plus signs on the ten S sites is one less than on the twelve minus sites. These tests give 40 negative-shore sign vectors and 9408 possible full words for every exceptional-label type. Dropping all constraints on the remaining sites makes the test conservative.

For any red-free collection of *distinct splits*, the [real split-angle list](../2026-12-25-rank38-026-axis-capacity/README.md) gives w_i·w_j in {-6,-2,2,6}. Starting from the actual graph's -4 projector P=(27I+1 1^T-9A)/63, remove q q^T/26. On the 29 named vertices the resulting projected coordinate vectors have Gram
```
G = [26(27I + 1 1^T - 9 A_board) - 63 q_board q_board^T]/1638.
```
Let E embed the 22-word s into the last 22 coordinates, and Z be the matrix of projected coordinate vectors (columns). For an arbitrary rational 29-by-22 matrix U and every list of physical split differences w_i with words s_i, the Gram of w_i-Z U s_i is the actual Gram of the w's minus the matrix with entries s_i^T H s_j, H=E^T U+U^T E-U^T G U. Hence the difference is positive semidefinite, without requiring G invertible. Floating-point elimination merely proposes integers 64U (bounded entrywise by 32768). The zero matrix is a legitimate fallback. The exact checker computes an integer L which satisfies L<=8192 H in positive-semidefinite order: floor every entry of 8192 H and subtract 21 more from each diagonal. The error matrix is symmetric diagonally dominant with nonnegative diagonal (21 possible off-diagonals each of absolute size <1). All decisive comparisons are integral.

Write l_s=s^T L s. Discard s if l_s>46*8192. Repeated signatures are not identified as repeated fields: if h different splits have the same word then
```
h² l_s/8192 <= ||sum w_i||² <= 46h+6h(h-1).
```
This bounds multiplicity by floor(40*8192/(l_s-6*8192)) for positive denominator, capped at the published universal red-free 22; if the denominator is nonpositive use 22. On the complete local runs every surviving word had upper multiplicity one. Two different words s,t can belong to the same red-free family only if for some theta in {-6,-2,2,6}
```
(8192 theta - s^T L t)^2 <= (46*8192-l_s)(46*8192-l_t).
```
This is an exact two-by-two principal minor of the residual Gram. Finally search all cliques in this necessary graph with the preceding multiplicities as upper weights, stopping only if weight at least 12 is possible. Each greedy color class is independent and therefore contributes at most its largest weight; branching is exhaustive on the uncertified remainder. None of the 341794 boards permits weight 12. The maximum numbers of surviving words across each orbit are 107,115,106,95.

The code uses signed 64-bit for Gram numerators, signed 128-bit for scaled division and final squared comparisons. Even for an arbitrary clipped witness, |Gnum_ij|<=980 and |M_ij|<=32768, so the double sum in Hnum is at most 29²*980*32768²<9e14 before scaling. The word sums involve at most 22² rounded entries, far below 64-bit; their exact square products remain in 128-bit. The floating-point proposal is not itself used in pruning. Expected board totals and the zero count are checked by the return code.

## Inventory and two exact certificates

The [universal rank-38 red-free bound 22](../2026-12-24-rank38-026-redfree-22/README.md) is valid on *every* raw axis. On each physical single-double the independent-family bound improves to 11 by the search above. If a raw axis has n splits and V_q red pairs, delete one endpoint per red pair to get n<=alpha+V_q. Each red pair is a unique physical (16,26,30) box and conversely, with a unique 026 axis. Summing E5=sum_q n(q) over the 3g,g,T axes gives the stated unconditional inequality. On the triple genuine-absence face T=V=0; it does not impose absence of raw nonunits. The same physical 221 cone, finite projector and native edge inequalities as [the earlier 1346/1374 certificate](../2026-12-26-rank38-three-genuine-121-1346-1374/README.md) apply; the sole extra inequality used in the two new rational duals is 55g-E5>=0. They give exact raw bounds 1523.465... (77 nonnegative rows, 66 equalities) and 1555.383... (76+35) with J=1; g is even by real principal-edge reflection. If J>=2 the previous [two-block argument](../2026-12-26-rank38-three-absences-at-most-one-hoffman/README.md) already excludes the face. For J=1 the same physical argument bounds g by 4*(693-308)=1540: every 121 positive edge avoids the one native 22-coclique when no 337, and each remaining edge supports at most four 121s. This contradicts g>=1556.

## Reproduce

```sh
c++ -std=c++20 -O3 one_double.cpp -o one_double
./one_double 0 1
./one_double 0 2
./one_double 0 4
./one_double 5 4
python -I verify.py /path/to/source.zip /path/to/original-221-verify.py certificate.json
```

The last command uses the same SHA-fixed archive and original base script as [the upstream 221 price](https://github.com/mxym/math/commit/b5849dddd4668d26c7bd545bbf6d0ad4529724d1). No LP solver or linear algebra package is needed for replay; a C++20 compiler and standard Python suffice. The finite proof bounds real families even on hypothetical graphs; no board is asserted to extend to one.



Independent complete cold replay: all four C++ runs exit 0, counts 71,616 / 140,154 / 122,588 / 7,436; zero unresolved, max multiplicity one. Both exact all-221 rational duals also passed independently, giving g≥1524 and J=1 g≥1556>1540.
