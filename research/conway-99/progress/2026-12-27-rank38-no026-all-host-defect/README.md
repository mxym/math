# Full rank-38 no-026: every true 123 is within five steps of a degree defect

Zhang, Yongxian

In rank 38 without a genuine 026, the ordinary Fano-translation graph Γ on all U genuine positive-charge 123 fields has **empty 3-core**, for *every* allowed physical Fano count 0–10, with no graph-size cutoff. More strongly every vertex is within graph distance **5** of a vertex of degree at most 2. A distance of 4 suffices with at most 7 Fanos, and 3 with at most 5. Consequently if N_i counts degree-i vertices in Γ, e is the edge count, then
```
U ≤ N_0+32N_1+63N_2,     2e ≤ 3U−ceil(U/63).
```
For at most seven Fanos replace 32,63 by 16,31; for at most five replace them by 8,15. The bound is also applicable to the entire graph after deleting isolated native star components, since nothing was proved by pooling distinct components. This is a global restriction on ordinary 123 incidence stock, not an upper bound on U and not an exclusion of rank 38.

### Complete marked hosts, no mod-7 condition on the actual fields

The [rank-38 Fano endpoint independence theorem](../2026-12-27-rank38-no026-fano-endpoint-independence/README.md) supplies L≤10 and all the necessary finite Gram supersets for 6–9 physical Fanos. The included generator reruns its complete signed-seed, nonsingular-anchor and degenerate-complement enumeration with exact real PSD, checking its original completed/singular counts. Physically impossible singular centered-endpoint Grams are discarded by that theorem; every other matrix is reduced by signed permutations. To canonicalize, fix each possible root, switch every other axis to make its product with the root positive, refine an ordered partition by the multiset of edge colors into each cell, and individualize each candidate in the first nonsingleton cell until discrete. Swapping two vertices with identical colors to every other vertex is an automorphism, so duplicate such branches are not needed. Keeping a single representative for an identical output word is safe even without optimizing the canonicalizer: the word itself is an exact common signed relabeling. For L=10 use the three physically surviving words (indices 1,2,4) of the [ten-line catalogue](../2026-12-26-rank38-ten-fano-coherent/README.md). For L=5 the generator tries all undirected heavy graphs up to permutation (34), all 64 signs on the six non-root pairs (2,176 words with allowed repetitions); it uses no rank assumption. Throughout the new solver does **not** assume a mod-7 residue for Y, or require any genuine 018/125 absence.

At L≤4 a cubic-root's three distinct paying directions lose the other two at each first step, since their signed products are 2 or 4. At most one unused physical line remains, so no neighbor of that root can be cubic. This also handles L≤2 directly.

### Symbolic integer-domain exploration

With fixed ordinary physical Gram H (diagonal 14, off-diagonals ±2,±4), put c_i=Y·F_i. All are integers in [−8,8] because the translated integral charge-one field has square 37−2|c_i|≥21. For each |c_i|=7 the corresponding genuine neighbor is mandatory, by the [true-translation theorem](../2026-12-27-ordinary123-fano-girth/README.md); no other steps exist. Its product list is c−sgn(c_i)H_i. The true graph is [subcubic](https://github.com/mxym/math/commit/482f1d9329435260148b1d4b1ee77f47d7e220b4). At a cubic vertex orient its three payers to give +7; all mutual products in those orientations must be positive by the no-026 contact theorem and charge-one minimum. All coherent triples and both signs are considered. At the chosen origin one may normalize the *first paid sign* to positive in this numerical search because simultaneous negation of the whole product list and all moves preserves every relaxed condition; this is not an assertion identifying positive and negative physical charges.

Each unknown root product is a 17-bit domain. The BFS queue comprises distinct offset vectors o reached by already chosen mandatory edges; at that vertex actual products are c−o. Intersect each domain with |c_i−o_i|≤8. Try every coherent signed triple possible in these domains, fixing its three values to o_i±7 and forbidding o_j±7 on every other index; reject if any previously forced payer would be lost. Branches carry separate domain copies. Queue each of the three offsets o+sgn(c_i−o_i)H_i not yet met. Distinct vertices in a real component have distinct product lists: equal products force their difference along an edge path to be simultaneously in the real span of the F_i and perpendicular to it. No assumption of global uniqueness across components is made.

**A physical forbidden pattern for acceleration and depth control.** Suppose that after orienting five actual Fanos, every pair has the same positive product h (2 or 4). If at some real Y three of them have Y·F=7 and the other two have h−7, the 20 2/3-subset sums occur *without any cubic assumption away from Y*. If the three current indices form T, set b=Y−Σ_{i∈T}F_i. Then b·F_j=−7−2h on all five; at every 3-subset sum exactly its three own directions are paid within this family, and at a 2-subset exactly the three opposite orientations outside the subset are paid. Inductively all 20 fields are genuine by the translation theorem; the signed Gram (14−h)I+hJ is positive definite so the 20 are distinct. Each already has three neighbors, hence no fourth by subcubicity. This contradicts the proven [flat-component obstruction](https://github.com/mxym/math/commit/d35a7f0148d3b73516a8a05b499541898a789191) (or the [all-cubic-20 exclusion](https://github.com/mxym/math/commit/c41f146086061646e8a32661f781c7330e12f502)). For each selected triple the checker therefore imposes binary clauses forbidding the conjunction of the two extra marked values at this *actual vertex*. Propagation only removes a value from one domain when the forbidden value is forced in the other. A feasible tuple is never removed by discarding the logical correlations not represented in the domains.

### Census and passage to the global degree deficit

L | marked hosts | DFS calls | deepest tested BFS distance | terminal cubic orbits
--- | ---: | ---: | ---: | ---:
5 | 2176 | 27774 | 3 | 0
6 | 666 | 42955 | 4 | 0
7 | 414 | 97430 | 4 | 0
8 | 82 | 84838 | 5 | 0
9 | 18 | 56136 | 5 | 0
10 | 3 | 21675 | 5 | 0

The distance recorded is that of a *dequeued vertex even if it fails*. The FIFO queue discovers true graph distances along its mandatory edges. If a real root were surrounded entirely by cubic vertices through the stated radius, the branch containing its true product list could not fail at any dequeued vertex through that radius. It would either close a finite cubic component (never occurs), or dequeue a vertex at a greater distance (never occurs). Equivalently for this last implication one may use that the assigned BFS depth of a physically realized offset is an upper bound on its actual graph distance. This reasoning gives the defect property, not merely termination on finite graphs. Any minimum-degree-three subgraph would be an entire cubic component, since ambient maximum degree is three, and so cannot exist.

For radius r, a ball centered at a degree-d defect contains at most 1+d(2^r−1) vertices, by nonbacktracking tree growth in a subcubic graph. The union of the balls on the degree-0,1,2 vertices covers Γ. As 3U−2e=3N_0+2N_1+N_2, the displayed global bound follows, including the ceiling by integrality. It does not assume independence of the balls.

**Reproduction.** For L=5,...,10 run `node generate.js "$L" | node verify.js "$L"`. Both use only Node builtins; exact integer and checked fraction-free arithmetic in the host generator, bounded signed integers and bitsets in the domain solver. The separate [ten-Fano full residue and integer replay](https://github.com/mxym/math/commit/628903094438878d319a76b1e68b77ffba496777) provides an independent check at L=10.
