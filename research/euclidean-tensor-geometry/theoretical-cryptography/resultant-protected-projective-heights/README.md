# Resultant-protected projective-height maxima

For an integral multivariable polynomial tuple over a number field,
with no nonconstant common factor, this note proves an effective
leading constant for the highest reduced projective height in any
expanding full-dimensional algebraic Minkowski polytope. The constant
separates the continuous highest-degree objective from the norm of
the fixed value ideal. A single exact-ideal point and bounded
resultants give witnesses at all large budgets rather than only a
density or a subsequence. The error saves a power of the budget.
Zero-free tuples get the full first-order saving; an irrational
corner CRT construction shows this stronger rate cannot hold in
general.

`PROOF.md` is the mathematical argument. Its arithmetic existence
input is the unconditional coprime-values tail from Poonen, not
an abc-dependent squarefree statement. `UPSTREAM.md` also records
the close prior of Bodin and Dèbes on affine slices and periodic
gcd values. The stated preprocessing is effective, not claimed
polynomial as the field, tuple, or polytope varies.

Replay from this directory with Python 3.8 or later and no
third-party packages:
    
    sha256sum -c SHA256SUMS
    python3 -B verify_protected_directions.py
    python3 -B verify_number_field_ideals.py

The two programs check finite instances by different exact
methods; they are not a proof of the asymptotic. No factoring
algorithm or application to a deployed system is claimed.
