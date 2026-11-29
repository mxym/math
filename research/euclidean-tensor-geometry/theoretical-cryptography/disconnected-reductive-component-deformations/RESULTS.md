# Exact finite checks

`python3 verify_disconnected_examples.py`

```text
SL2 component actions, order/derived/extendible invariants/linear: (96, 24, 1, 4) (96, 12, 2, 8)
central torus twists, order/derived/linear: [(8, 2, 4), (54, 3, 18), (500, 5, 100), (2058, 7, 294)]
torus normalizer element orders, mixed/split: [(1, 2, 4, 4), (1, 2, 2, 2)]
```

This program enumerates the mixed and split SL2 semidirect-product matrix groups and their full commutator-generated subgroups. It counts invariant kernel characters that kill the derived subgroup, checks four versus eight linear characters, tests central torus twists in four characteristics, and distinguishes the element-order spectra of C4 and C2 × C2.

`python3 verify_component_cocycles.py`

```text
extended normalizer over W2(F4), exhaustive phase / nonconstant units: (16384, 2048)
actual additive component cocycles, SL2 / GL2: (144, 1728) (144, 1728)
C2^2 central deformation states / nonliftable homomorphisms / gauge checks: (16, 4, 128)
```

This independently compares actual matrix multiplication and the stated phases in a rank-three extended normalizer over W2(F4), where there is both a nonconstant tester and nontrivial Teichmüller action and section factors. It also computes the relative multiplication cocycle in SL2 and GL2 in two ways, checks its additive identity on all triples, verifies the inner coboundary when the adjoint direction is liftable in GL2, and enumerates cocycles and gauge changes for a central component example. Its seeded finite check uses exact arithmetic, not approximate tests.
