# Finite exact checks

Both standard-library Python checkers replay without dependencies:

```text
$ python3 verify_residue_lattice.py
lattice covolumes: 30; exact inset lifts: 289
zero-root stripping cardinalities: 54
$ python3 verify_jet_volumes.py
real Jordan: 11 exact volume comparisons
complex Jordan: 9 exact volume comparisons
nonmonic unit: 11 exact volume comparisons
mixed expanding/Jordan: 10 exact volume comparisons
```

The first script uses fractions, polynomial long division, and gcds of maximal minors to check the growing lattice, rather than assuming its covolume. The inset tests include \(H=L+1\) and a row attaining \(L/2\) rounding error. The zero-root tests enumerate the small exact image sets independently on either side.

The second script computes continuous zonotope volumes by summing absolute determinants of power-basis remainder columns, then compares four independently evaluated jet formulas: one real double root, a pair of complex double roots, a nonmonic conjugate pair on the circle, and a real expanding root mixed with a real double unit root. The checks are finite sanity tests, not evidence in place of the uniform asymptotic proof.

`sha256sum -c SHA256SUMS` verifies all six payload files. No figures or empirical fits are used.
