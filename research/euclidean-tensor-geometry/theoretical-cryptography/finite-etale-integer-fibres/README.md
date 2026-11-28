# Integer fibre counts from finite étale diagrams

[PROOF.md](PROOF.md) gives a deterministic exact counting mechanism
for explicitly given finite étale diagrams and an output-sensitive
application to additive observations on fixed-width bag trees.
Geometric fibres are counted by ordinary integers even in
characteristic two. No common splitting field or finite-field
polynomial factorization is needed.

```sh
sha256sum -c SHA256SUMS
python3 verify_etale_trace_lift.py
python3 verify_pruned_additive_diagram.py
```

See [RESULTS.md](RESULTS.md) and [UPSTREAM.md](UPSTREAM.md).
The output groups distinct visible roots by exact count, and
does not claim to measure local scheme lengths.
