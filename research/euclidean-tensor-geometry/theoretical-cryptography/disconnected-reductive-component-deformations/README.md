# Component deformations in length two

For a smooth possibly disconnected group over a finite local square-zero ring, with reductive identity component and finite étale component quotient, this packet separates the constant residue data from two first-order defects. The Teichmüller reference model always has inertia-character extensions, including wild component groups. An explicit finite-inertia cohomology class determines exactly when the original group and the split square-zero model have the same complex irreducible-degree multiset.

The new proof extends the optimal-parabolic and toral-normalizer mechanisms in the pinned [connected length-two result](https://github.com/mxym/math/tree/a9b50f6baafa2672a47669553f01a09a5228926b/research/euclidean-tensor-geometry/theoretical-cryptography/uniform-reductive-length-two-comparison/). The proof here includes exactly the ingredients needed for the disconnected reference model and the deformation calculation. In particular it covers non-split residue component extensions. It also gives a fixed integral semidirect-product counterexample to treating arbitrary disconnected groups as connected ones: there are four linear characters on one ring and eight on the split ring.

Read [PROOF.md](PROOF.md) for the theorem and proof and [UPSTREAM.md](UPSTREAM.md) for the distinction from prior results. These are abstract finite-group and group-scheme results, not character-table identification or assertions about higher congruence levels.

## Replay

Requires Python 3.8+ and its standard library, with no optional packages or network. From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify_disconnected_examples.py
python3 verify_component_cocycles.py
```

The finite checks verify concrete group laws, exact counts, and the component cocycle/phase formulas on the stated examples. They supplement rather than replace the proof. See [RESULTS.md](RESULTS.md).
