# A positive nonedge admits at most 27 mutually distance-19-or-farther 230 fields

Zhang, Yongxian

**Rank 38; no palette assumption for the local cap.** On a fixed physical nonedge, at most 27 distinct genuine charge-two norm-30 fields can be positive at both ends and have all pairwise half squared distances at least 19. On an edge the corresponding cap is 4. Consequently any maximal matching of pairs of genuine 230s which share **two or more positive vertices** and have half squared distance at most **18** leaves at most 19,173 fields unmatched. This is a matching of actual fields, not a count of distinct 036 axes.

Let r(v,w)=30−v·w. For a family of 28 fields positive on a fixed nonedge, let Y be their sum, and give each pair excess cost r−19, assumed nonnegative. The [integer two-root centroid and normalized finite Gram](../2026-12-29-230-two-positive-short-pairs/README.md) give
~~~
Y² = 11m² + 19m − 2 total_cost,  m=28,
Y² ≥ 2m² + min_{0≤c≤2m} (C₂(c)+C₂₄(16m−2c)+C₇₁(8m+c)).
~~~
Here C_n(t) is the balanced integer minimum for n squares of sum t, and c counts the two common caps with multiplicity. The two caps are nonpositive in all the fields, so c is integral and in the stated interval. This gives total_cost ≤110. Larger families contain a 28-member subset.

For the opposite inequality use the [rank-38 square-determinant six-dimensional quadratic space over F7](../2026-12-21-rank38-016-root-budget/README.md). Each centered field gives a norm-one vector, with inner product 1−r mod 7. Different fields need not give different finite vectors. At cost zero their product is 3. Let a “block” mean a clique of **actual** zero-cost pairs. Its Gram matrix is −2I+3J. Six are impossible because their determinant is 6 mod 7, nonsquare. Four and five have nonsingular Gram. In a square-determinant six-space any two ordered four- or five-cliques of that fixed Gram type are isometric: the displayed Gram gives the isometry on the span; orthogonal complements have the same dimension and determinant class and are isometric (classification of nonsingular quadratic forms over an odd finite field). We may therefore use one literal representative for each, in the standard sum-of-six-squares model. This step does not assert transitivity on three-cliques or that repeated finite images are impossible.

Repeatedly remove any maximum actual zero-cost clique. Write the resulting block sizes in nonincreasing order. Between any earlier k-block and later j-block every later vertex must pay at least 1 (otherwise it extends the earlier clique). More generally, any t vertices within a later clique block must have nonzero costs to at least t earlier vertices in total: otherwise those t vertices together with the unhit earlier vertices form a clique larger than k when that block was chosen. In particular, later vertices paying just one cost unit to the earlier block must have distinct exceptional positions.

The following rows are **lower bounds** for total cross costs to a later j-block, with j=1,…,k:
~~~
k=1,2,3: j
k=4: 1,2,4,6
k=5: 1,3,5,7,9.
~~~
Indeed, a cost-one later vertex must come from the actual finite vectors for which the sum of least residues (3−product) mod 7 against the anchor is 1. For k=4 there are 32. There are 96 triples of these with pairwise product 3, but each triple has only two distinct exceptional positions, forbidden by the preceding clique condition. Thus at most two columns can pay one. For k=5 there are five such vectors; different ones have mutual product 5, and repeated images have product 1, so at most one can lie in a later block. A finite lower bound zero at an individual position is **not** used to assert that its actual cost must be zero.

Two refinements apply to disjoint subsets of the costs:
1. Let h be the number of five-blocks and s the number of singleton blocks (all after the five-blocks). For each five-block i let u_i count the singleton vertices paying exactly one to that block, and set u=max u_i. Over the block–singleton fees above there are at least h(s−u) extra units. Among the u cheap singletons for a maximizing block, each pair has cost at least 2 (least cost residue 2 for equal images, 5 for different images). Singleton pairs already paid one in the block table, so at least binom(u,2) additional units remain. If h=0 use the trivial gain 0. The safe extra is min over u=0,…,s of these two extra amounts summed.
2. Among the h five-blocks, put an edge exactly when their cross cost is 9. A second such block relative to a fixed one uses one vector of cost 1 and four of cost 2; all entries are in their least residues. There are 30 available vectors (5+25). Their exclusive five-subsets at this cost and with internal product 3 give 35 possibilities. Any two of the 35, even the same subset repeated, have summed least-residue cross cost at least 10. Thus the cost-nine graph is triangle-free. At least binom(h,2)−floor(h²/4) extra units are paid among five-block pairs by Mantel's theorem. These are not the fees charged in step 1.

There are just 540 partitions of 28 into parts of size at most five. The minimum of the block fees and both extras is **111**, contradicting 110. Before the second extra only two partitions survive: (5,5,5,4,4,2,2,1) and (5,5,5,5,4,2,1,1). The small verifier recomputes all the finite populations, actual lower bounds, and all partitions from integers.

For an edge the same cited centroid gives Y²≥3m²+2C₁₂(8m)+C₇₂(7m); m=5 already exceeds 11m²+19m. Remove both endpoints of any maximal matching for the stated relation. No two retained fields sharing a positive pair have r≤18. Each field has six unordered positive pairs, so the number U retained satisfies 6U≤27·4158+4·693; i.e. U≤19173. This count does not multiply separate matchings or assume fixed finite-image occupancy.

Run `python3 -IB geometry.py` for the self-contained standard-library local proof. The only external structural hypotheses are the already proved field Gram normalization, the six-space determinant, the physical caps, and the 230 positive-shore matching used by the two-root centroid.
