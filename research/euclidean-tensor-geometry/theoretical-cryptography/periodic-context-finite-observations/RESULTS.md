# Exact finite controls

Run the two Python files with no third-party packages. Reference stdout:

    $ python3 -B verify_periodic_radical_fibres.py
    periodic radical panels: 729 9119 58335 3564 1 1
    rectangular-band controls: 529 1587

The first line gives panels, actual factors checked for eventual
periodicity, completed excursions checked by direct matrix multiplication,
retained factors, and boolean witnesses that both the first and the last
windows matter. The panels use strictly triangular radicals over the
integers, with distinct integer parameters. The rectangular band
evaluations independently test its exact product law.

    $ python3 -B verify_finite_tree_observers.py
    periodic polynomial panels: 1053 536 517
    typed quotient controls: [137, 133, 42] [1, 1, 1] [2, 2, 1] 40
    finite-line radial masks: 11 1331
    finite-observer defect span: 343 79 1

The first line compares the bounded-degree cyclotomic polynomial
and a direct periodic-power test, including every allowable cyclotomic
companion of each sampled rank. The typed calculation checks how
observable duals change on exposing a hidden coordinate and verifies
one nonperiodic composition of two involutions. The finite-line
calculation verifies the consecutive-degree masks on signed radii.
The final line checks exact defects of a model with infinite raw
states and a one-dimensional finite-observer subspace.

These are exact finite sanity checks, not a proof that all matrices
or all grammars satisfy the assertions.
