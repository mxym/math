# Weighted cyclotomic independence without expanding divisors

This note gives an exact test for the weighted independence question in Amou and Väänänen's accepted manuscript. It works for arbitrary finite sets of cyclotomic stretch and order indices and any common positive integer weight. With the factorizations of the order indices supplied, the rank and relation lattice are computable in deterministic polynomial bit time, without enumerating the divisors. A single polynomial screens all exceptional weights at once.

The same fold resolves Bundschuh and Väänänen's unstretched Problem 1.4: independence fails for the full individually transcendental family at every composite radix. The note gives a larger explicit transcendence basis and all Laurent relations, not just the counterexample. [PROOF.md](PROOF.md) shows the precise scopes, and [UPSTREAM.md](UPSTREAM.md) records the two original questions separately from classical input theorems.

The finite checks require Python 3.8 or later, with no packages:

```sh
python3 -B check_compressed_gram.py
python3 -B check_weighted_gauges.py
sha256sum -c SHA256SUMS
```

[RESULTS.txt](RESULTS.txt) records exact output. The replays compare the compressed Gram coefficients against direct squarefree divisors, check independently by rational Padé recovery, and test specialization and full-family relations. They do not replace the asymptotic proof.
