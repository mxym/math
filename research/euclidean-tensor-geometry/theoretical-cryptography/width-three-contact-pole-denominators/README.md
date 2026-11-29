# Unbounded positive pole denominators at width three

Primitive columns in three rows, full wedge marks, one common lower threshold \(L\), and zero guards. For every \(m\ge2\), a constructible fixed primal-width-three mask has a genuine pole \(T=q^\rho\) with reduced exponent denominator exactly \(2^m\) at every sufficiently large residue size. A one-module feedback has denominator three. These need not be the leading poles.

The core construction puts \(2a_i+a_{i+1}\le L\) on a supporting face of the **actual** capped angular profile. A path exposes its simultaneous equalities; a positive independently weighted series exposes the corresponding pole. A nonvanishing specialization using ordinary pendant tests turns it into an actual pole of an unweighted contact probability.

The result concerns primitive columns and finite fixed masks. It is not an assertion about masks without zero guards, every pole, or the order of the first positive pole. The module count is linear in \(m\); the effective specialization can add many leaves.

## Replay

```sh
sha256sum -c SHA256SUMS
python3 verify_guarded_tests.py
python3 verify_exposed_chains.py
```

Both checks use only Python 3's standard library. The first checks the two tests over whole finite quotients. The second checks literal witness columns, bag coverage, discrete exposure, denominator protection, and the Vandermonde mechanism. The proof, not finite simulation, establishes the pole and effective specialization.
