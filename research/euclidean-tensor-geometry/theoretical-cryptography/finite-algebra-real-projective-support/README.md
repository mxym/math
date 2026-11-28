# Exact projective support from local algebra data

The observable is a vector of sums of local values on a bounded-width rational finite-algebra network. The feasible vectors are real, but the local algebras may not split. Zero vectors are omitted without having to recognize them assignment by assignment.

An exact moment test finds a chart containing every nonzero direction, then a second test finds a scalar linear form that separates the normalized directions. Only moments of at most three observables are needed at any step. We return a rational univariate representation of all directions in time polynomial in their number, without that number being supplied. This is a support algorithm, not an algorithm for unweighted fibre counts when the zero locus is hidden.

[Proof](PROOF.md) · [Sources and scope](UPSTREAM.md) · [Fixed checks](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_real_projective_thresholds.py`, and `python3 -B verify_nonsplit_projective_probes.py`.
