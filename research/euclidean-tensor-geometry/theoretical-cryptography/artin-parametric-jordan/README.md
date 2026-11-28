# Univariate parametric Jordan spectra

For a fixed-width finite rational algebra presentation with reduced
ambient separators, [PROOF.md](PROOF.md) gives the exact compressed
Jordan spectra of an explicitly polynomial additive observation for
all complex parameter values. The output has one generic branch table
and finitely many algebraic specializations, including collisions.
No expanded global matrix or splitting field is used.

```sh
sha256sum -c SHA256SUMS
python3 verify_projected_trajectories.py
python3 verify_local_rank_strata.py
```

See [RESULTS.md](RESULTS.md) for finite exact checks and
[UPSTREAM.md](UPSTREAM.md) for the dependency and prior-art scope.
