# Three additional solver-free affine terminal certificates

Research progress, 2026-12-20. Zhang, Yongxian.

This package certifies charts 4, 8 and 11 of the [last affine base of mask 15](../2026-12-20-four-good-mask15-affine-terminal/README.md). The underlying graph reduction and cardinality-to-CNF translation are the same as in the [first three independent charts](../2026-12-20-affine-three-independent-rup/README.md). Together the two supplements certify 6 of its 9 orbit representatives; 3, 9 and 27 are not certified here. Their earlier solver outcomes remain separate.

These certificates use general clauses, rather than the unit-only branch trees of the first supplement. Each line is admitted only if assuming the negation of every literal produces an ordinary unit-propagation conflict in the current clause set. The verifier rebuilds the CNF from the exposed-graph equations, validates every clause addition, and requires a terminal conflict. The checked streams respectively contain 6,321, 7,919 and 9,667 clausal additions. Discovery is not a dependency of the proof.

Run `python3 k33-affine-clausal-rup.py certificates.json` using Python 3 and NumPy. The latter is used for the finite graph and word construction only. No SAT or SMT solver, network access, or proof search enters the check. The archive fields are zlib-compressed clause arrays encoded in base64.
