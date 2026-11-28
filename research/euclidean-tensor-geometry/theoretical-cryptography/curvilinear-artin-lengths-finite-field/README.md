# Finite-characteristic Artin fibre lengths

[PROOF.md](PROOF.md) computes exact geometric scheme length per
visible value when the ambient separator algebras are geometrically
curvilinear. Nilpotent cyclic lengths are transferred through a
finite reduced diagram, so no lift of a thick local algebra is
assumed. For reduced original separators the same result gives all
Jordan block counts at each visible value.

```sh
sha256sum -c SHA256SUMS
python3 verify_curvilinear_transfers.py
python3 verify_frobenius_decorations.py
```

See [UPSTREAM.md](UPSTREAM.md) and [RESULTS.md](RESULTS.md) for scope, fixed
dependencies and finite replays.
