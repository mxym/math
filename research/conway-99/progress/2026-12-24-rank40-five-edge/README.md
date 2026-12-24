# Rank 40: six true Fano supports cannot contain one graph edge

Zhang, Yongxian.

The [finite rank-40 edge cap](https://github.com/mxym/math/commit/259d341fd608967d039d7bf461e29bb97958b70a) was six. We exclude its endpoint without assumptions on other shells. This is a local multiplicity theorem, not a rank exclusion.

Orient the candidate six rows positively at p and negatively at its neighbor n. The six-row angle-two graph is triangle-free. On this finite Gram the diagonal is 0, angles two and four are ordinary residues 2 and 4 respectively. In rank 40 its space is four-dimensional nonsingular of nonsquare determinant over F7. Generate the 38 unlabeled triangle-free graphs and check rank ≤4 and nonsquare determinant for a nondegenerate principal subsystem of rank four. Only K₂ disjoint union C₄ survives (determinant 5 in the checker). For its actual terminal and remote signed incidences, use the square, angle-two triangle, physical mate-crossing and private remote matching conditions of [the seven-plus-two proof](https://github.com/mxym/math/commit/5ce5af613cef86cd4c4cd3750f6f8c27b788b01e). Generate two terminal sheets and all literal signed 99-coordinate support assignments: 219,872. Quotient by actual row permutations preserving the old Gram, and by actual terminal relabelings respecting both roots, all absolute column labels, mate groups and the three individual negative labels in each row. Sorting tied column groups and trying both endpoint orders in equal-column edges yields 7,018 physical representatives. A key collision realizes such relabelings, not an assumed graph automorphism.

For the ordinary single-root test use the full 84 remote actual vertices in the other-root pair chart, binary adjacency bounds, both codegree equations, exact six-way internal positive/private matching, true signed visibility and pairwise blind counts. All but four representatives strictly close. If the 2,000-node budget is reached, or the chosen branching is exhausted without contradiction, the board passes unchanged to the second test. The four passed IDs are 2163, 5238, 11851 and 24935; no undecided board counts as excluded.

### The opposite root on those four assignments

Write o for the mate of n in N(p); let X be the other twelve terminals of p, with fixed involution m. For i∈X write Y_i={n,i} and Z_i={o,i} for the actual remote sites in the p chart, and let R be the 60 remote pairs of nonmates from X. At n, the twelve Y_i have a true perfect matching μ (the other matched pair in N(n) is p,o). Enumerate all μ compatible with pinned adjacencies. When two Fano rows on the edge share only the designated terminal n, at least one mate must join their two exclusive triples at either root. We use just this older positive lower bound on both sides. In particular, the (3,3) pattern is **not** forbidden by the verifier.

For any completed μ, the true 60 sites of R biject to the 60 unordered non-mate pairs of Y. All twelve Z_i biject to the Y labels of their unique neighbor in Y: in the n chart they are precisely the twelve pairs involving o and Y. (Each Z_i is adjacent to o, not to p or n.) Impose all pinned incidences from the p chart on these two bijections. Orient each Fano at n in reverse. Its three private negatives in the old p chart become the three positive pairs among its selected Y terminals. Its three positive far sites in R in the p chart become private negatives at n, hence a matching among its three unused Y-mate groups: enumerate all eight orientations and all assignments to the three actual old sites. No assumption about the other remote invisible sites is used.

For terminals i,j∈X, the number of R sites containing old terminal i and assigned a Y pair containing j is exactly

    2 − [i=j] − [m(i)=j] − [μ(i)=j] − [Z_i is adjacent to Y_j].

Indeed this is the common-neighbor count for X_i,Y_j after subtracting the three explicit non-R contributions (count an adjacency by subtracting [i=j] from the right). These rows are checked with lower and upper bounds and equality propagation. A proposed assignment in either bipartite bijection survives only if it belongs to some perfect matching; from one matching an unmatched edge is usable exactly if it closes an alternating cycle. For each of fourteen terminals the twelve far labels incident with it form a true perfect matching, checked with a 12-bit subset recurrence. Iterate these conditions with the original 84-site constraints. Branch exhaustively first on remaining Fano internal options, then candidate μ, then on a remaining endpoint assignment of a far site when necessary. Any uncovered or budget-exhausted leaf is HOLD and fails final verification. The four boards all close with 620,596,1,768,1,828 search nodes, respectively. Thus rank 40 has at most five Fano supports per edge.

```sh
set -eo pipefail
python -I generate.py | node canonical.js | node base.js | LOG=1 node opposite.js 4
```

The deterministic base stream may be saved and replayed in 0-based, half-open ranges, e.g. node base.js 0 500 or node base.js 500 1000; feed the entire canonical list on each invocation, and omit the numerical assertion argument to opposite.js for a subrange. All mathematics and all final rejections use integers; standard Python and Node only.

Independent cold replay: 219,872 literal boards, 7,018 physical representatives. Eight disjoint base chunks cover all representatives; all four exact residual IDs 2163/5238/11851/24935 exhausted without HOLD at 620/596/1768/1828 nodes.
