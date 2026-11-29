# Translation stabilizers and full centralizers

A polynomial or rational function in commuting primitive elements of an arbitrary trace algebra has exactly the same centralizer as a finite list of primitive probes obtained from its additive translation subgroup scheme. This holds in the full ambient trace algebra (not the full division-ring centralizer), over every field, with no disjoint-support or perfectness hypothesis. The proof uses a right-module PBW filtration, independent parameter coefficients, and the absence of finite nonfixed inner orbits. It also treats arbitrary left/right multiplier polynomials with the stated additive-ideal criterion.

- PROOF.md contains complete proofs and limitations.
- UPSTREAM.md identifies old inputs versus the transfer result.
- check_coefficient_ideals.py verifies small exact Gröbner and tower examples.
- check_ambient_commutators.py verifies exact finite lengths in genuinely interacting trace algebras.
- RESULTS.txt gives complete replay stdout.

Run `bash replay.sh`. Python 3 (standard library) and sha256sum are sufficient. The checks test the mathematical statements, and are not inputs to their proof.
