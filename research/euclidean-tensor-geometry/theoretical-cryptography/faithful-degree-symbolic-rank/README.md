# The commutative symbolic-rank boundary of faithful specialization

For explicit normalized nilpotent rational matrix groups, deciding the least faithful specialization degree threshold is polynomial-time many-one equivalent to commutative symbolic determinant identity testing. The reverse reduction already uses commuting square-zero integer polynomial generators. The upper reduction does not need a spectral field or a number-field sample. A separate observation gives bounded-size Eisenstein samples when the group is wholly unipotent.

Run the two standard-library fixtures in lexicographic filename order:

    python -B check_affine_pencil_reductions.py
    python -B check_hermite_and_eisenstein.py

The exact output is `RESULTS.txt`. See `PROOF.md` and `UPSTREAM.md` for hypotheses, source comparisons, and the distinction from noncommutative rank.
