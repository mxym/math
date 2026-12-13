# No three doubled fibres in the first marked H46

Author: Zhang, Yongxian.

## Conclusion and hypotheses

In the first case of the three-double analysis (mxym/math b052263b7f33b83db87bca80964a305f476d2c11), **exactly three doubled fibres are impossible**. Along with the earlier exclusions for zero, one and two, this forces at least four for this case only. This is neither a new global upper bound nor an assertion about the other physical models.

More precisely, X is a hypothetical 118-cap in PG(6,3). Every four-space contains at most 19 points, and every 19-pencil has widths 46,43,43,43. Its section at infinity H is the 46-point model (0,21201328,55) or one of the eight marked presentations transported to it. In canonical coordinates assume that the 72 affine vectors of X sum to a=010120, their second moment is zero, and the three companions of any 18-cut in H whose normal is nonzero on a have widths at most 43. The other kernel point is b=122000. The projection R has rows

    000001  000110  012122  101002.

The previous coarse inversion (mxym/math 1be1f24, triangles520) gives a necessary list of 312 patterns of doubles D and omissions E under these assumptions, modulo simultaneous translation and simultaneous sign. Its terminal.txt is included unmodified, SHA256 6477369b6f66dfc8461d3b1eadaf850e029dd8bc60f740bd75d655610daedd30. The helper common.py is also unchanged. Use the earlier verification to regenerate that input; this package checks the physical step after that inversion. None of the 312 patterns is treated as a cap to begin with.

## Physical normalization

We work entirely in the six-dimensional exterior affine chart, with infinity H computed in common.py by the same Hill chart and deletion mask. A necessary condition on any selected pair x,y of different exterior points is that the projective direction of x−y is not in H. A second necessary condition is that no three distinct selected exterior points have vector sum zero. Both properties are invariant under x↦εx+w, for ε=±1 and a common translation w, fixing every point at infinity projectively. R has rank four, so every coarse normalization of the previous step lifts to such a transformation. The test uses no equality on absolute phases, moments, or sums after this change.

A linear section S of R is obtained by setting the first possible pair of independent extra coordinates to zero. The program verifies R S(y)=y and linearity. All nine candidates above y are

    S(y) + i a + j b,   (i,j)∈F₃² in lexicographic order.

The direction of the two points over a doubled site cannot be a or b because these are actual points of H. Among the four projective directions in their span, the other two are a+b and a−b. The program directly verifies the list of all 18 permitted unordered pairs in each fibre. Their centres are arbitrary elements of the nine-element shift space: the two points of any pair are its midpoint plus and minus a nonzero displacement, which here is, up to sign, one of a+b and a−b.

For each fixed pattern we take only its lexicographically first actual type-16 direction and residue with two doubles and two omissions. Existence and the labels are checked from D,E and H. This is a 27-point layer with two actual pairs and 23 single points. Outside it are 43 single points and one doubled fibre (ten further sites are empty). A single common translation along ker R centres the first pair over its section value S(y). For the first pair this gives exactly two choices, and for the second pair all 18 remain. Hence 36 ordered placements of pairs suffice. This choice does not change any coarse labels. There is no independent change of origin for the second pair or any other fibre.

## Necessary tests

The 36 placements are tried separately with actual physical coordinates recorded.

* Reject a forbidden difference among the four fixed points. With only two labels, two points on each, a three-point affine line cannot occur among them: two equal projected labels would force the third label equal as well.
* Initialize the nine-bit domains for each remaining occupied site by eliminating differences to the four fixed points that lie in H. In the inner layer also remove any completion of a triple with one point from each fixed pair. The section is linear, so a triple of labels summing to zero is forbidden exactly when the three shift indices, viewed in F₃², also sum to zero.
* Choose an unassigned inner single with smallest current domain (ties by label order), and try every remaining shift. Delete from the other unassigned inner domains all forbidden differences and all completions of a triple involving the new point and an already fixed point. For two distinct inner labels there is only one possible third label, namely minus their sum. When this third label is a fixed doubled site both actual lifts are tested. An empty domain is fatal.
* At every assignment also keep for each required outside site the nine-bit mask avoiding all H differences to the points assigned so far. A required single needs a nonempty mask. The remaining doubled site needs two actual points **in that one mask** forming a permitted pair, i.e. one of the 18 unordered pairs above. Its direction need not agree with either of the other two doubles. No cross-site compatibility is demanded between different outside masks. These are only necessary conditions; failing even this independent support test suffices. As points are added these masks can only shrink.

These operations never reject a restriction of a true configuration. In particular all comparisons use the same four fixed physical points and the same current inner assignments. The search would output OPEN with a physical leaf and remaining domains and stop on any survivor. The node budget would instead halt with an error. Neither occurs.

## Verification

In this directory with Python 3.10+ (no third-party dependencies):

    sha256sum -c SHA256SUMS
    python3 -B lift.py > replay.txt
    cmp replay.txt lift.log
    python3 -B static16.py > cross.txt
    cmp cross.txt static16.log

Each CASE row gives the triangle index and zero-based position of its E list in the previous terminal. Each LAYER row lists its actual oriented normal and residue, 25 inside occupied labels (two doubles first), and 44 outside occupied labels (the remaining double first). The PAIR row includes the two pair indices, four six-trit points, result, recursive nodes, failed inner-domain count and failed outside-support count. Index 0 or 9 for the first pair denotes the two signs at zero centre; 0 through 17 for the second pair denote both signs with every centre. DOUBLE is an immediate forbidden difference, PRE would denote presearch failure, ZERO exhausts the remaining choices.

All 312×36=11,232 placements end in 3,346 immediate rejections and 7,886 exhaustive failures. The latter visit 494,935 nodes, with 77,992 inner and 193,138 outer unsuccessful branch attempts. There are no open cases.

As a separate small check, static16.py takes D=0000,0001,1011 (triangle 16), its unique E list, and the physical layer with direction 0012, residue zero. It reconstructs the fibres directly from all 729 six-trit points, independently enumerates the 36 fixed pairs and uses no future-domain propagation, no outside test and no shift-mask arithmetic. After picking a single fixed order before each tree it tests only differences and triples with already chosen physical points. The 22 initial placements not already rejected take 189,583 nodes and cannot fill the 23 singles. The output includes a genuine 20-point local positive control, with four fixed points and sixteen singles, checked directly for all H differences and all triples. This partial layer is not a lift of an entire pattern.
