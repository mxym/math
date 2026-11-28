# Exact finite verification

Both scripts use only the Python standard library. Run `python3 -B verify_lifts.py` and `python3 -B verify_obstructions.py`.

```
36 exact windows and roundings; 139 local masks; moves 351/120/667/17 PASS
7 exact phase criteria; 102 rank-one rare obstructions PASS
```

The first script checks local span, constructs the three kinds of corrected relations in rational quotient coordinates, checks absolute zero observation and full real-kernel rank, and checks exact preservation by integer rounding. The move counts are local kernel / adjacent transfer / same-phase / phase-total. Four algebras include a rational nonintegral root, a repeated torsion root, mixed fourth-root phases with a nonzero phase-total kernel, and a reduced fourth-root algebra; samples include very sparse individual phases within maximum gap two.

The second script independently uses spectral and jet coordinates. It checks the finite phase criterion for seven algebras and verifies the exact rank-one projected rare relation for exponentially growing and both first- and second-order unipotent examples. Together these are finite arithmetic checks, not evidence for an unproved zero bound or an estimate of the covering radius in general. The uniform statement is established by PROOF.md.
