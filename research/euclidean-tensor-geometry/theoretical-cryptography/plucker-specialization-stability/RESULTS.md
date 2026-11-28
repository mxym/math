# Exact finite checks

Run with Python 3's standard library:

```sh
python3 verify_degeneration_curves.py
python3 verify_stable_frames.py
```

The first checks the degree-two curve and its exact periodic content, the primitive orthogonal lattice in that example, and degree-at-most-three integer representations in the cubic field after denominator compression. It also tests finite simple-root lifts against actual numerical gcds. Expected stdout:

```text
exact curve specializations: 441 ; bounded-degree representations: 100
primes with simple roots and lifted valuation panels: 6 60
```

The second uses an independent stable rank-two frame with two parameters. It checks rational coordinate-lattice integrality against the claimed congruence, varying finite-index factors and the exact Euclidean covolume identity. A separate finite CRT panel checks the product of the two local exponent counts within a specified residue. Expected stdout:

```text
stable planes, q-square coordinate tests, covolume identities: 1155 41580 1155
conditional CRT residues, valuation labels, translated boxes: 1296 9 3
```

These checks are exact finite illustrations, not substitutes for the existence, curve avoidance or sieve arguments.
