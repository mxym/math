# Exact observed directions in directed nilpotent growth

For a strongly connected directed graph labelled in a torsion-free nilpotent group, impose a prescribed value of an integer abelian observation that includes the clock. This result counts distinct group products, not walks.

Inside the projected cycle-mean polytope, the count along every compatible lattice fibre has a positive relative Carnot-volume leading coefficient, uniformly on compact sets, with an effective exponent for the power saving. Full relative-interior lattice filling uses the same time-only reserve for every observation, rather than a new reserve adapted to each integer target.

For each fixed rational direction on a wall, a finite critical-graph reduction finds the exact graph relevant to that direction. It either rejects all positive lengths or gives one eventual arithmetic progression and its own intrinsic growth exponent and leading coefficient. A direction can lie on the initial cycle polytope's face and still be absent for the chosen root; a second pruning can be essential.

PROOF.md contains the observation theorem. CLOCK-BASE.md is the exact frozen proof of the underlying single-clock theorem, copied to make this package self-contained. Neither general moving boundary layers nor nonlinear projection fibres are claimed.

Reproduce the exact checks using standard-library Python 3:

    python3 -B verify_walls.py
    python3 -B verify_transport.py
