# Three independent third turns in six and seven dimensions

These are kissing codes of unit vectors with pairwise angles at least 60°. Three independent 120° rotations each act on one of three orthogonal complex planes and fix everything else. The common fixed space is zero-dimensional in the first theorem and a line in the second. No root equator, transitivity or antipodality is assumed.

| Ambient dimension | Sharp maximum | Rigidity |
|---|---:|---|
| 6 | 72 | Above 60 there is a unique completion to E₆. The 60-point non-E₆ extremizer is unique up to isometry. The exact maximum with 0, 1 or 2 full-support orbits is 60, 57 or 72 respectively. |
| 7 | 126 | There are exactly two maximizers, E₇ and C₇–126c. Every code of size greater than 117 comes from one of them by deleting whole equatorial axis triangles. A sharp cutoff at 117 is not claimed. |

- [Six-dimensional proof and explicit examples](KissingThreeIndependentThirdTurns.md) · [fixed research source](https://github.com/mxym/math/commit/4b782c9cb9f76b74fbb231d9fce0c91e7523a83d)
- [Seven-dimensional proof and continuous-parameter certificate](KissingSevenThreeIndependentThirdTurns.md) · [fixed research source](https://github.com/mxym/math/commit/d2381c12458ad5a7b0aa01c92568e54691dcf405)
- [Five-dimensional local orbit packing](KissingFiveThreePairOrbits.md) · [fixed source](https://github.com/mxym/math/commit/bf671a0f09868057f11698789a5f9543308fbae2): at most three double-support 9-orbits, sharply. This improves the seven-dimensional structural cutoff from >118 to >117.
- [Quantitative symmetry breaking in six dimensions](KissingSixApproximateThirdTurns.md) · [fixed source](https://github.com/mxym/math/commit/5721d8eb30c21bffe76e9d736bcb5ecfb10804c0): in every arbitrary code larger than 72 some generator moves some point farther than 1/√41 from the code. This neither rules out 73 nor proves the constant best possible.
- [Quantitative symmetry breaking in seven dimensions](KissingSevenApproximateThirdTurns.md) · [fixed source](https://github.com/mxym/math/commit/fd769a4bc7ec43c6f8fa1a4f360e8f2429c8e473): for any code larger than 126, at least one generator moves some point farther than 1/√1501 from the code. No exclusion of 127 or optimality of this constant is asserted.
- [Independent checks and their scope](AUDIT.md)

Use normal Python 3. NumPy is needed for the five-dimensional author verifier and the independent seven-dimensional grid. The other verifiers use the standard library. Do not disable assertions with `-O`.
```sh
python3 verify_kissing_three_independent_third_turns.py
python3 independent-six-three-third-turns.py
python3 verify_kissing_seven_three_third_turns.py
python3 independent-seven-third-turns-grid.py
python3 verify_kissing_five_three_pair_orbits.py
python3 verify_kissing_six_approximate_third_turns.py
python3 independent-six-approximate-third-turns.py
python3 verify_kissing_seven_approximate_third_turns.py
sha256sum -c SHA256SUMS
```

The [E₆ root set and the seven-dimensional configurations are classical](https://arxiv.org/abs/1102.5060). [Novgorodtsev's Theorem 3](https://www.preprints.org/manuscript/202610.0335) identifies the same two 126-point maximizers when a full E₆ equator is assumed. This archive instead assumes the specified rotation action and derives the equator at equality. It does not give the unrestricted kissing number in either dimension.
