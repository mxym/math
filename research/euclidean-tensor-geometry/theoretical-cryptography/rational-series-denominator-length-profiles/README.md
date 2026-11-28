# Exact least-common-denominator profiles for rational series

For an explicit rational weighted automaton, let D_n be the least common denominator of every scalar observation on words of length at most n. This note gives a deterministic polynomial-bit, factorization-free algorithm returning D_n in compressed exact form for n given in binary. The matrices can fail to commute. It also proves an effective eventual integer geometric quotient D_(n+H)/D_n, and gives a family whose least eventual period is exponential in the input bit length.

A rational length clock reduces each local slope comparison at once to localized integrality. A small fixed modulus then retains every normalized denominator correction, and powers of matrix **modules** give the exact residual by binary doubling. The scalar observation matters: the radius is that of a minimized Hankel realization, and a short padding argument handles missing exact-length coefficients. Different primes may use different maximizing words. This is neither a largest single-word observation nor an integer-factorization algorithm.

See [PROOF.md](PROOF.md) for the result and its local lemma, [UPSTREAM.md](UPSTREAM.md) for attribution, and [RESULTS.md](RESULTS.md) for finite controls. Proof algorithms are not supplied as a general implementation. Replay requires only Python 3:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_module_power.py
python3 -B verify_denom_fixtures.py
```
