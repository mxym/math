# Commuting power transport of full rational lattices

The observed object is a full-rank Z-lattice in a rational vector space. We give entire exponent fibres for interpreting matrix powers as exact transport of these lattices, not equality of their rational spans or isometry.

For a single matrix, nonunit spectrum entails a factorization-free polynomial numeric time window. For a variable-size commuting family of unit-spectrum matrices, a common invariant lattice reduces equality to a finite submodule transporter. Its full affine exponent lattice is computed in expected polynomial time relative to a supplied modulus factorization and an abstract finite-field power oracle whose answer includes the period. The finite Artin calculation uses a local Nakayama unit test and a finite additive filtration for all primary exponents. Commuting unipotent families are treated unconditionally in deterministic polynomial time over one unfactored modulus. A formal finite-field power equation conversely embeds in the single unimodular matrix case.

The checks below use only Python 3 standard libraries and exact small algebra examples. They do not implement the semisimple oracle or use external systems.

    python3 check_artin_transport.py
    python3 check_filtration_lift.py

Read PROOF.md for exact hypotheses and UPSTREAM.md for overlap with established results.
