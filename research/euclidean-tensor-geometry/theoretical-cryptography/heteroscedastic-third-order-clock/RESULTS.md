# Exact finite checks

Run `python3 -B check_weighted_score.py`, `python3 -B check_weighted_gram.py`, and `sha256sum -c SHA256SUMS` from this directory. No third-party modules are required.

```text
heteroscedastic coefficients / weighted prefixes / tilt identities: 2 825 96
weighted Gram panels / fourth-population enumerations: 768 16
```

The first script checks the explicit active-line coefficient, a noncommuting family of class matrices including two rank-one classes, the ordered cross-prefix identity with exact rational masked weights, and the conditional auxiliary-tilt factorization by enumerating hit events. The second independently checks the weighted Gram-block second moment and the paired-column fourth expansion on rational Bernoulli parameters, and the cancellation of singleton partitions for four distinct draws at a fixed finite coloured population. These are exact finite algebra checks, not evidence substituted for an asymptotic argument.
