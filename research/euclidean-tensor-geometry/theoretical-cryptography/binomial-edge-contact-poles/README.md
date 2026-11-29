# Optimal faces, jet components, and local contact poles

For a fixed graph, arbitrary row count, marked residue directions, and any unequal edge-precision ray, a rational polyhedral minimizing set determines a second invariant \(\delta\). It gives a sharp \(N^\delta\) factor in the actual fixed-residue count over every finite chain-ring model with fixed residue size. The positive real pole has order \(\delta+1\). The same faces govern the number of highest-dimensional geometric jet components meeting the residue point, but actual fixed-residue profiles and component closures are not identified.

A two-edge path changes pole order while its log canonical threshold stays fixed. The earlier planar subcubic graph family now gives exact jet dimensions at every integer scale and realizes every exact defect period \(k\ge2\).

```sh
sha256sum -c SHA256SUMS
python3 verify_faces_and_residue.py
python3 verify_exact_periods.py
```

Both checks use Python 3 and its standard library. See the [proof](PROOF.md), [source notes](UPSTREAM.md), and [exact results](RESULTS.txt).
