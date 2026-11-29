# Polyhedral positivity densities

This packet studies the exact arithmetic of the positive-term density of an integer or rational linear recurrence. Polyhedral-in-phase means that each actual connected leading phase profile changes sign only on finitely many character hyperplanes. The cut rank is the largest dimension of the span of the true cut normals in any component.

The values at cut rank at most d are exactly the values in [0,1] of rational polynomials of degree at most d in normalized angles of algebraic unit-circle points. A forward reduction recognizes the class and computes such a presentation. An inverse reduction at an interior value constructs a simple integer recurrence without assuming an oracle for nonlinear angle equalities. The proof gives an exact endpoint-product test at rank one and an unconditional strict rank-two step by six exponentials. The four-exponentials connection is explicitly conditional and restricted; no arbitrary density comparison algorithm is claimed.

Read PROOF.md for the mathematics and UPSTREAM.md for overlap with the phase-density literature. The finite checks use only Python 3 standard libraries:

    python3 check_toric_volumes.py
    python3 check_angle_synthesis.py

The two checks test exact rational chamber geometry, periodic orientation, inverse mixtures, and one integer trace example. They do not empirically decide any transcendence question or replace the proofs.
