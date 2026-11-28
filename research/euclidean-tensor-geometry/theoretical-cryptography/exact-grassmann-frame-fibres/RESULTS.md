# Exact finite checks

Run with Python 3:

    python3 -B check_frame_fibres.py
    python3 -B check_embedded_sublattices.py
    python3 -B check_tail_scales.py

Expected stdout:

    frame panels / full-rank frames / planes / coefficient cross-checks / moments / Smith split: 6 27528 904 98 18 2
    row residues / residue lattices / inclusions / bounded frames / embedded lattices / packing / rank-one panels / atoms: 4889 26 286 131616 92 92 18 54
    graph-plane capacities / frame panels / sampled macro tests / ray panels / exact thresholds: 6 36 3 18 324

The first script groups physical frames by primitive Plücker coordinates in cubical and octahedral windows, then checks selected fibre sizes independently by rational coefficient enumeration and integral membership. It checks the exact finite size-biased moment identity and a fixed pair of unequal fibre counts with identical Smith data. The second script groups all small finite-residue and bounded-integer row samples by their actual Hermite sublattices, tests containment probabilities and the packing bound, and compares the rank-one moment sums with a completely independent Möbius shell count. The third script computes exact rational sectional areas and normalized frame counts for selected rational graph planes, including coincident maximal-scale atom capacities; it checks rational finite error bands and nonatom cutoffs there, and independently verifies all finite rank-one moving-threshold identities on its fixtures. These exact checks do not substitute for the asymptotic proof or the cited equidistribution theorem.
