# Finite exact verification

```text
$ python3 verify_graded_shape.py
graded Jordan support/volume equalities: 30 lengths
higher-moment boundary hole: exact fractional lift, lattice witness, no binary word
$ python3 verify_correction_bank.py
exact finite coset bank: 400 residue pairs
binary rounding-and-repair words: 72; nontrivial coset repairs: 72
```

The shape checker compares exact binary supports with the known integer interval for each cardinality, and compares the continuous volumes by a separate determinant sum. The third-moment example verifies an actual missing lattice point at finite length.

The correction checker models a two-dimensional shear, with two Prouhet colours and a stepped lattice of index 20 after the shared block operator. Its wide alphabet has width two; for this size-two Jordan fixture the full interval at a fixed cardinality can be used directly, rather than the theorem's sufficient general cyclic inset. It checks all 400 residue pairs modulo 20 and combines a nontrivial coset representative, an exact steppable correction word, and two rounded fractional choices into the prescribed observation, with disjoint positions throughout. These are finite checks of mechanisms, not numerical estimates of an asymptotic boundary rate.

Run `sha256sum -c SHA256SUMS` to verify all six payloads. Both scripts use only the standard library.
