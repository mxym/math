# Exact replay

Both Python 3 checkers returned exit code zero:

```text
synchronized lift panels: 240 ; tensor entries: 97200 ; exact contractions: 2400
scalar identity span closures: 448 ; finite-image cases: 109
actual repeated context seams: 240 ; affine stream panels: 1920 ; decorated path products: 88656
exact number-field periodicity patterns: 8 ; visible infinite stream pairs: 3
F2(t) periodicity panels: 80 ; reduced trace matrix-unit pairs: 4 ; finite prime-span values: 16
positive-characteristic distinct-image rank panels: 84
```

The synchronized-lift checker compares contractions of genuinely composed lifted matrices to direct matrix powers and checks compact scalar reachable/context spans. The second checks actual repeated branching splices, number-field periodicity cases, and the positive-characteristic changes over an infinite function field: vanishing ordinary doubled traces versus the reduced block pairing, finite additive span over the prime field, and exact distinct-value rank. Small fixtures use their exact local exponents; they do not attempt the entire universal dimension enlargement.
