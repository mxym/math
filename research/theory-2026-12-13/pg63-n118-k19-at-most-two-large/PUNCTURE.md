# Marked 44-point sections: puncture and overlap census for a 19-cut

Author: Zhang, Yongxian.

**Local hypotheses.** H is a 44-point hyperplane section of a cap in PG(6,3), containing a solid of size nine and none larger. Inside H there is no four-space of size ≥19 containing a nine-solid, and no four-space of size ≥20. This is a subcase of the original one-hyperplane data, not a claim that every hyperplane has those properties.

## Physical inputs

Use the least intrinsic marked K18/J9 type anywhere in H. A nine-solid in H lies in three 18-cuts and one 17-cut by the width sum 71. The legacy single-bank construction in force119 supplies all 31,466 retained H44 placements after smaller-flag removals. Use all right placements, not the left-orbit representatives. The justification and file hashes are in the marked20 packet of mxym/math, 3b966dfee3d2ba11f89e8e6c4340caffe1572c76. Its marks.py is included unchanged. No size-dependent join result of force119 is used.

Test every one of the 364 projective normals in every retained H44. Discard for this census any row containing a twenty-cut. This leaves 12,806 placements. Of these 12,770 have at least one nineteen-cut and 36 have none. Process the full list of 69,982 incidences. The addresses are (p,y,j), where p is the intrinsic marked type index, y the original zero-based physical row index for p before smaller-flag removals, and j a lexicographic projective normal in six coordinates. The SHA256 of these records in compact JSON, one LF-terminated array per line, is a6703700ac01c7b48e13ef0e38340ce7b02f8a8b699ac333326130aaa0400777. The physical input to check.cpp, including all actual points on and off the nineteen-cut, has digest dbf2eb4545f852f60df9f2d7290c3fe58c0d59b57ff26794df45e4f8baadb948.

## Unique local completion, not an added point

In H drop the first nonzero position of the normal for K. On the kernel this is an isomorphism with five-space; projectively normalize the nineteen points X. Outside, first scale the normal evaluation to 1 and then drop the same position. Keep all 25 actual affine labels B. For each X the program evaluates all 121 normalized forms, checks maximum solid size exactly eight, and tries all 121 possible projective points. It rules out the existing points, the two other points on every secant of X, and all points in solid sections already of size eight. These are exactly the obstructions to adjoining one point while preserving both the cap condition and the upper bound eight on solids. Exactly one point q remains.

This is the no-nine completion of X **in the four-space**, not a claim for arbitrary nineteen-caps which may have nine-solids. It is also the situation in commoncut (mxym/math add49445486c2b428dcb3683525174fd72d747e7, SHA256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9): remove one point outside a size-eight solid, use a seven-frame eighteen-cut classification and the two possible orders of restoration. Here the stated checks are repeated on each record directly.

Choose a linear isomorphism F taking X∪{q} onto the Delta or Gamma 20-list and q to its **first** direction, with first-nonzero-1 normalization and lexicographic, most-significant-trit-first ordering. As in marked20, a fingerprint may suggest a chart, but the actual check requires all twenty images, the missing image, bijectivity on all vectors, and additivity by every basis generator. Write W=F(B) for the actual 25-set. In particular q is not appended to B. The code directly verifies that the number of pairs in B with difference parallel to q equals the number in W with difference parallel to the chart's first point. It may be positive. Even a zero count would not imply a permitted completion of the original cap; it asserts only that this specific obstruction inside H is absent.

## Parent overlap

Let A be the chart's 36-set. Define p(W)=max |W ∩ (σA+t)|, maximizing over σ=±1 and every five-dimensional shift. This p(W) is an overlap, not the unrelated type index p in the address. It is computed by all differences A_j−σW_i, then checked by a direct comparison on a maximizing sign and shift. Each section is processed separately, with two possible signs and 243 shifts.

This maximum is independent of a chart identification that places the actual nineteen points in the specified puncture. Indeed two such actual identifications must also identify q, by its uniqueness **for the no-nine completion**. Thus the transition map identifies the entire twenty-point sets. In any chart an affine parent together with the twenty directions, including q, is the image of the Hill 56-cap. The program checks the cap and verifies that its solid sections have size at most eight by all pairs of distinct normalized forms. Apply only the **intact** commoncut classifier to this auxiliary 56-set in the new coordinates, as in mxym/math cda3c9acc690f7497e090f2ac5d1fc4cdfeef8d2. It has no prohibition on other twenty-cuts. The whole 36-set must then be a signed translate in the new chart, and intersection size with W is unchanged. Reversing the coordinates proves equality of the maxima.

The punctured classifier that requires no twenty-cut is **not** applied to an arbitrary auxiliary 55-subset of the Hill cap. It may be used on actual qualifying no-nine sections under its stated hypotheses. A sum/difference test between exterior rays uses only the actual affine labels. For example (a,e)±(b,f)=(a±b,e±f) has nonzero transverse direction and can never be q. No obstruction based on a difference parallel to the missing point may be inserted into the actual cap test.

## Terminal counts

| Chart | Overlap p(W) | Pairs parallel to the missing point | Incidences |
|:---|---:|---:|---:|
| Delta | 23 | 1 | 72 |
| Delta | 23 | 2 | 32 |
| Delta | 24 | 0 | 18,698 |
| Delta | 24 | 1 | 39,864 |
| Gamma | 24 | 0 | 3,408 |
| Gamma | 24 | 1 | 7,908 |

The code numbers Delta as 0 and Gamma as 1. These are single-bank incidences. Nothing here counts simultaneous extensions or lowers the overall cap bound.

## Replay

Extract pg63-n119-no-nine.tar.gz from mxym/math commit 78e084a9cf5afa8878540a48c31deb5bc2d5ba95, pg63-cap-upper-118.tar.gz. From that archive extract components/force119.tar.gz (SHA256 f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e). Run from this package directory with CPython 3.10+, assertions and GNU C++17, substituting the archive path if needed:

    sha256sum -c SHA256SUMS
    python3 -B -S -u run.py ../force119.tar.gz
