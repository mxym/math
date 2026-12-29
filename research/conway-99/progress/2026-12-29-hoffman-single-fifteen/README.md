# Fifteen neighbors per singleton pin

Zhang, Yongxian. Under the identical notation and unconditional physical hypotheses of the [sixteen-pin bound](../2026-12-29-hoffman-single-cap/README.md), its bound improves to 15. No new mod-seven rank assumption on the graph is used.

Suppose there are 16 sets. On the 63 coordinates in Omega the centroid sum has entries n_x-16/3 for integral n_x with sum 336. Its squared norm is at least 14 (42 occupancies 5 and 21 occupancies 6 minimize it). Thus for g(z)=(z+6)(z-1), sum g over all ordered pairs is at least (142/9)*16^2+5*14. The total unordered deficit -g away from the diagonal is at most 229/9. This includes negative deficits at z=-7, each equal to -8.

Each z=-7 pair completes to a unique partition triple as before. These triples are pairwise vertex-disjoint: the three inner products of any outside vector against a partition sum to zero, are each at most 1, hence are all at least -2. There are at most five triples or fifteen unordered z=-7 pairs. The total allowed nonnegative deficit away from these pairs is at most 229/9+120. For a single partition and any external vector, the three possible patterns cost at least 12 under -g, by substitution. A single partition would thus require 12*13 > 229/9+120. No partition exists.

Now z is in [-6,1]. The only zero deficits occur at z=-6,1, which are congruent modulo seven. Every other unordered pair costs at least 6; there are at most four such pairs. Remove one endpoint from each exceptional pair, leaving at least twelve vectors. Their Gram matrix reduced modulo seven has diagonal 14=0 and off-diagonal 1, so has rank at least 11 as J-I. But it is an integer matrix of real rank at most nine; its mod-seven rank cannot exceed nine. This contradiction proves the bound.

In particular on the sole four-family support of the second entrance every native 22-set meets at least 414-1-22*15-1=82 distinct others in eight, improving sixty. No entire support is excluded here.

Verify with `python3 -IB verify.py` (standard library).
