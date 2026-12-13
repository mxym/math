# Two marked 44s and one no-nine bank of width at least 46 cannot share a twenty-cut

Author: Zhang, Yongxian.

Read GEOMETRY.md for the exact local hypotheses, coordinate argument, and deletion bound. Here are the verification details and the conditional consequence at size 118.

## Reproducible single-bank input

The source packet for the marked rows is mxym/math 78e084a9cf5afa8878540a48c31deb5bc2d5ba95, pg63-cap-upper-118.tar.gz → pg63-n119-no-nine.tar.gz → components/force119.tar.gz. Its SHA256 is f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e.

For the local physical coverage use the marked20 proof, mxym/math 3b966dfee3d2ba11f89e8e6c4340caffe1572c76 and its MARKS.md. Take a least K18/J9 flag anywhere inside each marked H44. Every J9 has three such K18 and one K17 by summing to 71 in H. All 118,436 physical rows and the 86,970 smaller-flag removals belong to the single-hyperplane construction; the 31,466 retained **right** placements allow every local minimum and all ties. This does not compare flags in two different hyperplanes. After such a change of frame the actual K may be any twenty-cut in that row. Test all 364 projective normals and keep all twenty-cuts: 25,098 incidences from 18,660 placements. No orbit or matching-based deletion is used in this count.

The included marks.py is unchanged from marked20. The complete ordered (type, original row index, normal index) digest is 5da3dcefc5156e3af7559f75af490f8c32d4bf7407db8fe504d3106eb1642247. The full input to this new native test is checked byte-wise by SHA256 14c7f17e54060c546314b55027ae9147df8038673f7504f66d0d6e9f6aaea430. Both match the preceding packet. No numerical matching conclusion is borrowed from a different threshold.

## Check

For each incidence, run.py removes the first nonzero position of its normal after using value zero on the cut (then normalizing projectively), or value one outside. The 20 directions and 24 exterior labels are kept in the same coordinates. It makes the two Hill charts the same way using normals 000001 for Delta and 000111 for Gamma. In the Hill model the normalized projective points have supports 123,124,245,345,135,146,156,236,256,346 or all six positions with an even number of entries one. The 66,066 unordered pairs of distinct projective normals on its six coordinates cut out 2,5,8 points in 9,240, 22,176, 34,650 cases respectively. Each solid is represented, since any codimension-two subspace is the common kernel of two independent forms.

The chart finder must verify all twenty projective images under an actual bijection of the 243 vectors additive by every coordinate generator. The trit order is most significant first. For a transported exterior 24-set W and the affine 36-list A prepare

    E_s(t) = { j : A_j ∈ (−1)^s W + t },       s=0,1.

Their largest cardinality over all 486 placements equals p(W) by inverting the corresponding affine change on the two intersecting sets. The maximizing witness is checked again by direct point comparisons. For an edge from i to j in the sum graph one needs j in E_s(t−A_i); in the difference graph the condition is j in E_{s xor 1}(A_i−t). These are simple rearrangements of A_i±A_j ∈ (−1)^s W+t.

In each of the 972 layouts the program finds actual edges by greedy matching and, if needed, augmenting paths. It need only reach 47−p(W). Every returned matching is checked for distinct endpoints, and every matched sum or difference is independently tested for direct membership in the transformed W, without relying on the mask lookup. A failed numerical test stops the entire program with a report of the actual physical row, coordinates, matrix, graph and matching. Correctness does not rely on the search finding maximum matchings. On the same ten pilots as marked20 all entries are compared to their pointwise definitions, and the untruncated minimum matching values agree with that separate pilot.

| Chart | p | Incidences | Layouts per sign of the edge operation | Proven m lower bound |
|:---|---:|---:|---:|---:|
| Delta | 20 | 6 | 2,916 | 27 |
| Delta | 22 | 82 | 39,852 | 25 |
| Delta | 23 | 22,018 | 10,700,748 | 24 |
| Gamma | 23 | 2,992 | 1,454,112 | 24 |

Thus m(W)+p(W)≥47 in all 25,098 incidences and both edge operations. The calculation covers 24,395,256 layouts in total. The displayed m values are lower bounds, not claimed exact minima. In VERIFICATION.txt each BIN record gives chart (0 Delta, 1 Gamma), overlap, incidences, and for sum then difference the layout count and minimum attained certificate size. Each SUM_DIFF gives operation (0 sum, 1 difference), layouts, and how many reached augmentation. The two final exits are for the native process and the Python checker.

## Conditional consequence, not a global bound

Suppose a 118-cap satisfies the following:

1. no four-space carrying at least nineteen points contains a solid with at least nine;
2. every hyperplane of width at least 45 is internally free of nine-solids;
3. all hyperplanes have width at most 46.

Then it has no 20-cut. Indeed a solid of size at least ten contradicts (1) by the sum over its thirteen four-spaces, 118+12·10>13·18. The four widths on a twenty-cut sum to 178. The width table at 3b966dfee3d2ba11f89e8e6c4340caffe1572c76 uses the local triple/four-bank exclusions when all its ≥44 members are internally free of nine-solids, the two-bank calculation for 46,46,43,43, and the first marked matching test whenever there is a marked 44 and two no-nine partners of widths at least 44 summing to at least 90. Its only remaining pattern is 46,44,44,44 with all three width-44 members marked. Two of these together with the 46 contradict the present result.

This is not an exclusion of nineteen-cuts, a proof that the three premises hold for every 118-cap, or a new global bound.

## Full verification

Use Linux, CPython 3.10+ with assertions and GNU C++17. Run from this extracted directory. Place force119.tar.gz one level above or substitute its actual path.

    sha256sum -c SHA256SUMS
    python3 -B -S -u run.py ../force119.tar.gz
