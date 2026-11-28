# Exact independent replays

```text
raw weighted filtration cuts 659; rank-four models 40
validated actual DAG nodes 189; earliest scalar failures 176; rank-one composite jumps 3
```

The first checker implements the greedy true-node and filtered tensor algorithm via exact integer gcd row operations, then checks its module at every small budget against a separate raw node-count dynamic enumeration and exhaustive small-ring spans. It includes zero-cost symbols, composite moduli, minimum-readout-witness tests, and rank-one mod 8 with three strict increases, the last at an 81-bit cost.

```text
exact compiled resource sets 2672; independent-ceiling checks 1433
maximum used grammar states 823; exponential witness bits 401
```

The second independently computes sizes and resource pairs of the actual fixed-alphabet one-hot production DAGs, comparing them with direct subset enumeration, including 400-bit item sizes. It also verifies a unique exponentially large expanded size from repeated child pointers. The scripts are finite controls, not performance claims for the general HNF or Parikh algorithms.
