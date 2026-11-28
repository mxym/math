# Two exact finite replays

Run, with Python 3.9 or later:

```sh
python3 verify_type_cones.py
python3 verify_prime_witnesses.py
```

Outputs:

```text
chamber decomposition/normalization panels, remainders, directions: 42 30912 672
cold exact dual/critical tests and target heights: 22201 3
```

```text
two-prime witness panels, words, occupancies, union and incidence: 4 20 11 955 990
same exponent vectors, feasibility-boundary finite panels: 54
```

The planar checker tests exact floor-subtraction remainders against integer evaluation, and compares the support functions of normalized points with the normalized integer-hull vertices on randomly chosen integer directions. It separately verifies the cold example's dual inequality on a finite lattice and three exact interpolation fractions. The other checker enumerates prime-divisibility witnesses and all points in small boxes, including a fixed zero-height third side. Its finite examples separate overlapping witnesses from their union and check the deterministic feasibility-boundary effect. None of these tests is a numerical estimate of the logarithmic asymptotic.
