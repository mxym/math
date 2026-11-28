# Dependencies and prior scope

- [J] *Full Jordan spectra through reduced separators*,
  [fixed proof](https://github.com/mxym/math/blob/ce145d2be4fdb24504165c36968abb1ee2292d67/research/euclidean-tensor-geometry/theoretical-cryptography/artin-reduced-separator-jordan/PROOF.md),
  SHA-256 `2fb277e80314d02fd72e7eb6b65b4dd9d0a3346d403aa539e7fa69856f17bbd7`.
  Its positive result uses reduced original separators, and its
  Section 5 gives the failure of its transformation for a
  nonreduced monogenic separator, not a complexity lower bound.
- *Length-weighted spectra without building the global algebra*,
  [fixed proof](https://github.com/mxym/math/blob/01957cd213cb52eac7be18df500308e5fd2b9af7/research/euclidean-tensor-geometry/theoretical-cryptography/artin-separator-weighted-spectra/PROOF.md),
  gives the total length associated with a visible eigenvalue
  under arbitrary monogenic separators. It explicitly does not
  compute Jordan block lengths. The exact lower-bound instances
  here have just the visibly trivial total length.
- [BH] Gerardo Berbeglia and Geňa Hahn, *Counting feasible
  solutions of the traveling salesman problem with pickups and
  deliveries is #P-complete*, Discrete Applied Mathematics 157
  (2009), 2541–2547, [DOI](https://doi.org/10.1016/j.dam.2009.03.003),
  Theorem 4 gives positive indexed subset-sum counting completeness
  by the no-carry decimal construction. The construction is
  restated in our notation, without counting its use as novelty.
- Anthony Iarrobino, Pedro Macias Marques and Chris McDaniel,
  *Artinian algebras and Jordan type*,
  [arXiv:1802.07383](https://arxiv.org/abs/1802.07383),
  Lemma 2.3 treats the standard relationship between ranks of
  powers and Jordan partition. The square-zero rank identity is
  an immediate special case.

The increment is the bounded-width **unconstrained** reduction for
every fixed nonreduced separator, including the dual numbers, and
its direct contrast with the earlier reduced-separator algorithm.
A bounded search on succinct Jordan spectra, nilpotent multiplication
ranks and tensor representations did not locate this exact restricted
statement; no global priority claim is made.
