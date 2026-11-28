# Exact field degrees for kernel-free rational projective lifts

PROOF.md determines whether a finite rational projective group in fixed coordinates has a genuine linear section and computes the least degree of a coefficient field admitting one, both without and with a Galois requirement. It differs from lifting the same group with a nontrivial scalar kernel. The input invariant is the abelianization of the real normalized lift, its distinguished sign element, and the actual magnitude map. The algorithm uses only dyadic character parity and cyclotomic intersections, with a documented binary bit-complexity bound for that abelian input.

Replay with Python 3.10 or later:

    sha256sum -c SHA256SUMS
    python3 verify_character_fields.py
    python3 verify_parity_and_tensor.py

RESULTS.txt records the outputs. The first checker directly takes stabilizers of finite cyclotomic-radical Galois actions; the second independently compares visible parity to direct homomorphisms and verifies the rational tensor example by exact Gaussian arithmetic. These finite checks do not replace the proofs.
