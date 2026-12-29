# Four matching edges cannot realize the punctured four-cube of Hoffman sets

Zhang, Yongxian

**Theorem (all ranks).** In an SRG(99,14,1,2) fix eight vertices inducing four disjoint edges. Order each edge's endpoints 0 and 1. There cannot be fourteen 22-cocliques H_s indexed by the binary strings of length four other than 0000 and 1111 with both properties:

1. H_s contains precisely endpoint s_i of each of the four edges.
2. For distinct s,t, their intersection has size one at Hamming distance three and size eight at every other distance.

There is no finite-rank, lattice-class or marker assumption. The theorem concerns these **joint** hypotheses; it does not rule out fourteen arbitrary Hoffman sets, nor does it require an automorphism permuting the edges. The proof uses the other **91 physical vertices**, not just positive semidefiniteness of the fourteen vectors.

## Projection and the complete domain

Write A for adjacency, J for the all-ones matrix. Then A²=12I−A+2J. Each size-22 independent set H has exactly four neighbors in H at every outside vertex. Indeed its 308 edges to the outside give average four; its 231 internal pairs have two common neighbors each, giving precisely the second factorial moment of the constant four on 77 vertices. Put h_H=1_H−2·1/9 and u_v=(3I−A)e_v+1/9. In their real inner product scaled by 9/7 the h Gram has diagonal 22, off diagonal −5 or 4 for one/eight intersections. The u Gram has diagonal 28 and off diagonal 1−9A_uv, and their mutual entries are 9·1_H(v)−2. These follow from the two identities just stated.

Use the ordering of signs given in the checker. The first eleven h's are independent and their rational projection reproduces every entry of the fourteen-by-fourteen Gram. For any further vertex try all 2^11 incidence bits b on that basis. Its three remaining bits are forced by projection. Keep only integral bits and projection norm e≤28. A mark can have multiplicity at most 99 and, when e>1, at most floor(27/(e−1)): the sum of m such vectors has squared norm at most 27m+m² and projected squared norm m²e. There are 440 marks at this step.

Each of the 24 singleton intersections is already occupied by a pin. Delete marks containing any of these pairs from the remaining 91 vertices. For each remaining mark try all 256 graphs from the new vertex to the eight pins; a common coclique forbids adjacency. Project now onto the eleven-set-plus-eight-pin span. Require each dependent row to agree with its reconstructed product and squared residual norm nonnegative. Exactly **367** refined types occur, from **49** different set marks. For two refined types a potential edge must have disjoint set marks and satisfy
~~~
(−8−g_ij)² ≤ (28−g_ii)(28−g_jj),
~~~
where g is their joint projection Gram. This leaves 102,221 ordered type pairs, including tests for distinct vertices of the same type.

Let n_m denote the 91 point populations of the 49 unrefined marks. Total count and the eleven basis singleton/pair counts have coefficient rank 40. Also when three Hoffman sets meet pairwise in 8, their triple intersection t is 3 or 4. This is the previously proved all-rank [three-eights theorem](../../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md), not an assumption that an integer incidence matrix exists. Impose each of these [3,4] intervals after deducting the known pins. Rational row reduction leaves nine free counts; substitute them into every integral bound, propagate lower and upper box bounds, and branch on a free coordinate over its whole remaining integer interval. Only fully integral original n_m are retained. Exactly six populations result. The six rows in populations.tsv are checked against the regenerated set, not assumed.

## Physical triangles and two-walk certificates

Fix one population. Treat the eight pins as singleton groups and use one separate group for each nonempty remaining mark. Allow an edge for two groups only if some refinements permit it (two pins must really be adjacent). Variables count ordered-by-label **unordered physical triangles** on the resulting list of group triples; repeated groups need the corresponding actual multiplicity. With two pins the same refined third vertex must be adjacent to both. We impose the following necessary equations per group, counting repeated positions:
* its number of triangle incidences is seven times its size;
* for each of the eleven basis sets, the count of its two tips which belong to that set is 0 or 4 times its size according to whether the group is inside or outside;
* each actual pin edge occurs in exactly one triangle.

Where used, total triangle occurrences of a pair of groups are bounded by their possible edge count since each edge has a unique triangle. For two different groups of sizes s,t a candidate e-edge count must obey t·binom(q,2)+r q≤2·binom(s,2), where e=tq+r and 0≤r<t, by the common-neighbor upper bound two. Apply in both orders. For a repeated group use binom(s,2). Four of the six populations already fail these triangle budgets (in two cases even the simpler version without the edge-count upper rows).

The two remaining populations need integer two-walk inequalities. For any integral v constant by group, write y=Av and m=sum(v). At every vertex take any integer k (also chosen constant on its group). Since (y−k)(y−k−1)≥0 and A²=12I−A+2J,
~~~
Σ(2k+1+v)y ≤ 2m²+Σ[k(k+1)+12v²].
~~~
The left side is linear in the triangle counts: for each of the six ordered vertex pairs of one triangle use (2k_i+1+v_i)v_j. There is neither an assumption of uniform neighborhoods within any group nor a choice of representative physical graph.

For each population the proof provides an integer vector of multipliers; all upper-row multipliers are nonnegative. If c_T is the combined coefficient of a triangle type and R the combined right side, the actual 231 triangles would require 231 min_T c_T≤R. The **strict integer deficits** on the four simple tables are 1,173, 2,019, 1,083 and 2,222; on the two 907-column tables with two-walk inequalities they are 2,574,641 and 3,148,330. Every table is thereby excluded.

**Reproduce:** run `python3 -IBu verify.py` here. Python standard library only; the starting objects are the fourteen cube signs. It regenerates station and triangle types, all six integer populations and every indicated inequality from the graph formulas. No fitting, numerical tolerances or network are needed.
