# Exact replay

`verify_chain_ring_observations.py` builds actual companion matrices and evaluates by matrix Horner multiplication over both Z/p^eZ and F_p[π]/π^e (p=2,3). It applies Smith pivot elimination and independently compares the scalar remainder in the quotient. It tests prescribed tail assignments, observable lift precision, full prefix probes, normalized nonmonic probes matched against a finite catalogue of centers, and product probes beyond the range of the one-prefix reduction. Randomized fixtures have a fixed seed; these are exact finite checks, not an empirical substitute for the general proofs.

```text
Smith matrices / assigned outcomes / lift precision: 944 258 916
prefix evaluations / beyond-band product evaluations: 18432 130
PASS ring replay
```

`verify_adaptive_capacities.py` does not import or reuse the ring checker. It enumerates integer partition shapes and admissible defaults, calculates maximum leaf counts by direct finite decisions, then exhausts fully labeled prefix partitions on specified small candidate trees. It also obtains the six binary 2×2 and fourteen binary 3×3 similarity classes by direct conjugation with all invertible matrices, comparing them against field rank data without taking the primary decomposition on faith.

```text
partitions considered / exact pool capacities: 121950 37800
prefix tuple sizes / tested budgets / memoized trees: 245 59 9453
direct similarity classes / GL size / total matrices: (6, 6, 16) (14, 168, 512)
PASS decision-tree replay
```
