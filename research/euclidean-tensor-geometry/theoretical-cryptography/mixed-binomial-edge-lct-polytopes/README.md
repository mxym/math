# Mixed log canonical polytopes of generalized binomial edge ideals

On a common \(m\)-row matrix of variables, take any list of generalized binomial edge ideals, with arbitrary overlap among their edge sets. Their entire characteristic-zero mixed log canonical region is a projection of a capacity-constrained graphic-matroid polytope. Each edge can split its mass among eligible labels, but cannot count the same mass twice. The result includes deterministic polynomial-bit-time queries and exact unequal-precision point counts over all finite commutative chain rings.

A two-color tree already has a weighted boundary not determined by marginal or color-subset maxima. For \(m\ge3\) the mixed polytope's vertices are half-integral, and the one-ideal threshold has reduced denominator one or two, both sharp. The rank-three case requires a contraction of disjoint active triangle constraints; in rank two every denominator occurs by the separate LaClair dossier. No \(F\)-thresholds are computed.

Replay with Python 3, standard library only:

```sh
sha256sum -c SHA256SUMS
python3 verify_mixed_precision.py
python3 verify_mixed_polytope.py
```

The checks compare against raw minors in independent truncated rings and independently enumerate exact rational LP vertices and triangle contraction data; see [RESULTS.txt](RESULTS.txt).
