# Exact replay results

Python 3.8+ standard library, no network needed.

## verify_protected_directions.py

    protected square-box witnesses 195; irrational simplex witnesses 318
    effective irrational-rotation CRT windows 9; obstructed corner offsets 384

The first fixture checks total degree four for the direction
resultant, congruence protection, and all budget inequalities
in a box not containing the origin. The cubic fixture uses an
irrational maximizer of the leading form on a simplex; its
normalized objective comparisons are exact integer comparisons.
The last fixture constructs both CRT residues, rounds the
irrational rotation through a Pell denominator, and checks every
forbidden corner offset in each of nine growing windows.

## verify_number_field_ideals.py

    quadratic ideal quotient checks 2601; larger than fixed ideal norm 1301
    protected quadratic line checks 2464; inner rounding 49; exhaustive points 51009

A lattice-minor index calculation is independently compared
with the finite ideal image modulo 4. The fixed ideal is
nonprincipal. The script also checks the specialized resultant,
protected progression, and the actual reduced height on all
small budget-square points.

These are finite checks of the arithmetic and geometry of the
witnesses, not evidence used in place of the proofs.
