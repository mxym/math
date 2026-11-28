# Recognizing finite unions of unshifted affine monoids

A Presburger set is always a finite union of translated, finitely generated additive monoids. This note determines when every translation can be removed, so the pieces are all monoids through the origin.

The criterion is dilation closure plus a single large-multiple recession test on each nonempty inequality-and-residue cell. A bounded point of the cell and the corresponding recession lattice generate a monoid inside the original set. The tests yield short certificates of failure. With binary constants and quantifier-free input, the decision is coNP-complete even in one dimension. An explicit decomposition can require exponentially many listed generators.

- **PROOF.md:** theorem, construction, complexity bounds and scope.
- **UPSTREAM.md:** standard ingredients and closest neighboring decomposition problems.
- **verify_recession_covers.py, verify_binary_witness_mechanisms.py:** exact finite checks of the proof mechanisms.
- **RESULTS.txt, SHA256SUMS:** replay output and integrity manifest.

This is a result about abstract semilinear representations. One application is recognizing the monoid condition in a polynomial gcd valuation table. It does not involve computing a particular gcd family or a cryptographic system.
