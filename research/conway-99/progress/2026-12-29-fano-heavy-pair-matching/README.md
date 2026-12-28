# Universal heavy-pair matching for Fano triples and genuine 026 axes

Zhang, Yongxian

Let F be the number of genuine unoriented Fano lines, T the number of genuine unoriented 026 axes, and a,b,c,d the four physical unordered Fano-pair counts in the [intersection table](../2026-12-28-rank38-fano55-and-no018-337/). The conflict pairs have types a (absolute product one) and d (absolute product four with blind intersection two). They pay disjoint real 026s in quantities a,2d, respectively. No axis used below belongs to those targets, by [the pointwise product separation](https://github.com/mxym/math/commit/60442a02fc2d29c51b366f45d80e94876002d297).

Consider every signed-product-negative Fano triple with absolute products 2,2,4; the unique product-four pair is its **heavy pair**, regardless of whether its physical type is c or d. Orient the three summands so their pair products are all negative. Their sum determines an unoriented genuine 026 axis Y. **All heavy pairs actually used by such triples admit a simultaneous injection into the actual remaining 026 axes**, assigning each pair an axis of a triple that contains that same pair. This part holds at all ranks, for every palette and all multiplicities of triple representations. At rank 38 it gives the unconditional price
```
  T ≥ τ(F,10) + d + d_used,
  τ(n,k)= k·binom(q,2)+rq,    n=kq+r, 0≤r<k,
```
where d_used counts distinct type-d heavy pairs actually used by negative one-heavy triples. In particular T≥τ(F,10)+d. The previous low-R restriction is removed; the separate three-pair saving on small packets can still be used in its own range. No no-018 hypothesis occurs above.

**Proof.** Form the bipartite graph between used heavy pairs H and used actual axes Y. Draw an edge when this invoice occurs. For any fixed orientation of an axis Y, each constituent has product 10 or 8 with Y, so if it appears its orientation is unique. Distinct triples of Y share no Fano line: after cancelling the common signed field, the two-field sum determines its summands (one constituent has product at least 10 with the sum but at most 8 with two other distinct fields). Thus the degree k_Y is exactly the number of representations, not just a bound on it.

Fix one invoice (H,Y), and denote the contributing triple by x,g,h, where H={g,h}. Then g·h=−4 and g·Y=h·Y=8. For every other representation Y=y0+y1+y2 the three numbers g·yj are drawn from ±1,±2,±4, and sum to 8; the only multiset is {4,2,2}. The same is true with h in place of g. At least one index j therefore has g·yj=h·yj=2. The mixed triple g,h,−yj has all negative products −4,−2,−2, so yields another genuine axis, with the **same heavy pair H**. Its unoriented 026 cannot equal Y: the triples intersect in g,h but are different. Choosing one such j from each of the other k_Y−1 representations gives different axes for the same reason. Consequently deg(H)≥k_Y along *every* invoice edge.

For any set A of used heavy pairs, count at each incidence the weight 1/deg(H). Its sum is |A|. Bounding it above by 1/k_Y at that edge yields at most the number of neighboring axes of A, even when the target is used many times. Hall's theorem gives the stated injection. In particular the number of used heavy pairs is ≤T−a−2d.

Make a graph on the F Fano lines consisting of all a,d conflict pairs and the actually used heavy pairs, removing coincidences. Its independence number is at most ten in rank 38: an independent set contains only clean type b,c pairs and no negative one-heavy triple, precisely the local hypotheses needed by the [ten-line certificate](../2026-12-26-rank38-fano-ten/). This is independent of 026s elsewhere. The graph has at most a+d+(T−a−2d)−d_used edges, because every used d was already a conflict edge. Turán's theorem on the complement gives the displayed result.

For example, any F=28 needs T≥26, F=35 needs T≥45, F=45 needs T≥80, and F=54 needs T≥120. These are necessary minima before adding d and d_used; no example is asserted. As affine original-stock rows one can use T−jF+10·binom(j+1,2)≥d+d_used for every nonnegative integer j. The earlier rank-38 second-entry lower bound T≥26 still holds when F is small by its separate original-coordinate certificate, not by these rows alone.

**Replay.** `python3 -IBu verify.py` tests all signed-product triples, the intersection-of-light-columns argument, and the piecewise-affine formula. The injection proof itself is the local construction followed by Hall's theorem; no numerical relaxation is used.
