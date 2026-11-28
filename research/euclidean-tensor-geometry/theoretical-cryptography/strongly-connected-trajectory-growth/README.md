# Fixed-length observation growth on strongly connected graphs

An edge carries a rational vector and its contribution at time (j) is multiplied by (T^j). If the nonzero eigenvalues of (T) are roots of unity, the number of distinct observations of length (n) between specified endpoints is (Theta(n^J)) on admissible lengths.

The exponent depends on the graph: based loops of equal length determine a smaller visible space. A twisted vertex potential removes the remaining label directions. A reverse synchronized-pair span algorithm computes the exponent in polynomial bit time without building the potentially enormous phase-block graph used in the proof.

See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). This is an asymptotic count of distinct observations, not a word count or a claim about inversion, limiting densities, or non-strongly-connected graphs.

Replay with only Python's standard library:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_pair_spaces.py
python3 -B verify_twisted_drift.py
```
