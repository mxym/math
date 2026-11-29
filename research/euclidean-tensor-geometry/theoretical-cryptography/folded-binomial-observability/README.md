# Folded binomial signatures for sparse radix observability

An explicitly factored diagonal radix system can look huge when expanded. Nevertheless its rational relation blocks can be identified using short integer signatures, for any radix and in any characteristic.

- The signature test is exact even against arbitrary rational gauges. It either rules them out or writes a compact gauge in the same binomial factors.
- Integer or modular lattice operations express every algebraic relation of the normalized formal solutions. The signatures also distinguish the finite Frobenius case (radix a pure power of the characteristic) and gives its exact joint degree.
- Unmasked sparse coefficient observations decompose into these rational blocks. Their direction kernel is computable with an explicit randomized polynomial bit bound over finite fields, and deterministically when equal signature labels have identical normalized multiplicity lists.

The precise input model and scope are in [PROOF.md](PROOF.md), with the classical independence criterion and dense algorithms set out in [UPSTREAM.md](UPSTREAM.md). The theorem assumes the written binomial factors, not a solver for factoring arbitrary sparse labels. These are statements about formal series and exact abstract observations, not actual cryptographic systems.

Finite reproducibility checks require only Python 3.8 or later:

```sh
python3 -B check_fold_against_pade.py
python3 -B check_relations_and_fibres.py
sha256sum -c SHA256SUMS
```

[RESULTS.txt](RESULTS.txt) records exact output. The first checker independently recovers bounded-degree rational functions from dense formal coefficients and verifies the rational equation. The second uses direct univariate and simultaneous-variable coefficients to test the normalization, multiplicative modes, and exact sensor-rank comparisons. These finite checks are not prerequisites for the proof.
