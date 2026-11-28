# Moving-weight limits for Frobenian valuation supports

Start with a set of integer vectors specified by arbitrary admissible valuations at each prime. Only the lowest-weight nonzero directions must have fixed Frobenian visibility. Mark each actual prime that appears in one of those exact directions, without choosing a factorization or color assignment afterward.

As the weights move toward a fixed positive vector, directions at bounded logarithmic gap share the full-scale log height according to an exponentially tilted Dirichlet law. Directions with gaps diverging on that scale have independent Gamma limits on their individual scales. The unused log-height budget has an independent exponential limit. The matching counting formula keeps the actual minimum weight in the power of x. Gap speeds can be unequal and arbitrarily slow.

The proof uses a coordinatewise signed Euler correction on the marked vector, then ordinary Frobenian one-variable means, a product-angle limit, and a unit-window estimate at the singular budget endpoint. The correction allows arbitrary higher-prime supports and admits collisions of unmarked decompositions. The joint polynomial gcd census is one application; no new resolution is needed here.

- **PROOF.md:** abstract limit theorem, full proof, applications.
- **UPSTREAM.md:** known Dirichlet laws, mean-value input, and the boundary of the moving-weight claim.
- **verify_marked_correction.py, verify_weighted_cutoffs.py:** finite exact checks, not proofs of convergence.
- **RESULTS.txt, SHA256SUMS:** replay output and integrity manifest.

Pure arithmetic counting and limit laws. No claim about algorithms on security systems, or about the average frequency of polynomial parameter points.
