# Finite reproducibility checks

Run in this directory with Python 3 and its standard library:

    python3 check_farey.py
    python3 check_angular.py

Exact stdout, respectively:

    Farey cells=5565; floor counts=422308; exact widths=16695
    stopping panels=16; selected cells=2454; covered probes=22860

    bounded-mesh panels=102; gap bounds=31843
    mixed panels=25; coarse cells=330; fine cells=2022; tail terms=17672

The first script compares the determinant-one parametrization to direct floor differences, and the geometric cell diameter to a separate closed sum of periodic floor blocks at rational endpoints. It verifies disjoint stopping cells, reciprocal-square cost and coverage of independent Farey probes. The second uses rational continued-fraction proxies with depth strictly below their denominator, compares exact orbit spacings for bounded-type test prefixes, and reconstructs the two-depth partition from integer modular orbits. It checks the number of each depth of cell, true concatenation at the angular cut, and the geometric tail diameter bound using scaled integer weights. These are independent finite checks of different parts of the argument, not numerical approximations to a Hausdorff measure.
