# If 337 is the only one of the three cover families, each extension needs at least four selected types

Zhang, Yongxian · December 2026

Fix **one** maximal determinant-49 extension H in any hypothetical SRG(99,14,1,2), with no rank restriction. Assume that neither an eligible unit 018 nor an eligible unit 026 field exists in H. By the [three-family covering theorem](../2026-12-20-three-family-cover/README.md), an eligible 337 exists. Then **at least three further, distinct eligible types** must occur from 016,020,024,121,125,127,226,228,230. In particular every such H contains at least four different types among the twelve selected ones, even if no 337 has a negative triangle. Thus if 018 and 026 are absent throughout the graph, this stronger diversity requirement holds in every H. No nonexistence claim about that whole branch follows.

There are exactly 36 unordered pairs to add to 337. Each putative support of at most three types in this branch is contained in one of these triples. On 34 triples the 24-variable exact scalar system (the same nine fixed-H equations and the three elementary inequalities used in the preceding every-extension-three proof) gives a strictly positive lower bound on the sum of all other selected coordinates. The two triples `024,121,337` and `024,127,337` survive that **particular** scalar test. They are not configurations observed in a graph.

For each of those last two triples we use the [rank-independent 115-coordinate signed transfer chart](../2026-12-20-conway-global-selected-transfer/README.md). It corrects the two- and three-point totals for the raw/true charged 127 and 234 profiles and does not assume any rank-38 identity. For a listed triple S let P denote the actual number of eligible, oriented selected fields **outside S** in this fixed H. All selected types have nonzero residual norm, so this is 8 times the sum of the remaining folded coordinates. Two explicit positive rational combinations prove, respectively,

* S={024,121,337}: P ≥ 201784/2851, hence at least 71;
* S={024,127,337}: P ≥ 14/51, hence at least one.

Neither certificate assumes the other fields absent, has a term about negative 337 triangles, or uses the two-triangle conditional constraints on raw040. In particular a strictly positive lower bound suffices even when that bound is less than one.

Run `python3 verify.py` with the two included data files. It rechecks positivity, every coefficient and the constant term of all 36 dual identities, and exact equality of their masks with the complete 36-triple universe. The standard-library replay makes no optimization calls. Inputs are the earlier nine scalar rows and the sliced 115-coordinate transfer model, not a new graph enumeration.

A separate clean replay passed all 36 checks. Archive SHA-256: `3081fa0e40f2215e91261eb3c534eea78f3160f389d037091259036f956855e1`.
