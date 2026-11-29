# Exact algebraicity and degrees of weighted Hahn Frobenius rays

For a finite collection of primitive negative Frobenius rays, an arbitrary nonzero Hahn-weighted sum is algebraic precisely when every coefficient stream admits an eventual Frobenius-twisted linear recurrence. No disjointness of the rays' exponent quotient classes is required. The least common recurrence gives the exact unweighted minimal polynomial. General weighted degrees are determined by independent separable character spaces and a purely inseparable prefix, including cancellations at the deepest prefix. Finite-field streams with explicit ordinary linear generators give exact deterministic polynomial-bit calculations, even when the degrees are exponentially large as integers.

See [PROOF.md](PROOF.md) for all hypotheses and [UPSTREAM.md](UPSTREAM.md) for the classical one-ray, Ore polynomial, and Artin–Schreier antecedents. The result does not decide algebraicity on arbitrary wild Hahn supports.

Replay with Python 3 and the standard library:

```sh
python3 check_twisted_streams.py
python3 check_weighted_rays.py
sha256sum -c SHA256SUMS
```

[RESULTS.txt](RESULTS.txt) records exact checks against full eventual state cycles, prefix repair, finite translation spaces, literal Ore remainders, and exact overlapping exponent panels.
