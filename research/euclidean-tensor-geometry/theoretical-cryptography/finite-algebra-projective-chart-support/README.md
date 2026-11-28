# Sparse support and a multiplicity barrier for projective charts

A bounded-width network of finite rational algebras can describe exponentially many possible numerators and denominators. If its explicitly specified chart A/B takes at most D distinct values and the denominators are real, we recover the exact squarefree support polynomial without enumerating the joint values or separately deciding where B is zero. An even homogeneous moment makes every undefined chart point contribute zero. For real A and B the same data detect the point at infinity.

The recovered weights are powers of the denominators, not plain multiplicities. The plain multiplicity can remain #P-hard even with no constraints and one known chart value, because the original zero denominator excludes some configurations.

[Proof](PROOF.md) · [Prior work](UPSTREAM.md) · [Fixed checks](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_homogeneous_jets.py`, and `python3 -B verify_chart_and_counts.py`.
