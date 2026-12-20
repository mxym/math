# One lost harmonic direction at most, in every connected 24-site component

Zhang, Yongxian · 2026-12-20. Let a triangle of a hypothetical SRG(99,14,1,2) be fixed. If any connected component of its three-colored 36-site wing has 24 sites, let W be its adjacency, C its 24×60 incidence to the far sites, and H=ker(3I−W)∩1^⊥ over F7. Then **dim ker(Cᵀ|H)≤1**. No assumption about the other 12 sites, the presence of prisms, automorphisms, or the graph's modular rank is needed here.

## The finite check

The [universal 24 atlas](README.md) identifies the three fibers of eight by two consecutive transversal bijections and fixes the native mate on the first fiber. Pairs (q,r) of remaining native involutions are taken modulo the 384-element matching centralizer (86 representatives). For each (q,r), each π is quotient by its own simultaneous stabilizer; the least permutation in that orbit is kept. Thus the following counts are disjoint **color-order-preserving classes**, not labeled cases nor uncolored graph isomorphism classes. The four consecutive ranges of the 86 pairs have no overlap.

```
d=dim H   classes by range 0..21    22..43   44..65   66..85   total
2                            593       1428     1640     1539    5200
3                              2         23       65       33     123
4                              0          3        5        3      11
```

The double-scanned atlas proves d≤4. Values d≤1 need no check. For d≥2, suppose two independent H-vectors have zero current on C. Four-point contact words therefore project into some codimension-two linear subspace in F7^d, where their label is the sum of the four vectors (one per site) of values of a basis of H. The allowed projective images are respectively {0}, {0 plus one point of PG(2,7)}, or {0 plus the eight projective points on a line in PG(3,7)}. There are exactly 1, 57 or 2850 such spaces per chart, including all possible hidden planes. Equivalently in dimension 4 each plane's annihilator is freely enumerated. Changing basis in H only permutes the candidates.

The four contacts are forced for each of the 60 far sites by Σt=240, Σt²=960. Every 4-set has at most two sites per color. For i≠j it may contain the pair only if Q_ij=2−W_ij−(W²)_ij−[i,j have the same color] is positive; over the entire contact table, each of its Q_ij copies must be used. Also at every site i, |N_W(i)∩w|+[i∈w]≤2. Two distinct far sites cannot share a triple of wing sites, so no 4-set repeats. All these constraints preserve every actual completion.

Keep a potential subspace only if there are at least Q_ij distinct individual 4-subsets with image in that subspace containing each pair. Among d=2 charts there remain nine charts, one subspace each. Among d=3 charts, six charts have fifteen subspaces total. All unweighted. Exact zero/one propagation rejects **all 24**: force every available word through a pair when the number of choices equals its remaining quota, forbid all when the quota is filled, and forbid words sharing a triple with an already forced one. Each rejection rests on a depleted/exceeded pair quota or contradicting forced selections. No floating-point test or solver is used. Full representative codes and outcomes are supplied. For d=4, the earlier seven-class complete integer residue audit ruled out two invisible directions in each case by checking that no projective line of eight rays survives; this is independent of the new d=2,3 propagation. Consequently all d have been covered.

## Rank implication

Let the remaining 12 sites form a connected component of modular defect e. The rank of the 39-site old Gram is 35−d−e: equivalently 1+rank(3I−W_full), through standard triangle-row elimination, and the two ordinary constant vectors plus d+e centered ones are its wing Laplacian kernel. Every vector of H sums to zero on each of the three colors: writing its fiber sums as u_i and using the harmonic equations gives 2u_i=u_j+u_k, hence all three are equal and the total centered condition makes them zero mod 7. Thus H extends by zero to old null vectors, and their pairings with the far sites are −CᵀH. Splitting off the old nonsingular space and d−1 independent current pairs proves
```
rank(full Gram mod 7) ≥ 35−d−e+2 max(d−1,0).
```
In particular it is at least 33+d−e. For d=4,e=0, rank 38 forces exactly one invisible ray (rather than merely at most one). This does not prove that every triangle has such a component or that any of the surviving charts extends to 99 sites.

## Reproduction

Compile `pair-screen.cpp` as C++17 and run each of `0 22`, `22 44`, `44 66`, `66 86`; weights in TOTALBASE are labeled counts, whereas SUMMARY2 has dimension, unique chart count, subspaces tested, subspaces passing, charts passing, and cut-failing charts among passes. `low-residual.py` (Python 3 + NumPy) independently reconstructs each of the nine plus six d=2,3 charts and scans **all** its subspaces, not only a list of accepted subspaces. Compare its individual subspace survivor counts against PASS in the full scan; every remaining one is eliminated by exact propagation. For the d=4 residue proof use the universal 24 atlas’s `invisible-profiles.py`.

## Single standard-library replay, including the extremal classes

The additional C++17 source `unified.cpp` applies the same exact binary quota propagation to all d≥2, with the same four range arguments. Its first pair-capacity test passes respectively 9, 15 and 258 projective subspaces for d=2,3,4 (these are subspaces, not extensions); after propagation only one of the d=4 subspaces survives. Its ordered chart is (q,r,π)=(02265dd,04c1de5,0f48794), mother 28, and its 258 available words obey a five-pair parity certificate: every word contains an even number of the pairs (5,16),(6,16),(10,16),(14,16),(16,17). The five forced multiplicities are 2,1,1,2,1, whose sum is 7, impossible. The executable verifies this condition directly from the candidate words and computed quotas, not from a presumed classification of the last input. Thus the sole new source, using only the C++ standard library, independently covers the higher-d cases too. The [four complete shard outputs](unified-outputs.txt) supply the receipts. Its SUMMARY2 last two columns count charts surviving propagation and the parity gate, and thin charts among them; zero in every range.

## Rank of the entire local contact matrix

In fact rank_F7 C ≥22. Write K=ker(Cᵀ). For k∈K, 10 Σk=0 by the row sums of C, so Σk=0. The far-site adjacency F satisfies CᵀW + F Cᵀ = 2J−Cᵀ, by the crossing block of the graph's common-neighbor identity; there are no edges from the root triangle to the far points. Hence K is W-invariant. As an identity on the 24 old sites, Q=CCᵀ=12I+2J−W−W²−D, with D the matrix of same-fiber membership (including the diagonal). On the all-constant line Q has eigenvalue 40; on the two-dimensional color-constant difference subspace W=0 and Q has eigenvalue 12−8=4. Both are nonzero mod 7, and all three fibers have size 8, so ker Q is orthogonal to all color constants. On this remaining space Q=−(W−3I)² over F7. Consequently the nilpotent endomorphism (W−3I)|K has square zero and its kernel has dimension ≤1 by the theorem. Rank-nullity gives dim K≤2; equality would require a single length-two Jordan chain, not two independent invisible harmonic directions.
