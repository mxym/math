# Arity of incidence counts with calibrated slopes

A test counts tuples of vectors whose prescribed coefficient combinations lie in labelled submodules. The available names are known scalar graphs (including the coordinate directions) and one hidden operator graph. Only a number is observed.

With `k` known slopes of different residues and `κ = k−2`, the sharp entry arity for an unramified degree-`m` companion is `m + ceil(m/κ)`. Until the degree budget reaches `2m`, **every** count is a single capped coefficient-prefix query, and the deterministic worst-case number of tests is exactly `(I−1)+(L−1)(q^m−1)`. The proof computes the first exit from this plateau, including an extra step when the only available residual class is scalar at depth two. For general finite-field operators, a normalized shape with total degree `b` and `t` Smith factors has exact minimum arity `b + max(t,ceil(b/κ))`.

For instance four known slopes `0,1,2,∞` over `ℤ/25ℤ` give arity three to distinguish the companion polynomials `X²+2` and `X²+7`; with only three known slopes this takes arity four. All statements concern abstract algebraic counts, not operational targets.

- [Proof and scope](PROOF.md)
- [Primary references and prior scope](UPSTREAM.md)
- [Exact finite replay](RESULTS.md)

```sh
sha256sum -c SHA256SUMS
python3 check_local_counts.py
python3 check_balanced_pencils.py
python3 check_calibrated_slopes.py
```
