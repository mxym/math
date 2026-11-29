# Unframed subspace transport

Given commuting rational matrices and two rational subspaces, this packet computes the full exponent fibre for equality of the entire image subspace. The method turns an unframed transport condition into unit-coset membership inside a commutative matrix algebra, then uses an off-diagonal finite étale quotient and an additive nilpotent quotient. Thus the ambient representation remains polynomial-size without forming the full Plücker exterior power.

Signed exponents for invertible generators give a single affine lattice in deterministic polynomial bit time. Nonnegative exponents with singular generators are split into bounded transient and invertible strata; the full problem is polynomial time for a fixed generator count. For variable count the decision problem is NP-complete even with fixed lines in dimension two and strictly positive symmetric stochastic generators of spectral ratio greater than one half.

Read PROOF.md and UPSTREAM.md for the exact scope and attribution. The exact, finite, standard-library checks are:

    python3 check_split_transport.py
    python3 check_tensor_and_singular.py

They test the quotient formulas, nilpotent logarithm, singular truncation, and the fixed-endpoint reduction, not performance on arbitrary inputs.
