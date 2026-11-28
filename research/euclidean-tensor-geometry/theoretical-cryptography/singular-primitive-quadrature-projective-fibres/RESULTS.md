# Exact finite checks

Run with Python 3:

    python3 -B check_sheared_rays.py
    python3 -B check_fibre_moments.py

Expected stdout:

    sheared panels / lattice points / rays / rank cuts / weighted inversions / nonambient primitives: 18 5864 5312 378 108 1262
    boxes / joint atoms / exact moments / huge-axis offsets / dyadic shells / weighted panels / weighted rays: 20 347 60 45 15 20 1120

The first script enumerates exact integer triangular lattices with shear, groups by ambient oriented rays, and independently checks primitivity in the lattice basis (including primitive vectors with ambient nontrivial content). It then validates adapted flat rank cutoffs and weighted Möbius inversion. The second compares direct divisor-labelled fibres with a shell count over the Möbius function, checks arbitrary-rank moment identities in finite boxes, constructs enormous exact axis-offset examples without enumerating their points, verifies dyadic surplus after any codimension-one flat inside the fast directions, and compares the two entropy expressions for unequal rational weights using the formal logarithms of primes. The checks are all exact, and do not replace the asymptotic proof.

