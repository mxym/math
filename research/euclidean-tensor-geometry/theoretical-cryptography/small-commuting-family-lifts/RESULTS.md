# Exact replay

`verify_two_chain_fibres.py` writes every linearized two-minor in monomial coordinates and computes an independent finite-field rank. It also exhausts selected complete tiny fibres, multiplying whole candidate matrices over both mixed and equal characteristic length-two coefficient rings before testing the two-minors.

```text
all-minor rank cases / full thick fibres / thick matrices: 2097 26 38372
characteristic-two and odd row exponents: 19 18
PASS determinantal lift fibres
```

`verify_small_dimension_lifts.py` does not use the determinantal formula or the first checker. It builds special-stratum fixtures in matrix dimension six, changes their basis and generator coordinates, solves the full affine system for all commutator corrections, and checks all resulting lifted commutators by direct multiplication modulo p squared. Fixtures cover top, middle, and bottom one-dimensional grades, singular common-kernel and invertible first-map cases, both long-block cases, scalar restriction from a quadratic field, and the six-dimensional two-generated cyclic algebra. The deterministic samples do not claim to exhaust all six-dimensional tuples.

```text
fixture counts by mechanism: (('U0', 48), ('U1', 48), ('U2', 48), ('bottom', 48), ('cyclic2', 48), ('extension', 48), ('kernel', 48), ('long0', 48), ('long1', 48), ('middle', 48), ('top', 48))
exact mixed-characteristic lifts / nonzero naive defects: 528 521
PASS direct small-matrix replay
```
