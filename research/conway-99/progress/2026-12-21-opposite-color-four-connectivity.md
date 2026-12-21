# Four-vertex connectivity from four opposite-color neighbors

Zhang, Yongxian

**Theorem.** Suppose G is strongly regular with parameters (99,14,1,2). Let H be a nonempty induced subgraph which admits a coloring with two colors, called positive and negative, such that every vertex of H has at least four neighbors of the opposite color in H. Then H is four-vertex-connected. There is no restriction on the sizes of the color classes and no ban on same-color edges.

Every nonzero signed-unit neutral field f in the −4 eigenspace has this property on its support: a site of either sign with δ same-sign neighbors has 4+δ opposite-sign neighbors. Thus the theorem applies, in particular, to all true 018 and 026 fields, including signs with internal edges, at any rank. It does not assert that any of these fields exists.

We use two elementary observations. First, every pair of distinct vertices of G has at most two common neighbors. Accordingly, any chosen four opposite neighbors for each member of a set of distinct vertices give distinct four-sets with pairwise intersections at most two. On at most five ground points there is at most one such four-set, and on six there are at most three: their two-point complements must be disjoint. On seven ground points there are at most seven: their three-point complements have pairwise intersection at most one, and use three different pairs apiece out of 21.

Second, the second adjacency eigenvalue of G is 3, by the parameter identity A²=12I−A+2J. Two nonempty anticomplete induced sets cannot both have adjacency spectral radii greater than 3. Otherwise scale and subtract their nonnegative Perron vectors to make a nonzero vector of sum zero. Its Rayleigh quotient is a weighted average of two numbers greater than 3, impossible.

It is enough to rule out a separating set K of exactly three vertices: H has at least five vertices by its degree requirement, and a smaller separating set can be padded to three while preserving one vertex from each of two components. Suppose such a K exists. By the second observation at least one component C of H−K has spectral radius at most 3. Write p,n for the numbers of positive and negative vertices of C. Both are positive: no vertex can obtain four opposite-color neighbors from K alone. Let B be the p by n zero-one matrix of opposite-color adjacency inside C. The symmetric block matrix with B and its transpose off diagonal is bounded entrywise by the adjacency of C, so ||B||≤3. In particular, if d denotes degree across colors inside C, then
```
                Σ_positive d² ≤ 9n,       Σ_negative d² ≤ 9p .
```

**One positive and two negative roots.** Each negative vertex of C has d≥3 since only one positive lies in K. Each positive vertex has d≥2, and to have d=2 it must meet both negative roots; at most two positives can do so. The displayed inequalities now imply 9p≥9n and 9n≥9p−10. Hence p=n or p=n+1.

If p=n, all negative degrees are 3. The positive degrees average 3, and their squares have sum at most 9p, so all are 3 as well. Every negative thus neighbors the unique positive root, whereas each positive of C sees three of those negatives. This exceeds its common-neighbor bound with that root.

If p=n+1, the positive side must have exactly two vertices of degree 2 and all the rest of degree 3. Indeed a degree 2 saves only five from the baseline square nine and a degree 4 costs seven extra. Summing degrees, the negative side has one site y of degree 4 and all others have degree 3. Every latter site sees the positive root, so each degree-three positive of C must be adjacent to y; otherwise it and this root would share three neighbors. Hence p−2≤4.

Also p≥6: if p≤5, every negative chooses four neighbors on at most p+1≤6 positive sites, so n≤3 by the four-set bound. Then every positive chooses four neighbors on at most n+2≤5 negative sites, so p≤1, leaving too few positive sites even for one negative. Thus p=6 and n=5. Now y's four neighbors are exactly the four degree-three positives. Give y weight 3 and the other four negatives weight 2, forming a vector z. The entries of Bz are 7 at the four degree-three positives and 4 at the two others. Consequently
```
         ||Bz||² = 4·49 + 2·16 = 228 > 225 = 9||z||²,
```
contradicting ||B||≤3.

**Three negative roots.** Every negative vertex of C has at least four positive neighbors inside C. Hence 9p≥16n. The number of opposite-color edges inside C is at most 3√(pn)≤9p/4, by ||B||≤3. The positive vertices therefore send at least 7p/4 edges to K. They send at most p+6: a positive vertex meeting k roots contributes at most 1+binom(k,2), and the three pairs of roots have at most six common-neighbor slots in total. Thus p≤8 and n≤4. We also have p≥4 since C contains a negative vertex. If n≤3, the p positive vertices choose four neighbors on at most n+3≤6 negative sites, giving p≤3, impossible. If n=4, we get p≥ceil(64/9)=8, while their four-sets lie on seven negative sites and hence p≤7. This is the last contradiction. Color reversal covers the other sign choices for K.

## Nontrivial edge cuts

In the same two-colored H, every edge cut whose two sides have at least three vertices has at least seven edges. If all degrees of H are even, it has at least eight. This latter case includes every signed-unit neutral −4 field, whether its shores are independent or not.

Suppose the two sides U,V have sizes m,n and the cut has τ≤6 edges. In either side let k≤l be the two color counts and e its internal opposite-color edge count. Summing the four required opposite neighbors over this side gives e≥2(k+l)−3. We cannot have k=0, and k=1,l≥2 gives e≤l<2l−1. Count pairs of the k vertices over the l opposite vertices. Their internal opposite-color degrees d give
```
       k(k−1) ≥ Σ binom(d,2) ≥ 3e−6l ≥ 6k−9 .
```
Here pairs have at most two common neighbors, and binom(d,2)≥3d−6 for every nonnegative integer d. This fails for k=2,3,4,5. Thus m,n≥12.

The zero-sum vector x=n·1_U−m·1_V has squared norm mn(m+n). Since every H-degree is at least four,
```
 xᵀ A x = Σ_{i∈H} deg_H(i) x_i² − τ(m+n)²
        ≥ 4||x||² − τ(m+n)² .
```
Its Rayleigh quotient is at most 3, hence τ≥mn/(m+n)≥6. Equality requires m=n=12 and every H-degree equal to four. The vector must attain the upper zero-sum Rayleigh bound, so it is a +3 eigenvector of A. But at a vertex of U the signed neighbor contribution divided by 12 is 4−2 deg_V(i), which cannot equal 3. This proves τ≥7. If the H-degrees are even then τ is even by the degree sum on U, giving τ≥8.
