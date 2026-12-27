# A regular sixteen-source edge pays at least nine original-residue collisions

Zhang, Yongxian

Assume rank 38, no true 026 and no true 125. Consider sixteen pairwise-clean 016 fields on a physical edge (p,a) as in [the clean-edge theorem](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174). Suppose no tip at a is used five times. Then this family contains **at least nine different pairs of sources with identical original oriented residue**. This is the complementary case needed alongside the saturated-tip theorem; it does not forbid all sixteen-source families. The verifier includes a higher-tax regular 16-system that obeys all the finite tests used here but is not claimed to be an actual graph.

## All regular triple systems with their physical matching

The twelve private tips at a are paired by the graph's matching in N(a). The 16 triples have 48 incidences. Since no tip is fivefold, all twelve tips occur exactly four times. Each triple avoids matched pairs; two triples meet in at most one label. In the graph of all usable pairs, each label has degree ten, of which exactly eight are used in triples. The unused usable pairs therefore form a disjoint union of cycles covering all twelve labels. The initial physical matching is disjoint from this union. Start with each unordered cycle partition of 12 into parts at least three and label each cycle in its standard order. Enumerate **all** perfect matchings avoiding the cycle edges, taking orbits under rotations, reflections and exchanges of equal cycles. For each representative, exactly cover the graph complementary to the cycles and matching with triangles; these give the sixteen triples.

| cycle sizes | labeled matchings | matching orbits | triangle decompositions over these orbits |
|---|---:|---:|---:|
|12|3326|196|4396|
|3+9|3330|39|760|
|4+8|3327|59|2280|
|5+7|3325|33|684|
|6+6|3328|37|616|
|3+3+6|3336|14|160|
|3+4+5|3330|15|392|
|4+4+4|3329|14|1504|
|3+3+3+3|3348|3|40|

For the next test only the 16 triple masks matter. The 10,832 lists reduce to 574 representatives. Deduplication is by actually relabeling the twelve labels: matches require equality of all sixteen sorted triple masks, never just identical graph-refinement colors. Subdivision of a symmetric class is explored explicitly. This is safe even if it were to miss some isomorphisms.

## F7 assignments, including singular four-cliques

The ordinary inner products of a clean family through (a,p) belong to {0,2,4}. Intersecting triples force ordinary product 4. The [72 remote stations](https://github.com/mxym/math/commit/7b4cae400ef9d32a0b99f82fbc5ccd8ec77c9917) independently imply that at most twenty of the 120 ordinary pair products can be two, **including** unequal residues of that product. We test all assignments with at most eight equal-residue pairs, permitting repeat vectors and charging one for each unordered equal pair, not merely each repeated source.

At 363 of the 574 representatives five triples pairwise intersect (not necessarily all in one label). Their five residues have the same nonsingular Gram as in the [previous edge theorem](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174), so use that five-anchor model: G inverse=3I+4J with a square one-dimensional complement, 189 admissible residue presentations. At the other 211 representatives choose four pairwise-intersecting triples; four always exist since every tip lies in four. Let the first three be f1,f2,f3. Their Gram G3=-2I+4J in F7 has determinant 40=5 (nonsquare) and inverse 3I+3J. Hence in the six-dimensional square-determinant original space the ternary perpendicular complement has nonsquare determinant; model it with diag(1,-1,1). Every vector is described by its three products l with the anchors and a ternary coordinate v, with scalar product l^T G3^-1 l' + v^T diag(1,-1,1) v'. The fourth basis field has the form
```
f4 = -f1-f2-f3 + u,    u perpendicular to the first three,   u.u=0.
```
It is essential to test both u=0 and u nonzero. In the latter case choose u=(1,1,0): any two nonzero isotropic vectors in a nondegenerate ternary space are related by an isometry (extend each to a hyperbolic pair and an orthogonal line). Allowing all l_i in {0,2,4}, norm 2, and a product with f4 in {0,2,4}, gives 252/574 admissible vectors in the two cases, respectively.

The code enumerates full vector domains, prunes only unsupported pairwise values, branches exhaustively on small remaining domains, and counts equal pairs when assigning a field. For product-two budget pruning it sums the minimum product-two count from each unassigned variable to the *already assigned* bases and variables, plus one per unassigned pair with no compatible product zero or four in either domain. This cannot overestimate a mandatory total. Symmetry pruning uses only explicit orthogonal transformations of the ternary complement fixing u, or sign reversal of the single complementary coordinate in the five-mode; after a choice it uses only its stabilizer. All arithmetic is small integral F7 arithmetic, with no approximate solver. The three exact decision counts (363 five-anchor cases, 211 dependent and 211 independent four-anchor cases) are all infeasible under the two budgets. A relaxed 16-system with 14 equal pairs and 15 ordinary two-products is explicitly checked so the result is not a blanket nonexistence claim.

Run `node verify.js` (standard Node only). The theorem supplies the regular16 case; to combine across all edges, use that every paid equal residue pair in a clean family really shares only p and a, and can pay only that physical edge.

## Combined whole-graph consequence

The [saturated-tip collision price](https://github.com/mxym/math/commit/c3d180cb4106f946ecdc3f053bb08a78268a8d19) gives at least 8 pairs at size sixteen if there **is** a fivefold tip, and at least 10 at seventeen (which always has one). Thus any clean edge of size 16 costs at least 8 and of size 17 at least 10, while all clean edges have size at most 17. For physical charges Zpair and O as in the [original residue tax](https://github.com/mxym/math/commit/f4effc84709f5fd491428f7763291b58f8d7b0a5),
```
32D <= 693*15 + floor(Zpair/5) + floor(5O/2).
```
Indeed if n16,n17 are the counts of edges left at size 16,17 after the usual unclean deletions, the correction to 15 per edge is at most n16+2n17 and Zpair>=8n16+10n17>=5(n16+2n17). The removal cost is at most floor(5O/2). The rank38 classification and this inequality do not on their own exclude every case.