# Coordinate two-minor contact laws

Observe chosen individual \(2\times2\) minors of a random matrix over a local
valuation ring, not the minimum of all coordinate minors of each column pair.

- Condition on the entry depths. The balanced marks are homogeneous
  congruences on units with the signed rectangle exponent rows. Arbitrary
  **binary** cutoff depths admit exact polynomial-time evaluation in
  equal characteristic and for a fixed mixed-characteristic field.
- The weighted Smith-rank jump has a finite cap. In equal characteristic it
  turns the infinitely indexed principal-unit chart into a finite Presburger
  sum, giving rational joint threshold and valuation series at each fixed
  field.
- The law is determined by the residue size across all local fields exactly
  when each rectangle-row subset is saturated. This has a deterministic
  primitive-basis/TU test. At a fixed residue prime there is a separate
  prime-local condition for dependence only on \(q\), and a sharper
  prime-to-\(p\) divisibility condition for one rational formula in \(q\).
- Three rows suffice to realize every finite abelian torsion group, with
  logarithmic-size powering gadgets; two rows never exhibit torsion.
  The arithmetic effects include residue-degree alternation and a
  genuine equal-/mixed-characteristic pole contrast.

The outcomes include entry depths when stating the necessity of uniformity.
The paper distinguishes the classical unit group and Laurent binomial
ingredients from the capped weighted formula and the literal rectangle
realization. See [UPSTREAM.md](UPSTREAM.md).

## Replay

Python 3.8 or later, standard library only:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_weighted_unit_depths.py
python3 -B verify_rectangular_torsion.py
```

The finite checks substantiate the proof, but are not used as proofs.
The scripts compare independent determinant/Smith calculations, literal
finite rings, and compiled rectangle masks; they do not model any actual
cryptographic object.
