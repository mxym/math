# Finite certificates for additive fibres of matrix paths

Two finite directed paths with equal additive observations and unequal outputs have polynomial-bit positive path certificates. The matrices may be singular, and outputs may be endpoint-dependent linear projections of the products. The coNP-completeness theorem includes the second Taylor jet over the rationals; it also treats finite-field labels and additive congruence coordinates. Ordinary path lengths can be exponential.

Read `PROOF.md` and `UPSTREAM.md`. Run the two exact standard-library fixtures:

    python -B check_directed_switches_and_cycles.py
    python -B check_ray_tensor_certificates.py

Their concatenated output is `RESULTS.txt`. This is a statement about individual accepting paths, not sums over paths.
