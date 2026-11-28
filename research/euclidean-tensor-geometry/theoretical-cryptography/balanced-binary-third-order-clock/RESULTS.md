# Exact finite checks

Run with Python 3 and no third-party dependencies:

```sh
python3 -B check_score.py
python3 -B check_covariance.py
sha256sum -c SHA256SUMS
```

Outputs in file order:

```text
score rows / panels / sampling comparisons: 224 1000 7107
balanced-sign samples / Bernoulli panels / parameters: 4704 1536 3
```

The score checker enumerates every colliding binary row in two joint-type examples and checks exact orthogonal decomposition, the two-anchor squared mean bound, cross-term and predictable weight identities in deterministic-seed panels, and elementary symmetric comparison at rational weights. The covariance checker independently enumerates balanced signs and Bernoulli matrices with exact rational weights to check the two- and four-sign moments, shared-row covariance, and paired-column fourth-trace expansion. The limiting estimates and probability theorem are established in the proof, not by the checkers.
