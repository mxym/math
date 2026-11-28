# Canonical words in weighted finite-state fibres

For every fixed deterministic finite graph, simultaneous additive constraints with arbitrary binary integer edge weights admit polynomial-bit-time emptiness, lexicographic minima and maxima, uniqueness, and a compressed immediate successor at a binary horizon. The output represents a possibly exponential-length word by short fixed pieces and binary powers of closed walks. The first K words take time polynomial in the numerical value K, not in log K.

The central reduction retains the **least spelling for each exact transition count** by normalizing local departure queues. The resulting bounded language is compiled once; weights enter only fixed-variable integer feasibility. See [the proof](PROOF.md), [source comparison](UPSTREAM.md) and [replay details](RESULTS.md). The scripts check the combinatorics and symbolic boundary cases; they are not implementations of Presburger elimination or general fixed-variable ILP.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_small_paths.py
python3 -B verify_symbolic.py
```
