# Two algebraic obstructions to ASS Conjecture 3 as printed

Agrawal, Saxena and Srivastava's MFCS 2016 Conjecture 3 predicts a nonzero residue with positive constant probability for a supplied dependency polynomial called nondegenerate. The printed definition only requires a nonzero term X^iY^j with i≠j. The primitive polynomial (XY−n)(X−Y) satisfies that definition but has zero Laurent restriction to XY=n. The entire tested expression is identically zero, independently of any distribution for the discrete logarithm.

A separate finite-window obstruction uses a primitive irreducible dependency whose restriction is nonzero and whose tested values are nonzero over Q. Nevertheless its residues vanish for every modulus in the prescribed finite window. This second example uses the dependence of the window on sparsity alone. It does not rule out a strengthened formulation allowing a larger window depending on the degree or coefficients.

These are statements about Conjecture 3 and the printed definition, not a factoring or discrete-log method or a claim about algorithm performance. Run `sha256sum -c SHA256SUMS`, `python3 -B verify_laurent_identity.py`, and `python3 -B verify_finite_window.py`. The fixed arithmetic checks use only standard Python.
