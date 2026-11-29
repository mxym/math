# Primitive-word runs

[Proof](PROOF.md) gives a unique reduced run decomposition for products of constant-normalized one-word polynomials in a free algebra, and an exact deterministic polynomial-bit algorithm from an explicit sparse list over a real number field. It applies to signed lists and to finite positive word probability laws. For positive Bernoulli word factors it recovers all weights and their order modulo adjacent commuting factors; for geometric factors it gives the run-by-run representation graphs.

The two finite replays require Python 3 standard library only. See [sources](UPSTREAM.md) and [results](RESULTS.txt).

~~~sh
sha256sum -c SHA256SUMS
python3 check_prefix_gcd_runs.py
python3 check_common_right_multiples.py
~~~
