# Higher-row Frobenius thresholds for bipartite and whiskered graphs

For generalized binomial edge ideals with at least three rows, this note computes the ambient Frobenius noncontainment index at every prime and every finite depth for two graph classes:

- **Bipartite graphs:** the index is `(q-1)` times an integer capacity-constrained matching optimum. For arbitrarily overlapping edge labels on a common bipartite graph, the convex hull of the finite-depth normalized mixed indices equals the mixed characteristic-zero log canonical polytope. With at least four rows the construction preserves every feasible integer edge profile before scaling by `q-1`.
- **Fully whiskered graphs:** for an arbitrary base graph, the index is `(m-1)|V|(q-1)` plus its maximum integral matching load with vertex capacity `q-1`. A compressed Tutte–Berge formula gives the precise correction at odd `q-1`.

The two limiting thresholds agree with the log canonical thresholds at every prime. These are ambient ideal powers, not diagonal or quotient F-purity results. The mixed assertion is about the convex hull only. The proofs use products of explicitly assigned two-row minors with a uniquely attained target monomial.

Replay the independent finite checks with Python 3:

    python3 verify_unique_targets.py
    python3 verify_raw_thresholds.py

See PROOF.md for the complete arguments, UPSTREAM.md for the prior-art scope, RESULTS.txt for the deterministic output, and SHA256SUMS for exact bytes.
