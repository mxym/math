# Three further exact exclusions at the lower end of the terminal rank-38 face

Zhang, Yongxian

On the six-family face, the graph-wide number of genuine 337 markings satisfies **B ≥ 99,385**. The three eliminated integers are 99,382, 99,383 and 99,384; this strengthens the [previous B ≥ 99,382](https://github.com/mxym/math/commit/61f6b34404d7c19d0d042c14df785683f7fd16e1). No B=99,385 branch is excluded in this package, and this is not a nonexistence proof.

## Scope

Use the [original 99,381 lower-branch coverage](../2026-12-22-terminal-six-low-tree-99381/README.md): Q=2 with T=E=0 is already excluded through 99,384; all positive-T cases have B≥99,385, all other Q values on T=E=0 start above this range, and native H≥1 is excluded. We must handle exactly Q=1,T=E=H=0, for both possible values 0 and 1 of the unique Q0 shared-zero flag G. This is not the assertion G014=0. No assumption about negative triangles or signs is needed.

At either G, the [signed-free physical 335 congruence](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) gives G335 divisible by 5 below 26, while the existing global shell congruence gives G335 ≡5B (mod 7). The archived exact G335 upper certificates from the preceding endpoint package each have a residual proportional to B−99,381: **neither uses a B.floor/B.ceil row**. We evaluate that *same exact slope*, rather than reusing a constant bound as B varies. The verifier derives the slope in the original equality quotient and recomputes the allowed integer stocks for every B below.

| B | possible G335 stocks, in order | interval nodes G=0 | interval nodes G=1 |
|---:|---|---|---|
|99,382|15, 29|99, 5|92, 5|
|99,383|20, 27, 34|50, 13, 3|47, 12, 3|
|99,384|25, 32|22, 3|21, 3|

All 14 trees (378 nodes) end in empty integer intervals. Each node supplies two coefficient identities in the unmodified original chart, valid conditional on its explicitly fixed integers. As in the previous B=99,381 package, inequality weights are positive and conditional equality weights may have either sign. No speculative fifth-edge rows, new integrality assumptions, floating-point tolerances or symmetry assumptions are used.

## Replay

Extract `terminal-99385.tar.gz` (SHA-256 `7591da00074114d18ad9db40165e2cd12dbc234960e35daa231e6d7bd9276830`). Use Python 3.9+ and the original published eight inputs:

    python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT

LOW99381 is the [published original verifier](../2026-12-22-terminal-six-low-tree-99381/verify.py), SHA-256 f1f45be4aeb0be75487246de0217ca0bb68d601866fea3d0ec2124f4bca08b05. The underlying OLD and six arrays are [the same original inputs](../2026-12-22-terminal-six-low-tree-99381/README.md#independent-replay) and are SHA-pinned by LOW99381. No solver or floating-point state is required. Optional python-flint speeds up rational row reduction. The replay checks the bounds on the 335 stocks and every row coefficient, sign, interval rounding and integer child in all the trees.

The complete portable check was independently rerun against the pinned eight sources and passed all fourteen trees, 378 nodes, and both positive-rational affine cap identities. The bounds are exact; the solver used to propose supports is not part of the replay.
