# Excluding nine strong contacts in a family of 32 Fano axes

Zhang, Yongxian

In a putative Conway graph of station rank 38, suppose there are 32 genuine Fano axes. Write strong, blue and red for absolute inner products four, two and one. We show the number h of strong pairs is at least **ten**. The [previous lower bound](../2027-01-01-fano-32-at-least-nine-four-contacts/) leaves h=9 as the case to exclude here. This is not a claim of nonexistence at F=32.

Write H for the graph on the axes with the strong pairs as edges. Its auxiliary graph L has the edges of H as vertices. Two are joined when their four endpoints are distinct and all four cross contacts are blue. Weak means red or blue. A common neighborhood below always means common **blue** neighbors of the two specified axes.

## A four-clique of L cannot extend

If L contains a four-clique, protect its eight endpoints. For each of the other five strong pairs discard one unprotected endpoint and, if necessary, trim to 27 axes. The protected four pairs would admit 19 further axes weak to the eight and to each other. This fails already in the six-dimensional square-discriminant space over F7.

Use [the auxiliary-graph parametrization](../2027-01-01-strong-pair-blue-clique/): fix the first pair as e,4e′ with e·e′=1 in a hyperbolic plane. All other weak-to-both candidates are te+ue′+v with u=1,2 after a sign choice, 4t=±1,±2, and v·v=−2tu in the form diag(1,1,1,3). There are 2,800 such points; 700 are blue to both. Enumerate the next strong pair among those 700 by fixing its first point in each norm layer and taking the ten total partner classes by layer, dot product and dependence scalar. This is justified by Witt extension, also for degenerate spans. Subsequent pairs can be ordered by their smaller index. Intersect the full 2,800-point domain with the weak neighborhoods of every newly protected point. The 49,582 four-pair records all fail to admit a 19-clique in the resulting weak graph. The test uses exact branching: greedily partition candidates into independent color classes, branch in reverse order, and prune a prefix only if it has too few classes or too few vertices. Thus L is K4-free under h=9.

## Reduction to nine disjoint edges

By [the deletion bounds](../2027-01-01-fano-32-strong-deletions/) no vertex of H has degree above two. If a vertex has degree two, delete it. The remaining n=31 axes have g=7 strong pairs. The original blue-degree sum is 565+D−6h with D the [sum of squared deficits](../2027-01-01-fano-32-two-high-layers/), odd and at least 78+h. The deleted vertex has at most 19 blue neighbors. Thus the new sum B is at least 560. In fact B≥562: this is immediate for D≥89; if D=87 the integral field calculation in the deletion proof gives support deficit at least three on this vertex, hence blue degree at most sixteen.

For each remaining strong pair f let c_f be the common-neighborhood size in the 31 and r_f the number of strong edges inside that neighborhood. The latter equals its degree in the induced auxiliary graph. Then c_f≤9+r_f: otherwise remove one endpoint of each of those internal strong edges and protect ten mutually weak common neighbors and the two original endpoints. Discard an unprotected endpoint of every other strong edge not already destroyed. At most six deletions in total suffice, and we may trim further to 25. The resulting family has only the anchor pair strong, minimum blue degree at least 24−13−1=10 and blue-degree sum at least 330 by the physical selected-family bound. This is the forbidden strong prefix in the previous lower bound.

Let β(B,n) denote the minimum of Σ binom(b_i,2) at total degree B, attained by equalizing integers. The [common-neighbor count](../2027-01-01-fano-32-strong-deletions/) over weak anchor pairs after deleting internal strong edges gives a retained total of at least

    β(B,31) − Σ_f [binom(c_f+1,2)−r_f].

The cost per pair is at most p(r_f), where p(r)=binom(10+r,2)−r. On 0≤r≤6, p(r)≤45+23r/2. The K4-free auxiliary graph on seven vertices has at most 16 edges by Turán. The cost is at most 7·45+23·16=683. But

    β(562,31)−683 = 4132 > 9·458.

Protect two weak anchors and ten retained mutually weak common neighbors. Delete at most seven unprotected endpoints and trim to 24. Their minimum blue degree is at least 23−13=10 and their total at least 298 by the physical selected-family bound. The previous lower bound proves that **no such 24-set extends to the same 32 axes**, without restricting which of the eight exterior axes have strong contacts. Hence a degree-two vertex is impossible. H must be a nine-edge matching, with 14 isolated vertices I.

## Finding ten common neighbors with no strong pair

For a pair x,y in the full 32 let m(x,y) count their common neighbors after keeping only one endpoint of each internal matching edge. Thus m is exactly the maximum number of mutually weak common neighbors. Suppose all m≤9. For a strong pair f use c_f,r_f for the full family. Again c_f≤9+r_f. Let b_i denote blue degree, b=Σ_{i in I} b_i. The following two tests must both hold:

    β(b,14)+β(511+D−b,18) ≤ 9·487 + Σ_f p(r_f),
    β(b,32) ≤ 9·91 + Σ_f binom(9−r_f,2).

