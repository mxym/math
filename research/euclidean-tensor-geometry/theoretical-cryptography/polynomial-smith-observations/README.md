# Polynomial Smith observations at a scalar depth

Let a hidden chain-ring matrix be a scalar multiple of an irreducible-residue companion. Only the Smith exponents of scalar polynomial evaluations are observable.

- The complete observation determines exactly the companion polynomial modulo `π^max(0,e−hn)`, and no higher coefficient precision.
- With distinct degree-`n` residue labels, the exact adaptive capacity obeys `c[j+1]=c[j]+floor(e*c[j]/(hn*c[j]+1))`. Every budget has a matching minimax randomized success probability, with an exact degree-capped variant.
- In the first informative band, general probes become longest-common-prefix probes on a regular lift trie, with a residue miss branch. Its exact capacities are cumulative bounded-digit counts. The single-known-residue band is two levels wider; concrete product probes show where the one-prefix reduction ceases to apply.
- For arbitrary matrices, polynomial Smith observations determine residual similarity at the same first informative depth, except for an explicit two-dimensional binary case.

See PROOF.md for the model, all statements, and proofs, UPSTREAM.md for primary sources and scope, and RESULTS.md for exact replay. These are abstract finite-algebra query results. They are not an implementation, application, or complexity theorem for explicit general matrix input.

Replay with Python 3.10 or later, without packages:
```sh
sha256sum -c SHA256SUMS
python3 -B verify_chain_ring_observations.py
python3 -B verify_adaptive_capacities.py
```
