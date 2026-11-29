# Binomial edge ideals: LaClair's equality and all reduced denominators

The [proof](PROOF.md) resolves both items of Adam LaClair's Conjecture 1.3 about finite simple graphs. The log canonical threshold of the binomial edge ideal equals LaClair's rational path-packing LP value for every graph. The dyadic-valued assertion fails: a specified simple graph on ten vertices has exact value \(26/3\). Three forests and one vertex-weight vector give a short certificate with no optimization software. A second construction realizes every reduced denominator on connected planar graphs of maximum degree three and treewidth at most two.

The proof computes every jet valuation stratum by counting compatible projective directions on nested component graphs. It also gives an exact solution count for any finite commutative chain ring, including equal characteristic, mixed characteristic and ramified examples, and a deterministic polynomial-bit-time algorithm for the rational threshold. It does not identify positive-characteristic \(F\)-thresholds.

Replay with Python 3, standard library only:

```sh
sha256sum -c SHA256SUMS
python3 verify_chain_ring_counts.py
python3 verify_forest_thresholds.py
```

[RESULTS.txt](RESULTS.txt) gives the exact expected outputs. The first script directly evaluates all edge determinants on small column tuples; the second independently enumerates forests and checks the exact rational certificates. See [UPSTREAM.md](UPSTREAM.md) for original problem and proof-tool locations.
