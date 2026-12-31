# The rank-38 Fano four-contact graph has no four-cycle

Zhang, Yongxian

Let the vertices be the genuine unoriented Fano axes of a hypothetical station-rank-38 Conway graph (99,14,1,2). Join two axes when their absolute scalar product is four. **This graph contains no four-cycle.** No additional palette or inventory assumption is needed.

By the [weak-diagonal theorem](../2026-12-31-fano-four-cycles-weak-diagonal/), both diagonals of a putative four-cycle have absolute product two. Label its cyclic bipartition (f,k) and (u,v). The following finite proof joins the two actual diagonal cores. It does not identify distinct axes from equal finite-field residues or assume any symmetry of the hypothetical Conway graph.

## The first diagonal

Use the pinned weak-diagonal verifier with both diagonal products equal to two. It enumerates 29 signed placements of the two contact squares on each end, 6,796 labelled core diagrams, and 1,192 inequivalent diagrams. A core is the actual union of the supports of f and k (14+14−2=26 sites), with its graph and the four axes' class on each site: positive, negative, blind, or bright. The other two axes contribute their signed contact squares on each of the ends. Reconstruct every permitted exterior site type (adjacency mask on these 26 sites, and its class in each axis); impose degree, common-neighbour and class marginals. This is exactly the generator and necessary equation system of the cited verifier. The pair tables for products two and four are fixed by the axis signs; the verifier checks there is exactly one table combination on every board.

Of the 1,192 diagrams, 748 fail the equal-support test, 14 fail containment and 365 fail explicit integer linear combinations of these equalities. The remaining 65 are retained without asserting fractional or integral realizability. The 956,769 columns and the 50,920 nonzero price terms are rechecked with integer arithmetic. Each price has nonnegative coefficient on every admissible column and strictly negative required value. No optimizer is used, and no chart list is trusted as input. The opposite diagonal is subject to exactly the same 65-chart restriction since it too has product two.

## Identifying common sites across both diagonals

Write A=supp(f) ∪ supp(k), B=supp(u) ∪ supp(v), I=A∩B. Inside either core, I is precisely those sites which lie on at least one of the opposite two axes. Both cores know the induced graph and all four signed classes on I. To handle every possible identification, normalize the four axes in the order (first pair, second pair), permitting either order within each pair. Switch signs to make all three products with the first axis positive, allowing both choices of that axis' sign. Record the lexicographically least key consisting of the signed Gram entries, the sorted colours (four classes) on I with multiplicities, and the adjacency mask on I. For the last component try every permutation in every equal-colour group. On B exchange the pair roles first. Equal keys are necessary. On A fix one minimizing labeling. On B try **every** minimizing labeling: the actual identification composed with the fixed A labeling must occur. This uses only relabeling of named physical sites and signed axes.

Each site in B outside I has a fingerprint: its four classes in common coordinates and its actual adjacency to the ordered I. If its fingerprint is not available from any A-exterior column for an opposite support site, reject that labeling. This leaves 2,218 ordered chart alignments, with multiplicities; symmetry duplicates are harmless.

## Constructing every possible union graph

For each alignment, form the union U=A∪B, using the specified identification exactly on I. A site in I already has its complete neighbourhood within U. A site x in B outside I keeps its known B neighbours and takes its A neighbours from **every** admitted A-exterior mask with exactly x's fingerprint. Do the same in the reverse direction. These give finite option lists D(x) for the full neighbourhood of each x within U. Remove options over degree 14 or over the known class-neighbour count in any of the four axes. For a positive or negative class the count must be exact since all four supports are contained in U.

For two different sites x,y, options g in D(x), h in D(y) require the same adjacency bit and at most 2−1[x adjacent y] common neighbours within U. Remove an option only if some other site's list has no compatible option for it. Iterate to stability. An empty list is a contradiction. If all lists are singletons the induced graph is fixed. Otherwise branch over every option for one non-singleton list and recurse. No budget, floating infeasibility, or incomplete branch is used.

For each complete induced graph, generate all remaining-site types by pairing a non-support column of A with a non-support column of B. The four classes must agree and the two masks must agree on I. Take their union, omitting candidates violating a saturated old pair's common-neighbour bound or their own common-neighbour bound with an old site. These tests are necessary for every exterior site. Subtract the known union contributions from the six exact signed pair tables. Impose the same degree, codegree, class and pair-marginal equations on the sites outside U. Every admitted complete union fails these integer equations. Thus neither diagonal chart can extend to a four-cycle.

The 2,218 alignments give 154 branching nodes, 2,148 empty leaves and 224 fully determined labelled unions. All 224 fail the equal-support test on the remaining-site equations (198,831 generated columns in total). These are search counts, not counts up to isomorphism.

## Consequence

For any selected family of F axes write h for its number of four-contact edges and d_i for its four-contact degrees. The graph was already triangle-free, so every two-edge path joins a nonadjacent pair; the new theorem gives at most one such path per pair. Therefore
```
sum binom(d_i,2) <= binom(F,2) − h,
sum d_i² <= F(F−1).
```
In particular, for nonempty families, h <= F sqrt(F−1)/2.

## Replay

Run `python3 -IBu verify.py` from this directory in the repository. An explicit first argument may supply the weak-diagonal directory; its two pinned upstream verifier directories must remain its siblings. Prices are split into independent base85/zlib text records carrying only exact integers; the field after the chart number is a positive gap, followed by delta-coded row indices and signed coefficients. The verifier reconstructs the entire chart pool before gluing. No third-party packages or downloaded data are needed.
