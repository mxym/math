# A doubly centered 121 edge has a 39-site Gram panel of real rank exactly 37

Zhang, Yongxian

Let H be the 39 actual vertices at an edge with two independent genuine centered 121 directions: the two endpoints, their common cap, both twelve-vertex wings, and both alternating dark hexagons. For any putative strongly regular (99,14,1,2) graph,
```
rank_R (27I + J - 9A)[H] = 37.
```
This is a necessary local invariant. It does not itself rule out this edge, the rank-38 fourth branch, or the graph. No assumption on the global mod-7 rank, on a through ordinary 016, or on a missing marked family is made.

The [previous exhaustive certificate](../2026-12-28-double121-real-rank-at-least-36) proved the local real rank is 36 or 37. Its 6,179 rank-36 panel representatives included 2,799 missing a required exterior signature and 204 with no perfect matching of required signatures. For each of the remaining 3,176 we regenerate its full list of permitted masks on H for a vertex outside it. A mask includes either the cap and one tip on each wing, or two tips on each wing. There are 60 required signatures on each wing: every actual completion chooses exactly one mask in every left group and one in every right group. In particular a mask cannot occur twice. The mask enumeration uses every admissible signed dark assignment, both genuine centered 121 equations, the saturated old pair constraints, and modular annihilation of the precisely known real Gram kernel; it is not a sample of columns.

**Two rapid exact obstructions.** The rows of C say whether an old vertex is selected or an old pair selected simultaneously (pairs with zero budget are already forbidden). Their totals b are the missing degrees and codegrees: 14−deg_H(i) and 2−Aij−|N_H(i)∩N_H(j)|. Also include the 60 right-signature indicators with totals one. Under either group partition, for each row the number of groups where *all* remaining masks hit that row and the number where *some* remaining mask does are valid lower and upper bounds. If b lies outside, the panel is impossible. If b is an endpoint, purge the masks that would violate the corresponding saturation in the other groups. Iterate both partitions to a fixed point. This alone eliminates 2,446.

For any integer price vector y, one mask per left group implies
```
sum_g min_{m in g} y·C_m  <=  y·b.
```
The deterministic search picks one cheapest mask per group, accumulating the difference between its row totals and b to select future integer prices; each exclusion is made only on a literal strict violation of the displayed inequality. Failure to find one within 2,000 steps retains the panel. This eliminates another 714 and leaves exactly 16. All price arithmetic uses integers; neither this test nor the following proof calls a numerical optimizer. The previous proof's complete low-rank census, the first 3,003 exclusions, and both reductions here are recomputed, rather than reading a prefiltered list of masks.

**Exact exterior assignments for the last 16.** In addition to K consider C'=44I−2J+11A. The strong regularity identities give restricted adjacency eigenvalues 3 and −4; K and C' are positive semidefinite, vanishing on the constant direction and acting respectively by 63 and 77 on their nonzero eigenspaces. Pick independent pivot columns of each H restriction by fraction-free elimination. The corresponding principal block P is positive definite, verified by its positive fraction-free pivots. For an exterior mask m let v(m) be its cross-column on these pivot sites (entries 1−9m_i for K; −2+11m_i for C'). Evaluate the diagonal Schur remainder s(m) exactly by a scaled integer inverse. It must be nonnegative. Two distinct chosen exterior masks m,n have some mutual adjacency e in {0,1}; for *both* matrices the same e must obey
```
[entry(e) − v(m)^t P^{-1} v(n)]^2 ≤ s(m) s(n).
```
Here entry(e) is 1−9e or −2+11e respectively. Also |m∩n|≤2−e. If there are two shared old sites i,j, their two common neighbors m,n require that i,j are nonadjacent and have no old common neighbor. Neither a left nor a right signature can be reused. All these necessary tests retain the union over possible e; they never select a common adjacency merely for convenience.

In a branch pick a required left or right signature not yet spent. The verifier first proves that the listed child masks are **exactly** its currently allowed possibilities. With one mask chosen, subtract it from the remaining count 60 and the old degree/codegree targets. Future masks must be compatible with it. The leaf proofs are: negative remaining target; unfilled required wing group; fewer different available masks touching an old row than its remaining target; or a literal signed integer combination with nonnegative coefficient on every remaining mask and strictly negative right-hand side. These prices need not be valid before the corresponding anchor choices; the full tree covers all choices. The checker recomputes both projector inverses, all branch domains and all price signs using arbitrary-precision integer arithmetic. This excludes all 16 residual panels of the initial sieve, hence all rank-36 panels, completing the assertion.

Run `python3 -IBu verify.py` from this directory in the repository. Python 3.10+ and a GNU-compatible C++17 compiler suffice. For a separately downloaded copy pass `--base PATH` pointing to the complete previous rank-at-least-36 package as published in commit 75fc92a90109c39577549075451b3fa0bc1d9efc. The price payload is standard-library xz/base64 text verified against its decoded SHA-256. The replay builds in a fresh temporary directory. No external solver is needed and no conclusion is based on a timeout.

Terminal certificate census: branch 64, empty 4, over 4, price 726, row 72.