For the first, sum m over weak anchor pairs. Omission of a strong anchor f loses c_f, and f is internal in exactly binom(c_f,2)−r_f weak common neighborhoods. The second test counts only pairs in I. Before subtracting internal edges the sum is Σ_i binom(|N_blue(i)∩I|,2); the degrees into I sum to b. Pair f already has 2r_f matched vertices in its common neighborhood, leaving at most c_f−2r_f≤9−r_f from I.

By the physical formulas 18≤b_i≤25 on I and 17≤b_i≤22 on matched vertices. In particular 252≤b≤350, and the 18 matched vertices contribute at least 306. If D=87 the integral field v of the deletion proof has Σv(v−1)=2, so its sum on any subset is at least −1. On the support of a matched axis i this sum is −14+4s_i where s_i is the support deficit. Thus s_i≥4, b_i≤18, and b≥598−18·18=274.

Enumerate the nondecreasing nine auxiliary degrees in 0,…,8. Their sum is even and at most 54. For each degree d, the sum of the smallest d degrees is at most 2 floor(d²/4)+d(9−d): the neighborhood of that vertex is triangle-free. For every k the sum of the largest k degrees is at most twice floor(k²/3) plus Σ min(r_i,k) over the remaining vertices, by Turán and the cut capacity. With a universal vertex the remaining eight vertices form a triangle-free graph; its maximum plus minimum degree is at most eight by taking an edge at a maximum-degree vertex, so the original second largest plus smallest degree is at most ten.

Together with the two tests these elementary conditions leave only

    D=89,   b=252,   r=(4,4,4,4,4,7,7,7,7).

The verifier uses 91 for every D≥91, a relaxation. In the remaining case the first test is equality: 2,142+3,192=4,383+951. In particular the isolated vertices all have blue degree 18, and the matched vertices have degrees 19 or 20.

Fix x in I. At least five of its blue neighbors are matched. Therefore the sum of raw common-neighbor counts over y distinct from x is Σ_{a blue to x}(b_a−1)≥18·17+5=311. At most 31·9=279 remain after deleting internal edges. Each matching edge in the blue neighborhood of x can pay for only c_f−1≤15 deletions. Thus x sees both endpoints of at least three matching edges. Summing over all 14 isolates requires at least 42 such incidences, whereas Σ_f(c_f−2r_f)≤5·5+4·2=33. This contradiction proves that some pair has ten mutually weak common neighbors.

## Matching extension test

Protect such a pair and ten mutually weak common neighbors. If the pair is strong, delete one endpoint of each of the other eight matching edges without touching the protected set. There remain 24 axes with just the anchor pair strong. If the pair is weak, delete one endpoint of each of the nine matching edges in the same way. There remain 23 weak axes. Minimum blue degree is at least nine in either case by red degree at most thirteen. The selected-family blue-degree sums are at least 294 and 264 respectively, by the spectral calculation of [the eight-contact bound](../2027-01-01-f32-at-least-eight/).

Use the same two-anchor enumeration as in the previous lower bound: fix two representatives in a layer containing at least five of the ten common blue neighbors, extend to five there and then to ten over both layers, and complete the selected size respecting all weak contacts and the blue-degree conditions. For each complete selection test all 6,300 possible additional points with nonzero anchor products, using one representative per sign, u=1,2,4 and t nonzero. They need not be weak to both anchors when the anchors are weak. Each exterior axis must be strong to **exactly one** selected point and weak to all other selected points; if the selected anchors are strong they cannot accept any new strong contact. This follows from how we removed exactly one endpoint per deleted matching edge. With Z and O the masks of candidates having zero and one strong hits respectively so far, on adding a selected point with weak and strong masks W and S replace

    O by (O ∩ W) ∪ (Z ∩ S),     Z by Z ∩ W,

using the old masks on the right. A zero inner product never qualifies. All deleted axes require distinct representatives. The verifier rejects the claimed exclusion if even one prefix has as many remaining candidates as it needs; it does not infer that a sufficiently large pool is a construction.


The strong-anchor, weak-blue-anchor and weak-red-anchor searches use respectively 31,208,094, 10,246,438 and 25,397,040 ten-common-neighbor records. They yield respectively 0, 36,822,048 and 34,128 complete prefix records (not claimed inequivalent). In both weak domains even a single exterior point with the prescribed one strong hit fails. An alternative check changes the representatives of the exterior sign classes, reverses the order of the updates, and on a deterministic sample directly scans all 6,300 points. No domain contains an extension. Thus h=9 is impossible.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. Optionally set NATIVE=1 for compiler tuning. The auxiliary enumeration and all three extension runs start from scratch; the final two counting inequalities use only integer arithmetic. In `extension.cpp` the historical counter named leaves24 also counts 23-point prefixes. No claim is made about the existence of a family with ten strong pairs.

