# An all-field neutral/charged contact identity, and 18-source sums at a real 337 square

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2) and D=3I−A. For an integral field of charge q use Ab=−4b−2q·1, sum b=−11q. "Unit" means all entries lie in {−1,0,1}; field inventories below refer to genuine fields, not just native residue classes.

## A physical contact equality with an exact nonnegative remainder

Let f be any neutral unit field, with equal shores of size s and support S. For v in S write d(v) for its degree in its own shore. Its opposite-shore degree is 4+d(v), proving in particular that the two same-shore edge counts agree; call each e and put w=sum over S of binom(d(v),2). For v outside S let h(v) be its number of neighbors on either shore (these numbers coincide). Let b be any unit field, with m positive sites P and n negative sites N. It may meet S on either sign. In the integer sense C(t,2)=t(t−1)/2, also for negative t, the following is an equality:
~~~
5e + w + sum_{S intersect N}(3+d(v)) − sum_{S intersect P}(2+d(v))
       + sum_{v outside S} C(h(v)−1−b(v),2)
    = s² − (19−2q)s + 99 + 2m − n.                         (1)
~~~
It has no rank, missing-marker or common-root hypothesis. The last sum is nonnegative, not an unknown signed correlation.

For either one shore X set t=A1_X. Then sum t=14s, sum t²=12s−2e+2s² by A²=12I−A+2J, and b·t=−4 sum_X b−2qs. Expanding the sum of C(t−1−b,2) at all 99 vertices therefore gives s²−(15−2q)s+99−e+2m−n+4 sum_X b. Average the two shore choices. On S the two arguments before the binomial are d−1−b and d+3−b, whose mean binomial is C(d−b+1,2)+2. Here C(d+1,2)=C(d,2)+d; replacing b=0 by b=−1 increases that expression by d+1, and b=+1 decreases it by d. Use sum_S d=4e and move terms to obtain (1).

For a genuine 018 take s=9 and e=w=0 (the [rank-free independent-shore theorem](../2026-12-25-all-rank-018-slot-and-support/)). For a genuine 337 take (q,m,n)=(3,2,35). If I_− and I_+ count intersections of the *full 018 support* with the respective signs of the 337, then **3 I_−−2 I_+≤32**. Thus I_−≤10,11,12 for I_+=0,1,2. In the special position with the two 337 positive roots at zero on the 018 and both common negative hats on its negative shore, their signed dot product cannot be −7: that would require all nine 018 positives and just the two 018 negatives in N, an eleven-point support intersection. A dot product of −6 in this position must put exactly eight 018 positives and two 018 negatives in N, not nine and three. These are necessary contact conditions, not realizations.

## An 18-sum cannot be Fano or ordinary 016

Fix the same nonadjacent positive pair P for any genuine good 337s b_i: both of their common neighbors H are always negative. No 026 is sufficient but not necessary for goodness. The two hats are nonadjacent (an adjacent pair has only one common neighbor). Take arbitrary *integer* coefficients k_i of sum 18, without requiring positivity or distinct fields. Set
~~~
r_ij=37−b_i·b_j,       W= sum_{i<j} k_i k_j r_ij − 19·C(18,2),
V=sum k_i b_i − 8D1_P − D1_H + 4·1.
~~~
For 18 coefficients all equal to one, W is simply sum(r_ij−19) over the 153 pairs. The intercept above must not be multiplied by a weighted count of distinct indices. The old [extreme-18 physical-sum proof](../2026-12-25-rank38-w44-long18-physical-shadow/) identifies this sum. Directly, D_P²=D_H²=50, D_P·D_H=−20, each b_i·D_P=26 and b_i·D_H=−2. Therefore V is integral and neutral, V(P)=0, V(H)=−1 and V²=104−2W. None of this requires long exchanges.

A nonzero neutral integer field has norm at least 14. Through norm 24 it is signed-unit: translating a site of magnitude at least two against the sign with its station vector would give a charge-one absolute field of cost at most 24+23−28=19, below 21. Norm 14 is genuine Fano with cross-incidence the complement of the plane of order two: two sites on either one shore have two common opposite neighbors. Norm 16 has the [universal bipartite C8-deficiency 016 deck](../../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md); every two vertices on one shore have one or two common opposite neighbors. Either case is impossible: the two negative vertices H already have exactly their two zero common neighbors P. Also V is not zero. Hence **W≤43 for *every* such integer combination**. In particular the whole W=44 boundary is empty, not merely unique on each square. This improves the former extreme-sum result even when no rank or absence is assumed. It does not bound the total number of 337s on a positive pair by 18.

At W=43 the residual is a genuine oriented 018. The neighborhoods of H in its positive shore are disjoint four-sets. For a fixed member of its negative shore at most one such partner exists: two partners avoiding the same four neighbors would have four-subsets of the remaining five positive sites, intersecting in at least three. The pairs H form a matching of size at most four. Each H reconstructs P as its two common neighbors, so both orientations of one true 018 axis yield at most eight different P. In particular, of 4,158 unordered physical nonedges, **at most 8N018** can have any W=43 combination, when N018 counts true axes up to sign. If N018≤128, at least **3,134** nonedges have W≤42 for every such combination. Multiple combinations at one P are not counted separately. This is not an occupancy or whole-branch exclusion.

Likewise W=42,41,40 force genuine neutral 020,022,024. For a fixed negative vertex of a shore of size s=10,11,12 the chosen four opposite neighbors of a disjoint partner live on at most s−4 points, and two choices share at most two points by codegree (even with extra same-shore edges). In six sites complement pairs must be disjoint, hence at most three choices; in seven, complement triples meet in at most one site, hence at most seven; in eight, every triple occurs at most once in the four-sets, hence at most fourteen. Four-subsets selected from larger true neighbor sets cannot coincide for different partners. Counting unordered pairs on one shore, and allowing both signs, thus gives at most 30,76,168 different positive pairs per unoriented 020,022,024 respectively. For example at most 8N018+30N020 roots can support W≥42; no bound on the number of possible sums within one root is inferred.

## One physical nineteen-source type removed

For nineteen distinct genuine 337s with a common P there is a [rank-38 all-palette classification](../2026-12-26-rank38-nineteen-sole-short-axis/) when only one exchange is short (≤18), and the nineteen are then all good. For the radius-ten row with long transversals W=40 and W'=43, the full actual excess L=sum(r_ij−19) equals 36 (residue total was 50). Write Y=sum_{i=1}^{19} b_i −8D_P−D_H+4·1, so Y²=113−2L=41 by the same scalar computation. Erasing the endpoint b which leaves W'=43 gives f=Y−b, a true 018 with f(P)=0 and f(H)=−1. Then 2 f·b=41−18−37=−14, contradicting (1). Thus this whole physical (40,43) alternative is empty. The rank-38 sole radius-ten row now admits only long-transversal scores (38,41) or (42,42); neither is asserted realized. The (44,44) row was already impossible for a one-switch nineteen-set. The radius-12 and original-native radius-14 alternatives are not excluded by this argument. The 18- and 19-field formulas must use their different intercepts.

Run `python3 -I -B verify.py` for the exact coefficient, universal-deck, and root-price checks. The contact identity and cutoff proofs above do not rely on numerical optimization.
