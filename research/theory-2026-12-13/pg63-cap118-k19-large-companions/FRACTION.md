# A punctured sum-ray test

Author: Zhang, Yongxian.

This is a local test in either fixed Hill chart (coordinates and bank orientation in GEOMETRY.md at mxym/math 439091f0e39dec87f5ff8bc831d27db9673be92f). Start with the 20 directions D and affine 36-set A in V = F₃⁵. Omit **one** direction q from D; the other nineteen alone are actual on the cut. Assume a 118-point cap in these coordinates whose banks along e,f are subsets of A with total deletion count b≤19 and whose remaining banks C,Z along e+f,e−f both have at most 24 members. Therefore |C|+|Z|=27+b and each has size at least b+3. No bound on individual deletion counts is needed here.

Project from (0,e−f) as in the intact test: 0 is not in Z by the 36 disjoint diagonal edges. Keep X=Z minus Ω, where Ω is still the full set of forty signed directions, and Y=C minus (−A). In particular neither sign of q counts toward X; Gamma's two centers, if present, do. With R,S the row and column deletions, let

    λᵢ=[i∈R]+[i∈S]−[−Aᵢ∈C],
    δⱼ=1+[kⱼ=q]−|Z∩{±kⱼ}|.

These are the nonnegative deficits from two lifts over each Hill point. In particular both signs of q may be taken. The same identities apply:

    |X|+|Y|=6+Σλ+Σδ,      |Y|=|C|−b+Σλ≥3+Σλ.

At each prefix of Y, every y=Aᵢ+Aⱼ forces λᵢ+λⱼ≥1 and every y+Aᵢ=±kⱼ forces λᵢ+δⱼ≥1. Indeed each secant in the quotient lifts to a plane, with at most four cap points including the chosen y. Two affine edges in opposite directions require [i∈R]+[j∈S]≥1 and [j∈R]+[i∈S]≥1: the two possible sums from the leading banks must both be prevented. Any m directed matching edges between affine rows and affine columns give m≤b≤19.

**Bad endpoints.** Mark i if −Aᵢ cannot be selected in C because (a) for some selected y, y+Aᵢ is a true signed cut direction (a line between C points would meet the cut in an actual point), or (b) for distinct selected y,y′, y+y′=Aᵢ (the C triple y,y′,−Aᵢ would sum to zero). Y excludes −Aᵢ so these points are distinct. Any affine edge whose two ends are marked can be given weight 2: the two opposite row-column inequalities add to λᵢ+λⱼ≥2. All other directed edges have weight 1; this does not count combinations of both directions twice against a single copy of the deficits. In a bipartite matching each label appears at most twice, once per side. Thus the weight w of an affine-only matching is at most 2Σλ and the weight W of a matching on the full 56 by 56 board is at most 2(Σλ+Σδ). Under |X|≤6 one needs

    |Y| ≥ max(3+ceil(w/2),ceil(W/2)),    |Y|≤24.

**Coverage of Y.** The local programs exclude |X|≤6. When no Y pair differs along any of the twenty directions and |Y|≤23 the intact Y calculation cited above applies verbatim: it used m≤19 and these same bounds without extra weights, and no further constraints on C,Z. In particular it did not require y+Aᵢ to avoid q. The total cap size, number of omitted directions and deletion counts are not additional tests there. For |Y|=24 in the same direction-free case y24.cpp fixes target 24, keeps the unweighted overflow thresholds m≤19 and W≤48, and otherwise uses the same search over compatible first pairs and triples.

When a Y pair differs along a model direction, that direction must be the unique puncture q. Choose a solution with least possible ordered pair of that kind among equivalent placements (labels ordered as in the intact search); take its least such pair first. Affine chart symmetries act on y by y↦Ly+2t, carrying q to its image as well. Every other pair along q must have transformed rank at least the first pair's rank. Other pairs are unconstrained by rank, but must avoid the nineteen actual directions. The other labels are drawn from the **entire** sorted list except those two. Among solutions minimizing the pair, further minimize the first remaining label under the pair stabilizer, meaning transformations preserving the pair as a set. Hence no other selected remaining label admits a smaller image under that stabilizer. The program ygap.cpp checks these necessary conditions, affine zero triples, and the weighted matching bounds. It counts occurrences to avoid removing a repeated affine-axis edge arising from two opposite evaluations at q. Each retained matching is checked against the current graph. The prefix lower bound remains a valid constraint on all extensions, whether or not a later chosen matching has larger weight. Both programs abort on OPEN or cutoff.
