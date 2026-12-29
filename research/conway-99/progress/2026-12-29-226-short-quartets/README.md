# A rank-38 original-221 price before deleting shortest 226 pairs

Zhang, Yongxian

Use the first rank-38 entrance (018 present, genuine 026 absent) with no 016, 024, 121, 228 or 230; in particular this includes the remaining L+226 palette. Write N for the number of unoriented genuine 018 axes, G for genuinely signed 226 fields in their positive charge orientation, and L22 for the unoriented norm-22 neutral stock of the original 221-coordinate atlas. Without restricting N, one has
~~~
3241 (G − L22) + 34901 N ≥ 42437446 .
~~~
This is not just an estimate at the two endpoints N=500,550. The machine certificate is a single exact linear identity in all 221 coordinates. Its 97 nonzero signed multipliers (positive for inequalities) do not use either an upper bound on N or the new shortest-pair bound. The collapsed equality encodes all five missing marker families just as in the [short-root sphere price](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31). No exclusion of a genuine 123 is assumed. It covers all native-Hoffman counts J=0..42 and the conservative D=0..12 including the required D=0. L22 is not a native or one-sided box count. In the pinned base it is
~~~
8N − 28294 − (7G014 + 7G020 + G024)/4 − G333 − G335/2 + D + L26/2 + G337/2.
~~~
The capital G variables on this coordinate line are the original shell counts. Every unoriented independent-shore 022 belongs to the L22 stock.

## Whole-graph geometric demand on L+226

Let n0,n1,n2 count genuine 226 fields by the number of negative hats over the positive pair. Then G=n0+n1+n2. Each positive pair determines its unique physical square. As in the [two-program mixed 0/1 exclusion](https://github.com/mxym/math/commit/f8e4d0987ccea4dc80ef9530094a05f6743eb7f9) and [mixed 0/2 exclusion](https://github.com/mxym/math/commit/b03707a317709266fa6b133a7b0aebb94a092cc4), the n0 fields occupy n0/2 disjoint square slots, two swapped fields per slot; these slots have no c1 or c2. There are B=2079−n0/2 remaining slots, including empty ones. The c1/c2 distance assertions below require L+226 and should not be silently applied on a different palette.

Take the graph whose vertices are the c1/c2 fields, with an edge for each pair sharing its complete positive pair at half-distance s=11. By [actual short-axis uniqueness](https://github.com/mxym/math/commit/1e79cdf1e13a1f1e1ab169d50398f2e365fbb601), its edge count is at most L22,ind ≤ L22. Delete one arbitrarily chosen endpoint per edge (take their union, so repetitions reduce the cost). Write h1,h2 for numbers deleted by cap type and h=h1+h2; h≤L22,ind. Every remaining same-positive-pair distance is now at least 14. This is not a lower bound on distances *between* the two different diagonals.

A quartet here is an unordered set of four distinct remaining fields on the same physical square; its only distance restriction is the preceding same-positive-pair condition. If a square has k remaining fields, it gives binom(k,4)≥k−3 quartets, and can supply floor(k/4) disjoint ones. Summing on the B separate slots proves
~~~
# quartets ≥ G − h + n0/2 − 6237 ≥ G − L22 + n0/2 − 6237.
# mutually field-disjoint quartets ≥ ceil((G − L22 + n0/2 − 6237)/4).
~~~
Taking positive parts is always allowed. N≤500 forces G−L22≥7710 and at least 1473+n0/2 quartets (≥369 pairwise field-disjoint); N≤550 gives ≥7172 and 935+n0/2 (≥234 field-disjoint). At N≤636 the first bound always counts at least nine quartets even if n0=0. Field-disjoint need not mean different squares. If no c1 orientation repeats before or after deletion, each diagonal has at most three fields: it cannot carry two c2 together with any c1 by the [mixed-triple theorem](https://github.com/mxym/math/commit/05568bb927cf34af6477074d96fc5013bd477800); otherwise it has at most two c1 and one c2. Thus k≤6 in this conditional case, and the number of **distinct** slots with a quartet is at least ceil((G−L22+n0/2−6237)/3). It is at least 491 or 312, respectively, not an unconditional distinct-square count.

## Two specified classes, without a saturation assumption

Let Q be the sum of two disjoint quartet counts after deletion: (i) four c1 fields, not necessarily all different orientations; (ii) one c1 and three c2. In (ii) the two c2 occupying one diagonal occur opposite the c1: otherwise the mixed-triple theorem would force an s11 pair that survived deletion. The third c2 shares the c1's diagonal. The [actual four-occupancy exclusion](https://github.com/mxym/math/commit/e4cd580194edb49defa26fe3f5d7f577621d024c) is what ensures a square carries at most three c2. This is not a theorem that (i) or (ii) individually exhaust all quartets: the two/two and three/one types can occur in the integer relaxation.

For a slot with a c1 fields and b c2 fields remaining, Q receives binom(a,4)+a[b=3]. This is at least a−3, and also at least a+3b−9: for b≤2 use the first inequality, and for b=3 use the explicit a summand. Therefore, *simultaneously*,
~~~
Q ≥ n1 − h1 − 3B,
Q ≥ n1 + 3n2 − h1 − 3h2 − 9B.
~~~
One may replace the two removal costs by L22,ind and 3L22,ind respectively. In particular when n2=0 all required quartets have type (i). When n2=3B one has Q≥n1−3L22,ind. These are actual type-specific demands at the two occupancy extremes, not hypotheses that either extreme is necessary. The whole L+226 support remains open.

## Reproduction

Run `python3 -IB quartets.py` for the discrete inventories and `python3 -IB price221.py` in the repository layout for the whole-domain original-221 certificate (or give the five original input paths as in the short-root sphere price). Standard library only.
