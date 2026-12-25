# The terminal three-record matching-028 boundary, split by the real 020 triangle

Zhang, Yongxian

**Certificate protocol.** The exclusion of all remaining cases stated below is conditional on the default checker regenerating the entire 208-case domain, verifying a strict integer certificate or an empty necessary incidence cell in **every** case, and returning success. Diagnostic output on a partial price directory is not a proof of a complete layer.

On the rank-38 seven-family face {016,020,121,125,127,226,337}, an e=5 matching (J=0) physical 028 can support **at most two** co-positive 337 exchanges of radius fourteen, counted over all positive pairs, including distinct pairs for different exchanges. The proof uses neither a supposed realization of the two residual populations nor any presumed uniformity inside a color class. The earlier caps for the other e=5 terminal types J=1,2 are already two and one, respectively. This does not close the J=0 two-record case, the other e layers of a 028, the seven-family face, rank 38, or the Conway problem.

## Physical reduction to the finite domain

Use the [full terminal height classification](https://github.com/mxym/math/commit/a01112aeca1d5af16c10f3eacf550ad1567e7778). Assuming three exchanges, it gives nine redundantly labelled populations. Direct canonicalization under all six permutations of the three 121 records leaves exactly two shapes, represented by cases (21,1,9) and (21,1,39). The checker verifies this exact orbit calculation, regenerating all nine cases from the earlier finite table rules. Both shapes have eight common positives I on the 028 shores; the two common negatives U,V outside, with exactly two common neighbors, both in I; two free private negatives also at height three; and two private positive height-two sites. The rest of the memberships and heights are fixed by the selected shape.

Use the real 30-site [020 triangle inverse and edge filter](https://github.com/mxym/math/commit/e48ebf5b0a052a01e25956598ca1b5f6c68b005f). Write A_i for the six uniquely high 020-triangle sites of field i and B_i for its four uniquely low sites, of which q_i is the pair-only 121 positive. Write e=E(A_i,B_i). Each q_i sees at most one of U,V, so define hit_i=0,1,2 according as it sees neither, the first, or the second of the two *actually labelled* common-negative cells. Let q count nonzero hits. If the i-th negative edge uses u∈{U,V}, put ε_i(u)=1, else 0. Exactly one of U,V is used in one field and the other in two. With exterior fingerprint δ=d_Ai−d_Bi, the following are necessary:

    d_Bi(u)=ε_i(u)+1[hit_i=u];      d_Ai(u)=δ(u)+d_Bi(u) ≥0;
    δ(U)+δ(V)=13−e;                 d_I(u)=6−δ(u)−#hits(u).

The last count is at least two (the two common neighbors of U,V) and at most six (a height-three point sees six on both 028 shores combined). In particular δ(u)≤4. Some field has ε_i(u)=0; this forces δ(u)≥−1 because its B_i count is at most one.

Let F(n,s) be the minimum sum of squares of n integers of prescribed sum s obtained by floor/ceiling splitting. The 30-site proof gives

    cap(e) = 288−14e−3[F(6,24−e)+F(4,16−e)]  ≥ Σ_exterior δ²,
    Σ_exterior δ = 12,  Σ_I δ(δ−1) = 56−4e+4q.

Consequently all unmarked exterior sites (those exterior to the 30 and outside I∪{U,V}) share the nonnegative excess budget rem=cap(e)−68+4e−4q−δ(U)(δ(U)−1)−δ(V)(δ(V)−1). In particular each individual δ(δ−1)≤rem. Enumerate every e and all 3³ hits and integer δ values per the preceding requirements, independently for the two real shapes. For e=11,12,13,14 there are respectively 6,128,62,12 cases: 208 in total.

## Exact integer tests on necessary physical data

The bundled physical table code is from the height classification linked above; only the newly stated exact restrictions are added. It models actual adjacency and all six signed 337s and all three 121s. A cell represents sites with identical *specified* data, not sites assumed to have equal neighborhoods. In either model the three integer rows E(A_i,B_i)=e count physical undirected edges; no division is necessary because the two classes are disjoint.

* In the unweighted cell-pair edge model the new rows fix each q_i adjacency bit at U,V and both actual δ values. Each other exterior cell's total δ is bounded between its population times the smallest and largest integral value compatible with d(d−1)≤rem. All edge upper bounds, nonnegative edge counts and their nonnegative slacks are retained.
* In the stronger model, for every individual site the C++ generator first enumerates all integral neighbor-count profiles compatible with its class, physical degrees, negative endpoints, 028 shores and 337 roots. At an actual U or V keep only its assigned δ and its three q adjacencies; at any q the two reverse incidences must agree. At the other exterior sites discard profiles with δ(δ−1)>rem. Enforce the full preceding linear system for populations, edge symmetry, A²+A=12Id+2J and positive common parents of negative pairs. Then add the E(A_i,B_i)=e rows. An empty required site-profile cell rules out the branch. Otherwise the supplied integer row combination has negative product with the required totals and nonnegative product with every possible column. The same sign test covers the weaker edge model with its slacks. All arithmetic for prices is performed with arbitrary-precision Python integers; no numerical LP status is evidence of exclusion.

Cold reproduction: run `python3 -B verify.py` in this directory with a C++17 compiler available. No Python packages, private samples, stored LP status, or web access are needed. Price records are orders of row multipliers or explicit empty required cells, not presumed graph examples. There is no construction claim.
