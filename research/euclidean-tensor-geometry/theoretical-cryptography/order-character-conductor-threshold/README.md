# The conductor threshold for counting characters of integer orders

Count the unital maps \(A\to\mathbb Z/p^k\mathbb Z\) where the input gives the order and its embedding. Let \(c\) be the local conductor exponent, the least \(j\) for which \(p^j\) times the supplied normalization lies in the order at \(p\).

- For split orders \(A\subset\mathbb Z^D\), exact counting is deterministic polynomial bit time at \(k\ge2c\). At equality, coordinate evaluations can merge and are counted only once at that precision. Above equality the count is the stable sum of \(D\) derivation-fibre sizes.
- This complexity cutoff is sharp: for each fixed prime and each fixed \(c\ge2\), the single preceding precision \(2c-1\) is already #P-complete under a single-call metric reduction for explicit split orders of conductor exactly \(c\). The examples use an independent-set count whose multiplicative factor is exactly known.
- With a supplied normalization that need not be split, all levels \(k\ge2c+2\) admit a stable polynomial-bit computation using only the \(\mathbb Q_p\) factors. The algorithm computes their total contribution without opening their individual residue factors. A ramified quadratic example shows that this stable formula cannot be moved to \(2c+1\) in general.

The algorithms do not compute a missing normalization. They need only conductor precision after it is supplied, even if \(k\) is given in binary. This concerns unmarked integer-order character counts.

See [PROOF.md](PROOF.md) for the full proofs and [UPSTREAM.md](UPSTREAM.md) for approximation, modular root counting and graph-counting context.

```sh
python3 -B verify_stable_fibres.py
python3 -B verify_graph_orders.py
sha256sum -c SHA256SUMS
```

The exact synthetic replays check separate proof components, not a generic software implementation. See [RESULTS.txt](RESULTS.txt).
