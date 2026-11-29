# Two width thresholds for three-column contacts

Take independent Haar columns, observe full wedges on selected pairs and triples, and make every observed set a clique in the primal graph.

- **Arbitrary depth, width at most two.** An exact primitive-pair separator gives joint rational generating functions uniform in residue size and ramification. A common lower threshold with angular zero guards has denominator candidates \(1-q^{-A}T^d\), \(d\in\{1,2\}\). Four triangles on six primitive columns actually have a simple pole at \(q^{7/2}\), so the quadratic bound cannot be replaced by integral-slope linear factors.
- **Arbitrary depth, width at most three.** A different separator computes a Smith index from mixed row-group minors. Four old depths determine the transitions even though they do not determine the orbit. At width four the same separator state fails, and a fixed ten-column cylinder alternates between zero and positive probability along extensions of \(\mathbb F_3\). The width-three bound is sharp for the joint all-depth law.
- **First layer, three rows.** Labelled projective realization counts are polynomial in \(q\) at primal width at most five. An explicit width-six mask alternates between one and three normalized realizations along extensions of \(\mathbb F_2\). The entire mask has \(q^3(q^2-1)(q^3-1)\gcd(q-1,3)\) projective realizations; width six is necessary as well as sufficient for this example.

The degree-two bound is not claimed for width three; the width-four example does not settle the restricted common-level law there; the first-layer threshold does not require generic points. Coordinate-specific minors, represented-matroid treewidth, and arbitrary raw common-threshold laws are different models. See PROOF.md and UPSTREAM.md for exact hypotheses and past work.

## Replay

Run from this directory with Python 3 (standard library only):

```sh
sha256sum -c SHA256SUMS
python3 verify_pair_separator.py
python3 verify_quadratic_fixture.py
python3 verify_residue_width.py
python3 verify_three_column_separator.py
```

RESULTS.md records exact output. The finite checks corroborate the formulas and fixtures; they do not replace the proofs.
