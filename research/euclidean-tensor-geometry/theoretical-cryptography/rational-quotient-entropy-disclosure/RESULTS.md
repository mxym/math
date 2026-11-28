# Replay

```
sha256sum -c SHA256SUMS
python3 -B check_rational_channels.py
python3 -B check_near_guard_lattice.py
```

The first checker constructs rational guarded-split and pruned lists (Decimal guides endpoint search). It then separately certifies the posterior caps and cost error with exact rational logarithm enclosures, verifies all barycentres by rational equality, and checks both progress modes and affine pruning. Includes tiny nonzero masses, nearly coincident levels, nontrivial rank-two meet/join and the full four-point partition lattice. Two cases test exact cost at a nonconstant top label, including a zero-only request.

```
guarded rational channels: 6 atom endpoints, 563 certified caps, 28 certified stages, 10 configs, 24 deleted, 192 guard endpoints, 276 posterior leaves, 99 splits, 57 zero-level channels, 162 zero-level leaves
exact exponential guards/meet/cross/no-donor: 8415 8415 47711 4801
```

The second checker independently certifies the near-minimizer structural inequalities on exact logarithmic scales by exponentiating to rational products and comparing them, with no floating-point logs. Neither checker is a substitute for the uniform proof or an implementation for unlisted large lattices.
