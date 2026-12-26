# Excluding the entire nine-native-123 population on the fourth no-125 entry

Zhang, Yongxian

Consider either rank-38 support with no genuine 018, 026 or 125: the exact eight-color +230 support and the nine-color +228,+230 support. Both have H=0. Write D for the number of ordinary unoriented 016s and N=C123−99 for the number of genuine native positive-charge 123 fields, not counting the ordinary stations. **N=9 is impossible.** With the previous N≤9 price these supports now require N≤8. This does not exclude either support in its entirety.

Suppose N=9. From the independently checked [native nine-field theorem](https://github.com/mxym/math/commit/c96649e239f385a01f03122d2772531d4a6b07f6) one has D≥422 and all nine actual fields Y are orthogonal to every 016 f. Every graph vertex belongs to at least 26 actual 016s. The Ys form a real 3-by-3 array whose distinct pair products are 9 in one row or column and −5 otherwise. All use the same positive-charge orientation. Let m(Y) be the number (0 or 1) of internal positive edges and let E be their sum. Each Y has six positives and seventeen negatives, with a matching of 1+m(Y) negative edges. At a positive vertex the negative-neighbor count is 6 plus its positive degree. See the [rooted triple lemma](https://github.com/mxym/math/commit/4a56ac8b02b5f9f1fdd35f99ec3739f554288d67).

## 1. At most four opposite crossings per physical edge

Two fields of product −5 cannot share a positive point p. Otherwise Y+Y′−d_p is an original charge-one field of cost 23. If it is one of the nine Y'', d_p is a sum/difference of fields all orthogonal to every f, impossible as d_p·f=7f(p) and p occurs. If it is an ordinary station d_q, then Y+Y′=d_p+d_q has cost 36, so p,q are distinct and adjacent (for distinct p,q the squared cost is 50−14A_pq; when equal it is 92). Orthogonality implies f(p)=−f(q) for every f. At least 26 sources contain p, but an actual edge is used by at most 20. These are all possibilities in the native cost-23 shell.

If Y,Y′ are in the same row or column, the difference is a native cost-28 axis as their product is 9. It is signed unit: a nonunit would be ±(d_s−Y'') for another of the nine actual fields by [nonunit native-028 inversion](../2026-12-26-native-016-contrast/README.md); once again d_s could not be orthogonal to all 016. Hence the two Ys cannot have opposite signs at a point. This proof does not claim every native 028 is signed unit.

Write P_p for the number of Y positive at p. Their indices form a clique in the rook graph, necessarily contained in a row or column if its size exceeds one. Thus P_p≤3. If P_p=3, the entire row or column is positive there; every other index meets a positive in one column or row, so **none of the nine Ys is negative at p**. For an edge uv let K_uv count the Ys for which exactly one end is positive and the other negative. Always K_uv≤P_u+P_v. If both P_u,P_v≤2 then K_uv≤4. Otherwise an end with P=3 admits no negative sign and hence the count is at most three. Consequently in all cases
`
K_uv − (P_u+P_v)/4 ≤ 3.
`

## 2. What a second negative tip costs

At a positive point p of Y, orient an actual supporting 016 f to be positive at p. Let k be the number of Y-negative points among the four f-negative neighbors of p. The [rooted triple lemma](https://github.com/mxym/math/commit/4a56ac8b02b5f9f1fdd35f99ec3739f554288d67) gives k≤2 since f·Y=0. If k=2, **some Y-positive point lies on the negative f-shore**. Here is the finite proof. The accompanying standard-library verifier takes in turn every one of the 16 roots of the complete 016 core and every one of its six choices of two specified negative tips. Color each core vertex with the Y sign or zero, requiring p positive and both tips negative. Apply exactly the matching, opposite degree and exterior-deficit-pair bounds of the preceding rooted triple lemma, using f·Y=0. No completed graph is assumed. If a,b,c,d are the four sizes (f+Y+,f−Y−,f+Y−,f−Y+), only (2,2,2,2), (1,2,1,2), (1,2,2,1) survive; hence d≥1. Both shores, every root and every tip pair occur in this check.

Write T for the number of triples (Y,p,f) with k=2. Every such event has an unordered pair of Y-positive points on opposite f-shores, one being p. Per fixed Y and positive pair, each separating 016 can pay at most two events, one per root in the pair. Multiple possible witnesses do not invalidate this upper bound. For a nonedge the [actual separating-source cap](https://github.com/mxym/math/commit/6eae8ef6a2685b4352da16569fb1f211ff651fcb) is five; for an edge the cap is twenty. A Y has 15−m(Y) nonedges and m(Y) edges among its positives. Thus
`
T ≤ 2 Σ_Y [5(15−m(Y)) + 20m(Y)] = 1350+30E.
`

## 3. The same events cost more than the entire supply

Let R_uv be the number of 016s using a physical edge uv; for adjacent endpoints on opposite support shores this is exactly the number of sources covering them both. Write ε_uv=20−R_uv≥0. A radius-one star at p has D_p supporting 016s; put s_p=70−D_p. A core uses four edges at each of its sixteen sites, hence 32 edges in total. The graph has 693 edges and degree 14. Therefore
`
Σ_e ε_e = 13860−32D ≤356,   Σ_{e incident to p} ε_e =4s_p.
`
Since k∈{0,1,2}, the indicator of k=2 is at least k−1. Sum this over all Y, all its positive roots and all 016s through the root. The k-sum uses each crossed graph edge with its actual R_uv. Summing the subtracted 1 yields Σ_p P_p D_p. There are 54 positive-root incidences, and each Y has 36+2m(Y) positive/negative edges, so Σ_e K_e=324+2E. Expanding the two sums and inserting the local deficit identity gives
`
T ≥ Σ_e K_e R_e − Σ_p P_p D_p
  = 2700+40E − Σ_{uv} (K_uv−(P_u+P_v)/4) ε_uv
  ≥ 2700+40E−3·356 = 1632+40E.
`
This strictly exceeds 1350+30E even when E=0, a contradiction.

Run `python3 -IB verify.py`. The finite part is just the necessary two-tip core classification; the inventory contradiction is integral. This does not rely on a floating LP, a near-realization of a Gram matrix, a no-Fano assumption or an inference from a raw 028 count to a genuine unit count. The required min D is actually 420 with this estimate (the previously proved 422 is more than enough).
Independent cold replay: all 96 named rooted tip pairs and 32,576 necessary restrictions, exactly the three displayed color cells; all ten integral E cases have strictly positive gap (weakest 282). The physical sign and deficit accounting were independently checked. Exit status 0. The [rook positive-site lemma](https://github.com/mxym/math/commit/6edbc51f34a0734632e38aaeea8f9b888e9d53a9) separately records the sign constraint.
