# One-double raw 026: two red-free splits, and no good pair avoiding a true 026 companion

Zhang, Yongxian

**Rank-free theorem.** On one physical nonunit cost-26 axis having one double, any red-free family of genuine 018 decompositions has at most **two** members. If there is neither a true 016 nor a true signed-unit 026, there is at most **one** decomposition. There is no assumption on 337 or 018. In its stronger form, any two actual splits on a single-double axis are red or are a real (20,26,26) box with signed-unit 026 on the other 026 position. Thus the number of unordered pairs on this axis is exactly its red plus true-unit mixed-pair count; these events are disjoint. This strengthens the [rank-free red-free cap 3](https://github.com/mxym/math/commit/617e6b0d75aacbf9f5d65c852a653621b4912f2c). The independent unconditional cap four remains applicable. These theorems are local capacities, not a graph nonexistence claim.

Both receipts use the [complete four-orbit physical 29-point chart and six exterior points](https://github.com/mxym/math/commit/617e6b0d75aacbf9f5d65c852a653621b4912f2c). In both, each candidate's 018 endpoints and common-neighbor ceilings on the exact 35-vertex diagrams are checked. We add genuine projectors on those 35 vertices: 27I−9A+11ᵀ and 44I+11A−211ᵀ are positive semidefinite on every physical graph (respectively 63 and 77 times its two nontrivial idempotents). Approximate eigenvectors just propose integer witnesses: a negative integer quadratic form is required to reject a diagram. A numerical failure, search-node budget or row-count budget always retains the inconclusive candidate. Genuine pair differences in the red-free run have full inner product ±2 or ±6. The old projected pair and family Gram checks never assume absence of true 026. In particular all-three-signature minors must be feasible in the support gram test; failure of every candidate triangle proves cap two. Distinct split contributions are not silently collapsed: the independent old bound on the number per word is checked, with maximum one in each of the four complete orbit runs.

For the second theorem, a nonred pair with no true 026 companion must satisfy the [exterior-overlap selector](https://github.com/mxym/math/commit/64ea5c89b4eb59e81d2aba6b5f2a07d6c04e9580): its old 22-sign words have inner product σ=±2, and its full product is σ or ±6. At absolute product two the exterior sets are disjoint; at six they share exactly one or two sites, all with consistent relative sign. If two, they are actual adjacent opposite doubles of the nonunit companion. Crucially nothing in this selector assumes globally missing marks: it is true for the *particular pair* unless its companion 026 is unit, or it is red. Conversely if the pair is nonred and does have a true 026 companion, those exterior six-sets are disjoint and |σ|=6.

For each selected word, paired.cpp reconstructs all feasible rows on six exterior sites, allowing any 35-point completion consistent with both actual 018s, as in the linked calculation. A candidate stores its entire set of adjacencies to the 29 old sites and its sign ±2. Each new site has two actual neighbors among the root's full 14-neighborhood; the corresponding unordered pair determines the exterior site uniquely (the other common neighbor is the root). Thus two six-sets with the same parent pair must identify that vertex and must agree on its *whole* old neighborhood, or cannot coexist. Distinct parent pairs represent distinct new points. When either enumeration is inconclusive, it is not used to reject a pair.

The two compatible lists now have 10,11 or12 distinct extra vertices. On their union the solver enumerates neighborhoods at every new vertex: edges respect independence of like signs for each split, all old/new codegrees, and both exact integer equations Aw=−4w; the doubled overlap edge if present is mandatory. It then solves the symmetric adjacency choices jointly, preserving a branch if its budget is exhausted. At a completed 39- to 41-point graph both genuine spectral projectors are tested on its entire principal submatrix with integer certificates as above. No modular rank restriction is used (the optional rank check is always called with false). The exhaustive 29-point chart and pair search return no surviving pair meeting the good conditions. No global adjacency is inferred from a partially compatible new row.

Build and replay with LAPACK (only a witness proposer):
   
    c++ -O3 -std=c++20 redfree.cpp -l:liblapack.so.3 -o redfree
    c++ -O3 -std=c++20 paired.cpp -l:liblapack.so.3 -o paired
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py redfree 0 1
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py redfree 0 2
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py redfree 0 4
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py redfree 5 4
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py paired 0 1
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py paired 0 2
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py paired 0 4
    OPENBLAS_NUM_THREADS=1 python3 -I replay.py paired 5 4

The four orbits in each run have 71,616 / 140,154 / 122,588 / 7,436 full mother charts, 341,794 total. The independent driver requires the exact totals, zero unresolved families and maximum multiplicity one. Previously published universal data and this new one-double trichotomy give, with X_s the actual unit/one-double (20,26,26) boxes, P_s=2(R_s+X_s) for the ordered second moment on single-double bins. In particular in no016 the 3g bins all have counts 0,1,2 and precisely X_s have count two.

Independent cold replay on 2026-12-26: all eight runs returned PASS (two complete methods, 341,794 mother charts each, zero unresolved and maximum multiplicity one on every orbit). Exit status 0.
