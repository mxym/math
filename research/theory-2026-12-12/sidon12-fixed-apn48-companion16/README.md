# Exact opposite-half companion of the fixed Gold-extension 48-section

Author: Zhang, Yongxian.

**Prior result.** The [classification of 48-point Sidon sets](https://github.com/mxym/math/blob/a78febb46b89666125b6fc483fd14322b5f593bc/research/theory-2026-11-20/binary-sidon-eleven/exact48/classification/README.md) places this literal section in the unique affine class of Chen's set. The earlier [opposite-16 classification](https://github.com/mxym/math/blob/a78febb46b89666125b6fc483fd14322b5f593bc/research/theory-2026-11-20/binary-sidon-eleven/exact48/chen-opposite16/README.md) proved that the size-16 companions are all translates of one another. This already rules out size 17: its 16-subsets would provide multiple 16-point companions in different translation orbits. Indeed, delete two different points in turn. The resulting 16-sets share 15 points and cannot be translates by a nonzero vector, since a Sidon 17-set has at most two points in its intersection with any of its nonzero translates. The contribution here is a separate direct replay based on the affine constraints of the literal Gold-extension section, not a new maximum.

**Local theorem.** For the literal \(A\subset\mathbb F_2^{11}\) specified below, the greatest size of a Sidon \(B\subset\mathbb F_2^{11}\) with \(\Delta(A)\cap\Delta(B)=\varnothing\) is exactly **16**. Here \(\Delta\) is the set of unordered distinct-pair XORs. The companion of size16 is explicit. The negative computation covers size17, including repeated input coordinates; it is not a heuristic search for size19.

**Separate ambient consequence.** Any Sidon set in \(\mathbb F_2^{12}\) containing an affine copy of this particular A has size at most64. Its 48 points affinely span their eleven-flat (the actual coordinates have affine rank11, also checkable by Gaussian elimination). The independently established [upper bound48 in dimension eleven](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/README.md) applies to all the points on that flat, so no extra points can be placed there. In the opposite eleven-flat the remaining points give a B of the local theorem, since any repeated within-half pair direction makes four distinct ambient points of zero sum. Conversely the explicit A and B on opposite halves do form a Sidon 64-set, since a forbidden ambient quadruple would have to use four points in one half or exactly two in each. This is only a result about containing the specified A; it does not assume other 48-sets are affine-equivalent to it and does not improve the global bound.

## Literal positive control and data

Encode a physical vector by \(x+64y\), \(x\in\mathbb F_2^6\), \(y\in\mathbb F_2^5\). The fixed A and its known companion C are:
```
A = 0,65,514,963,644,1989,1478,263,1672,1609,202,395,588,1933,334,1295,912,1169,1426,787,1556,1045,1366,1751,152,1817,730,1243,860,477,1118,1887,32,1122,804,550,169,299,237,1071,1712,1778,692,1974,1273,379,957,895
C = 97,1443,1637,1767,104,106,1324,110,433,115,181,1079,888,1914,316,126
```
These are the halves of the actual quadratic APN graph in the archived [Gold-extension check](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/apn.py), with the high output bit removed after splitting. The standard-library verifier regenerates both literals from the formula and checks all 2016 actual pair directions of the assembled 64-point set. No database search is needed for the proof. To get a positive construction, take the above A coordinates and add 2048 to each C coordinate.

## Physical affine constraints

The inputs of C form one coset of a 4-dimensional subspace \(R\subset\mathbb F_2^6\). For each nonzero input difference \(t\), let
\[
T_t=\{y\in\mathbb F_2^5:t+64y\notin\Delta(A)\}.
\]
Literal calculation verifies \(T_t\) is an affine 3-flat for \(t\in R\setminus0\), an affine hyperplane for \(t\notin R\), and for those 48 hyperplanes each occurring nonzero binary normal occurs exactly three times. Let \(H_t=T_t-T_t\) be the direction space. Any companion B requires all its cross-input output differences at input delta t to belong to \(T_t\); this is a linear affine constraint on actual outputs before testing repeated pair sums. The complete target17 search can choose a group of at least five points in one of the four input cosets of R. Translation of all of B preserves every pair direction in B, so it is allowed independently of A.

## If that group has at least five distinct inputs: exact sheet cover

Translate the chosen input coset to the one used by C. Select one output at every distinct input in the group. Compare this partial graph with C on the same inputs. Their output perturbation \(L(x)\) satisfies \(L(x)+L(x')\in H_{x+x'}\) for every pair of distinct inputs: both original differences reside in the same affine \(T_t\).

After fixing \(L\) at one distinguished input to zero by an output translation, the full 16-input linear system has dimension5. Its 32 solutions produce exactly 16 normalized translates of C (and thus Sidon templates) and 16 affine graph sheets. The verifier regenerates these solutions and directly validates both families. For a partial input set \(S\) of size 5 through16, construct its own normalized homogeneous system and restrict the full solution space to S, subtracting the value at the chosen anchor. The restriction image lies in the partial kernel; the verifier checks equality of their dimensions for **all 63,019** input subsets of those sizes. Thus every partial graph in this arm really extends to one of the templates; this statement concerns allowed differences, not extension to a full Sidon graph.

In a graph sheet branch select the actual subset of inputs; mate variation at selected inputs is allowed, including extra outputs at those same inputs. Native candidate generation also includes all physical points in the other three input cosets. Each new point is tested against exact A differences and exact used B differences. For the original C template there are sizes5–16. Every affine template is itself a 4-flat, so a Sidon subset has at most6 points by the pair count \(\binom72>15\); the native searches use sizes5/6 for all sixteen such templates. These close the arm even if the original B has repeated inputs.

## If the group has two to four distinct inputs: exact fiber cover

Translate an actual point to 0, so the chosen coset becomes R and input0 and output0 are present. Choose the remaining distinct input support among the other 15 inputs of R. At each input choose the least actual output there as the baseline. Enumerate all affine-compatible baselines; reject a true repeated pair direction. At an input \(x_i\) the difference between any further output and its baseline must lie in
\[
K_i=\bigcap_{j\ne i}H_{x_i+x_j},
\]
because its differences to the other actual baselines must remain in the same affine subspaces. Enumerate all larger output choices in that fiber with this necessary condition and the complete physical Sidon test, including all group sizes at least5. Any actual group is covered, with a unique baseline for the normalized group. The exact search then tests extensions into the other three input cosets, not into unused inputs of the carrier coset. There are precisely 15/105/455 root supports for support sizes2/3/4 respectively. Larger branches are not pruned by clock or heuristics.

In either native arm the eventual tail simply enumerates compatible physical candidates in order, maintaining the true used pair-direction table. Intersecting or discarding candidates is done only when their addition would already repeat a pair sum, meet \(\Delta(A)\), or the remaining number is insufficient. Distinct selected points ensure that their differences from one new point are mutually distinct. Unrun trials are not credited.

## If the group uses only one input

Again translate one actual point to 0. Its at least five output points span a subspace of dimension at least4, since the pair bound precludes a 5-point Sidon subset of a 3-flat. If the span is five-dimensional, every cross-input hyperplane normal is excluded, and no other input coset has a point; a single input fiber could not contain17 by the elementary pair bound. If the span is four-dimensional H, a point in another input coset requires the cross-input normal to be the sole nonzero normal to H. There are at most three such input differences by the literal normal count, so at most four input fibers in all. Their outputs each lie in an H-coset; differences within each fiber thus lie in a common 15-element nonzero direction set. The sum of the four binomial pair counts cannot support size17 (its minimum at \(5,4,4,4\) is28). This exhausts the single-input branch without computation beyond the short fixed normal check.

## Fixed replay and scopes

Run `python3 -B -S verify.py` in the unpacked directory, with GCC C++17 and GNU binutils on Linux. It independently verifies all literal geometry and the whole support-extension lemma, checks fixed source SHA, then compiles and runs the three searches and the positive control. `--geometry-only` omits compilation. The raw `NATIVE-RECEIPTS.txt` records actual negatives and the literal positive. Native commands in source-name and argument form:
```
sheet-s.cpp       5 16 17
sheet-l.cpp       0 15 17
small-support.cpp 2  4 17
sheet-s.cpp      16 16 16  # positive control only
```
These are 12 S scopes, 32 L scopes, and three small-support scopes; all true negatives exit 0. The first three commands rule out B size17, and hereditary Sidon/compatibility rule out larger mates. The fourth command actually emits the 16-point companion; its historical print label says `TRUE_B19_SINGLE_SHEET_CARRIER`, but the actual argument is 16 and the emitted physical list has exactly16 points, not 19.

Independent review regenerated the sheets and checked support coverage, original completion receipts, the repeated-input cases, and a fresh native replay of the positive construction. See [the audit receipt](INDEPENDENT-SHORT-AUDIT.txt). It did not repeat the entire negative search.
