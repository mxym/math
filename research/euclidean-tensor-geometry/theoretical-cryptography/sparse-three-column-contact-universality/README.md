# Sparse three-column determinants can carry arbitrary contact laws

This dossier gives a bounded-incidence, unit-pivot version of the classical
partially marked projective arithmetic construction and uses it to transfer the
**joint valuation law**, rather than merely an exact point-count fibre.

- Bounded-degree \((\le64)\) triple systems of linear circuit size over \(\mathbb Z\):
  literal determinant zero/unit marks, no unlisted conditions or generic choices.
- Exact finite local chain-ring counts and independent construction coordinates.
  At any common construction depth \(L\), separate terminal monitors produce
  independent uniform noise in \(\pi^L O\) around the original circuit outputs,
  conditionally on their inputs. The actual output depths beyond \(L\) have exact
  independent geometric overshoots in the saturated coordinates.
- One fixed example has an actual guarded pole on alternating unramified
  residue degrees, and no residue-size-only rational expression even for its
  ambient joint law. A second same-\(q\) mixed-characteristic comparison
  detects genuine ramification. A circuit of size \(O(1+\log k)\) gives
  \(k\) distinct uncancelled complex poles at a fixed residue size.
- A bounded-incidence feasibility/counting consequence already holds over
  \(\mathbb F_2\); accidental geometric coincidences are permitted.

The projective arithmetic construction and exact partial-incidence product
fibre are directly prior in Belkale–Brosnan, Theorem 10.1 and (10.1);
the proofs here make the unit pivots, sparsity, and transverse valuation
coordinates explicit. See [UPSTREAM.md](UPSTREAM.md) for exact attribution.
This is not a theorem about complete matroids, not a claim of nonrationality on
a fixed local ring, and not a hardness result for compressed zeta output.

## Replay

Python 3.8+ with standard library; no network or external CAS:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_gate_intersections.py
python3 -B verify_raw_contact_noise.py
```

The proofs are in [PROOF.md](PROOF.md). The two scripts use disjoint determinant
implementations and finite test strategies, and are not substitutes for the
proofs. They check literal uniqueness over six rings including a square-zero
ring, raw gauge recovery and exact terminal cosets under nontrivial perturbation,
ramification counts, and reduced-denominator controls.
