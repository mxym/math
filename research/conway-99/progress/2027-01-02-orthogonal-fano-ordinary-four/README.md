# A fixed ordinary axis has at most four mutually orthogonal two-pin Fano partners

Zhang, Yongxian

Work in any hypothetical SRG(99,14,1,2). Fix a genuine ordinary norm-16 axis d. Consider genuine Fano axes f perpendicular to d whose supports meet that of d in exactly two sites (the A₂ sources). **Any mutually orthogonal subfamily of these partners has size at most four.** This bounds the whole fiber if the Fanos are mutually orthogonal, in particular at station rank 42. It is not a bound of four on all partners at station rank 38 or 40.

For the rank-42 corollary, the [mod-seven Gram rank bound](../2027-01-02-rank42-ordinary-heavy-bank/) is two. For two distinct partners with product a, the Gram determinant of d and those two partners reduces to −2a² modulo seven, since d has square 16, the others have square 14 and both are perpendicular to d. Thus seven divides a. The [physical Fano pairing table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) gives |a| in {0,1,2,4}, so a=0.

Suppose there are five. Orient each f positive on both pins: one lies on each ordinary shore, by the [two-pin theorem](../2027-01-02-mixed-perpendicular-two-pin-traces/). If S is the sixteen-site ordinary support, H its eight highs, L its 64 lows, B its eleven blinds, each axis has signed sums on (S,H,L,B) equal to (2,−b,2b−8,6−b) for some b in {2,3,4}. Indeed its negative shore has 3+t ordinary highs and t ordinary blinds with t=0 or 1, and its positive shore outside the two pins has a highs, 2−2a lows and 3+a blinds, a=0 or 1. The formula follows with b=3+t−a. These formulas follow from actual physical incidences; no bound on the station rank is used.

Let G be the sum of the five oriented Fanos, and let b now be the sum of their individual values. Mutual orthogonality gives G²=70, and AG=−4G. On the four groups the coordinate sums are respectively 10,−b,2b−40,30−b. For n integer coordinates of fixed sum s, the minimum squared norm Q(n,s) is attained by the balanced distribution (the two integers bracketing s/n). For b=10,…,20 the four-group minimum is respectively

    82,80,78,76,74,72,70,70,70,70,72.

Thus b=16,…,19 and equality holds in every group. G is 0 or 1 on S, −2 or −3 on H, nonpositive on L, and 1 or 2 on B. On each ordinary shore exactly five pins are covered: the five marks of that sign are all distinct. At an uncovered ordinary site x, the four ordinary neighbors have values at most one, its two high neighbors at most −2, and its eight low neighbors at most zero. There are no blind neighbors. Since (AG)(x)=0, all its four ordinary neighbors must be covered. The six uncovered ordinary sites are therefore an independent set, three from either shore. This is impossible: the three on one shore each have four neighbors on the other shore, their pairwise intersections are at most two, and hence their union has at least six of its eight sites.

More generally, for any k of these same-source partners (not assumed mutually orthogonal), write J for their total signed pairwise inner product after this physical orientation. Then 14k+2J is at least the minimum over integers 2k≤b≤4k of Q(16,2k)+Q(8,−b)+Q(64,2b−8k)+Q(11,6k−b). In particular six partners require J≥7. The five-partner equality obstruction above also gives J≥1 for any five: J≤0 would give a norm at most 70 and force the same impossible equality. These are signed sums, not counts of pairs.

The numbers and equality cases are reproduced by `python3 -IB verify.py`; the proof does not depend on enumerating local graphs.
