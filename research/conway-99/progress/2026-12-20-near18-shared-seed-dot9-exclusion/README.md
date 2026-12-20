# Near norm-18 fields cannot have inner product nine at a shared positive seed

Zhang, Yongxian · 2026-12-20

Let G be a hypothetical SRG(99,14,1,2). A near norm-18 field is an oriented integer −4 adjacency eigenvector with nine +1 sites and nine −1 sites, inducing a 4-regular bipartite design in which each pair on either shore has one or two common neighbors on the other shore. Suppose two distinct such fields have the same positive site x and the same four negative neighbors of x. **Their integer inner product cannot be 9.** There is no assumption on the Seidel rank, existence of Fanos, or other short shells. This statement is about a shared positive **seed**; it does not forbid every pair of norm-18 fields of inner product nine.

[Previous finite coverage and replay](https://github.com/mxym/math/commit/bc6014e71a574177342f00bc7c450e502db02638) give nine near designs, 4,400 labelled gluings of the required local type, and 1,534 physical diagrams. Twenty-one had a negative projected square, and 1,511 others were impossible by universal extension conditions. Two 27-site diagrams, bare types 732 and 775, passed that earlier argument. This addendum rules out precisely those two; the earlier five-shell rank-38 result did not depend on this strengthening.

## Two exact-cover obstructions

For an old diagram with adjacency B let F=12I+2J−B−B². For i≠j, Fᵢⱼ is exactly the number of exterior vertices seeing both i and j. Enumerate binary footprints W on the 27 old sites for one exterior vertex. This uses just the base word generator of the preceding package: the exterior vertex must balance the two signs in each of the three norm-18 fields f, g, f−g; the unconditional norm-18 height budget bounds its height by three (by two if an old exterior site already has height three); each old pair in its footprint must have at least one free common-neighbor slot and every old site must respect λ=1, μ=2. The old sites exhaust the union of the two original supports. No Schur filter, LP, assumption about unrepresented short-vector types, or signed support restriction enters this addendum.

Drop words of weight 0 or 1, since we use only **off-diagonal** common-neighbor equations. A word containing three or more old sites can occur only once, since two distinct exterior vertices have at most two common neighbors. A weight-two footprint {i,j} may occur up to Fᵢⱼ times; encode its multiplicity in unary (the second-copy bit implies the first). For every old pair impose the single cardinality equation

    sum of multiplicities of footprints containing both i,j = Fᵢⱼ.

Each actual graph extension would satisfy these clauses. The generator uses either pairwise at-most-one clauses together with a disjunction, or a unary partial-sum counter. More explicitly, prefix threshold T(i,j) is equivalent to T(i−1,j) OR (xᵢ AND T(i−1,j−1)); the final prefix requires threshold k and forbids threshold k+1. The four clauses per recurrence are precisely this equivalence.

- Raw 732 (old 219635): 3,756 variables, 24,802 clauses; the trimmed proof derives the empty clause in 2,528 reverse-unit-propagation steps.
- Raw 775 (old 219678): 3,615 variables, 23,566 clauses; the trimmed proof has 5,397 such steps.

Extract the [standalone archive](near9-last-two-lrat.tar.gz), SHA-256 `9e7816b48ac0ce10d8f8a027f149a61976b9b9db9211a89406fb12683ce60e14`, and run `python3 verify.py` from the resulting `near9-final` directory. The standard-library checker binds each input to the previously published manifest, checks the three old signed eigenvectors, rebuilds both DIMACS formulas from the adjacency, checks their SHA256, and tests every proof addition by the provided positive LRAT hints. It uses neither a SAT solver nor a floating-point library. The original search used CaDiCaL 2.1.3 in plain LRAT mode. Redundant steps were removed by tracing the empty clause's dependencies; the compressed files contain the actual integer proof lines, not solver exit statuses. The two terminal proof traces were also replayed from this archive as published. Combined with the earlier exact enumeration, this covers all 1,534 physical diagrams.
