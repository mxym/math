# Fifteen long co-positive 337s have at most three bad hats in every rank-38 entry

Zhang, Yongxian

The previously paid (15,4) equality family does not occur. Together with the [thirteen/five exclusion](https://github.com/mxym/math/commit/b87a726a3fc8aec53b5f62eb712495c8f3557849) this implies **t+2z≤22** for any long family of t actual co-positive 337s with z bad hats in rank 38 and improves the classification at t+z=19. No assumption on the existence of any sign or native marker is used.

## One signed count on the true 228

Suppose there are fifteen pairwise long 337s at fixed roots P and four are bad (one missing common neighbor). Write H for both common neighbors, T for the sum of the four bads, S for all fifteen. By the [original (15,4) theorem](https://github.com/mxym/math/commit/5755d6e0406e8c3215314f4af7281e6c7a338d4f), two miss each hat, there are six wholly oriented orthogonal lines with multiplicities 2,2,2,3,3,3, and

    Y=S−7D_P−D_H+3·1

is a genuine signed-unit charge-two field of square 28. It has three positive and twenty-five negative sites. On (p0,p1,h,j) it is (−1,−1,1,1); thus only **one** positive site outside these four. Its product with a bad source on a line of multiplicity n is 3−2(n−1), namely +1 on a double line, −1 on a triple line. Within a line distinct members have product 16, across lines 18.

Set R=T−2D_P−2D_H. Let u be the number of unordered same-line pairs inside the four bads and v the number of them on size-three lines. Directly T²=18·16+19·4−4u, T·D_P=104, T·D_H=20 and (D_P+D_H)²=60, so R²=108−4u. R has charge four (coordinate sum −44), taking values (2,2,−4,−4) on the four square sites. Its exterior sum is −40, and its exterior squared norm is 68−4u.

The station identities give Y·D_P=−6, Y·D_H=22. Thus R·Y=(4−2v)+12−44=−28−2v. The square contributes −12 of this; outside, the product is −16−2v. Let a be the integer value of R at the unique exterior Y-positive site. On Y's exterior negative sites the sum of R is a+16+2v. On its exterior zero sites the sum is −56−2a−2v. Since x²≥x and x²≥−x for **integers of both signs**, these two regions and the unique positive site force the exterior squared norm to be at least

    a²+(a+16+2v)+(56+2a+2v)=a²+3a+72+4v≥70+4v.

This is strictly above 68−4u even at u=v=0. No additional 228 inventory bound, fitting, layout search, or existence assumption on the remaining root fields is needed.

## Whole-graph consequences

From the [full-rank chart](https://github.com/mxym/math/commit/5755d6e0406e8c3215314f4af7281e6c7a338d4f) with the [subsequent six-bad limits](https://github.com/mxym/math/commit/8c26005efcce9df6ed6a2c1a782ce67d86c9e8f1) and [thirteen-long cap](https://github.com/mxym/math/commit/b87a726a3fc8aec53b5f62eb712495c8f3557849):

* t+z≤19, now with equality only possibly at (17,2) and (18,1);
* t+2z≤22, with equality only possibly at (12,5) or (14,4);
* t+3z≤27, with equality only possibly at (12,5).

Here t≥19 is impossible even with no bads. If N is the actual unordered short-pair count, Nbb its bad–bad part, B the total number of genuine 337s, and H26 the number of bad 337s (oriented genuine negative-P3 026s), deleting the least-weight endpoint on a short edge, with weights one for good and 1+s for bad, gives

    N+2Nbb ≥ B+2H26−91,476,
    N+3Nbb ≥ B+3H26−108,108−K12,
    N+Nbb ≥ B+H26−74,844−K17or18.

K12 counts distinct root pairs carrying a (12,5) long family, not all twelve-subsets; K17or18 counts the union of the possible (17,2) and (18,1) root positions with the physical receipts given by the prior theorem. Charges at different s are not separate lower bounds to add. Neither a whole rank nor a broad marker entry has been eliminated.

Run `python3 -I -B verify.py` for all labeled 2+2 bad placements, physical source Gram and integer contradiction.
