# Exact power relations in fixed number fields and cyclotomic layers

An exact, deterministic polynomial-bit algorithm computes all power relations on an explicit list of radicands. It works in the fixed field itself, over its full cyclotomic compositum by one matrix for all exponents, and over a prescribed finite cyclotomic layer with binary \(m\mid M\). It uses no variable prime factorization. The finite-layer result returns the relative degree and the full Galois-group structure with labelled relation lattice. The absolute degree still has an Euler totient factor.

- [Main proof and exact scope](PROOF.md)
- [Rational square descent and finite-defect appendix](SQUARE-DESCENT.md)
- [Prior work and precise distinctions](UPSTREAM.md)
- [Component and worked-example replays](RESULTS.txt)

Python 3.9 or newer, standard library only:

    sha256sum -c SHA256SUMS
    python3 verify_finite_layer.py
    python3 verify_canonical_inertia.py
    python3 verify_ideal_host.py
    python3 verify_relative_descent.py

The checkers are exact component and example comparisons, not a general local or global field arithmetic package. Fixed-field preprocessing and finite-layer computability in the literature are distinguished in the proof. No result is asserted about factoring general integers or any deployed object.
