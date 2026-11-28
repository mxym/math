# Exact finite checks

Run these dependency-free standard-library scripts with Python 3. They are finite sanity checks, not substitutes for the proof.

```sh
python3 verify_gap_coordinates.py
python3 verify_ideal_shear.py
```

`verify_gap_coordinates.py`: exact rational positive and negative powers, 1–4 jet coefficients, varying starts and arbitrary numbers of blocks. It checks the block relation, both inverse formulas in (3), integrality and violations in denominator ideals, and primitive scalar examples. Expected stdout:

```text
rational block panels: 336 ; exact inverse halves: 4288 ; denominator perturbations: 1426
exhaustive gap tuples: 29160 ; primitive scalar generators: 336
```

`verify_ideal_shear.py`: uses exact `Q(sqrt(5))` arithmetic and comparisons, with no floating point, on both orientations of the expanding and contracting places and three powers of a quadratic unit. It checks matching of the dominant jets, integrality of the shear and its inverse, weighted norm comparisons, a unit balancing panel, and the neutral repeated-root lower-bound inequality. Expected stdout:

```text
integral two-embedding shears: 864 ; recursive levels: 2160 ; exact jet norm panels: 1728
unit balancing panels: 216 ; neutral obstruction tests: 7800
```
