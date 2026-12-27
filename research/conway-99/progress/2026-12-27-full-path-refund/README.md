# Full path surplus and the 10,220 net inequality survive all tight-Fano key refunds

Zhang, Yongxian

For each genuine 125 field Y in a hypothetical Conway 99 graph, remove a clean signed-square key (Y,Q) if **any** tight 125 (two clean keys) at the same key differs from Y by a Fano (squared distance 14). Use b′,ρ′ for the number of retained keys and the actual negative cap incidences at those retained keys. Let a be the positive-matching size and h the number of three-vertex components on the negative shore. This improves the [full 371-source refund](https://github.com/mxym/math/commit/1861612af3fe7deb1fba604445d96894a92ebad2) and [retained net-341 ledger](https://github.com/mxym/math/commit/0265d15fb4c0ef988e2324fd77984a84bcdf193d) without changing which keys are removed. There is no rank requirement for the pointwise conclusions.

**The additional assertion: if (a,h)=(0,1), then b′≥5 and 2b′−ρ′+c≥6.** Here c counts the isolated negative edges whose unique cap is positive and whose two remaining blind positives are nonadjacent. Each of those c edges translates Y to a different genuine 341 with exactly one positive edge. That edge recovers the source, so these physical payments cannot be the same for different sources. All other already established pointwise bounds remain in force.

In particular, summing over all actual A genuine fields gives
```
Σ b′ ≥ 2A+Δ,         Δ=2H+M01+M11+2M12,
```
where H=Σh is genuine, not raw, and Mij counts genuine 125s of type (a,h)=(i,j). This recovers the complete original five-type supply (5,5,4,8,6) after all tight-ended Fano contacts have been removed. Replacing the threshold for (0,1) in the previous net ledger by 6 gives thresholds θ=4 when h=0 and θ01,θ11,θ21,θ12,θ22=(6,5,5,8,6). Define
```
 j†(Y)=max(0,θ(a,h)−2b′(Y)+ρ′(Y)),    J†=Σ j†(Y).
```
The resulting J† is a subpopulation of the *same* actual one-positive-edge 341 stock as before. It is calculated afresh: it need not equal the old J*, and one must not add the two. Write τ′ for the minimum vertex-cover size of the ≤38-pair graph among retained 125s at each key. On the two rank-38 fourth supports with 125 and without 230, the prior eight-site charge therefore gives
```
 2Σ_Q τ′_Q + J† ≥ 4A−49,896+2M01+M11+M21+4M12+2M22+6 prism
                ≥ 10,220+2M01+M11+M21+4M12+2M22+6 prism .
```
This is a lower demand, not a contradiction or a complete exclusion of these supports.

**Complete source and receiver coverage.** The first verifier repeats the complete 371 tight-source sweep of 18,672 candidate receiver types. The only difference for a noncontacting field is none at all; the published original clean-key and cap bounds apply. Within the contacting types there are 14 (0,1) receivers for which the preliminary compatible incoming-key lists can leave fewer than five keys, and 10 for which the preliminary lower bound on 2b′−ρ′ plus c can be below six. These sets overlap: 17 receiver types in their union, from eleven possible tight-source mother diagrams. The old full refund theorem gives b′≥2 and already excludes double-deletion by any one Fano at b=3. No unconditional prohibition on two different keys of a larger receiver is introduced.

The second verifier rebuilds the full 32-site extension patterns for all members of this union. For the five-key bound, after exact two-Fano compatibility just nine targets can still violate it. There are 487 labelled minimal violations, **all single diagrams**, distributed over 160 orbits under physical automorphisms of their own 25-site receiver. The checker regenerates the groups and verifies a priced representative for each actual orbit; it never identifies different receivers just because their projected statistics agree. Of the 160 orbits 151 have direct integer moment separations and the other nine pass the exact Gram-and-pinning proof below.

Apply the verified b′≥5 before testing the cap objective. For a 25-site receiver compute each key's actual cap multiplicity, including the possibility of two at a path. Consider all compatible selections of complete incoming diagrams and use the union of their keys. The only residual cap violations that are not already removed by the five-key bound have b=7, on two underlying 25-site types. Their 32-point diagrams are priced in seven more true orbits by direct integer moment receipts. All retained-key multiplicities are computed from the physical matching/path components, never by summing the same erased key once for each potential neighbor.

**Exact projection proof at the nine hardest orbits.** For an SRG adjacency matrix A the matrices
```
 G−=27I−9A+J,       G+=44I+11A−2J
```
are positive semidefinite (they equal 63 or 77 times the projectors onto the respective nonconstant eigenspaces). At any partial named board use both principal submatrices on the named vertices. If a new station proposes neighbor mask z, its Gram column is respectively r=1−9z or r=−2+11z and its diagonal is 28 or 42. For a positive definite pivot basis I, write the inverse exactly as Q/d with positive d. Accept a column only if it obeys the range equations for every omitted j and the norm bound
```
 d r_j = G[j,I] Q r_I,        r_IᵀQ r_I ≤ d G_new,new .
```
The code chooses the pivot basis and computes Q,d by fraction-free integer elimination. A zero diagonal with nonzero row or a negative pivot fails positivity; zero rows of the final Schur matrix are not discarded without the stated range checks. All quadratic and linear tests use BigInt tables of five mask bits (an acceleration, not an approximation). The omitted last old site in some earlier positive-eigenspace bounds is not used here: the two actual full named Grams are checked exactly.

At each nonterminal node pick a residual degree or common-neighbor incidence with right side one. In any completion one of the listed possible exterior-neighbor masks bearing this incidence must occur. Pin that actual station, debit its degree/codegree rows and the previously proved Fano seen/blind conditions, and update all possible masks and both Gram matrices. For instance a named seen station's residual count of uncolored blind neighbors is its required three minus those already named. At a leaf an integer linear combination is nonnegative on *every* remaining one-station incidence vector and strictly negative on the required total. Exhausting these disjunctions is an obstruction, not a floating-point solver status. The nine independent certificate replays have respectively 3/10, 0/1, 14/40, 3/10, 5/17, 0/1, 1/5, 7/18, 8/19 branching nodes/leaves; all required masks were listed, without an extra numerical-only branch.

**Replay:** run `node coarse.cjs .. 4` then `node fine.cjs .. 4` from this directory. The first also needs the sibling `2026-12-27-all-tight125-fano-refund/pass1.cjs` and its original input files (or supply the full-refund folder as the third command argument); both use the older three hash-pinned source verifiers in the progress directory. The included compressed data carry only finite representatives and integer dual/branch certificates. For the split ordinary/deep base64 files the verifier reads the numbered parts in lexical order automatically. No optimizer is used for replay.