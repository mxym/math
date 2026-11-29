# Primary sources and scope

- **[FE] Exact critical measures and automatic frequency envelopes**,
  [fixed predecessor](https://github.com/mxym/math/tree/7bb68cbd0db08cad3f42a468897f73c8e415431e/research/euclidean-tensor-geometry/theoretical-cryptography/automatic-subshift-frequency-envelopes).
  Section 2 already proves the aperiodic linearly recurrent cylinder
  density-to-measure reduction, including the distinct actual diameter
  and radius-packing conventions. Sections 3–4 give finite frequency
  labels and exact endpoints for constant-length substitutions using
  base-b padded digits and a stochastic tail. Here the tail is a
  nonnegative *count* matrix over an abstract numeral language;
  trimming, nonsimple growth and periodic Perron extraction are
  essential. The polynomial-growth-prefactor obstruction, abstract
  rank recurrences, and variable-length Pisot specialization are not
  part of that predecessor.
- **[Du] Fabien Durand**, *Linearly recurrent subshifts have a finite
  number of non-periodic subshift factors*,
  [arXiv:0807.4430v1](https://arxiv.org/pdf/0807.4430v1).
  Proposition 5 and Proposition 13 give return-word and cylinder
  frequency bounds; Theorem 15 gives unique ergodicity. We invoke
  these facts, not a general assertion concerning S-adic substitutions.
- **[LR] Pierre B. A. Lecomte and Michel Rigo**, *Numeration systems
  on a regular language*,
  [arXiv:cs/9903005v1](https://arxiv.org/pdf/cs/9903005v1).
  Lemma 3, Theorem 4 and §4 already give the rank calculation and the
  recognizability of arithmetic progressions in every abstract
  numeration system. We use this exactly to impose odd factor lengths
  without assuming addition. The new rank use is to track the exact
  lex endpoint templates for whole factor-frequency intervals.
- **[RS] Michel Rigo and Wolfgang Steiner**, *Abstract beta-expansions
  and ultimately periodic representations*,
  [DOI / primary PDF](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.491.pdf).
  Section 2 specifies their counting-limit setting; Proposition 3.1,
  Lemma 4.1 and Theorem 3.1 give algebraicity of the values of
  ultimately periodic representations and the Pisot converse.
  Our proof does not claim a new classification of individual real
  representations. Section 4 keeps the exact finite rank recurrences
  of the chosen extremal templates and allows a finite family of
  dominant growth phases.
- **[CDCO] Olivier Carton, Jean-Michel Couvreur, Martin Delacourt and
  Nicolas Ollinger**, *Linear Recurrence Sequence Automata and the
  Addition of Abstract Numeration Systems*,
  [arXiv:2406.09868v3](https://arxiv.org/pdf/2406.09868v3).
  Theorem 1 already establishes synchronized addition for the
  Dumont–Thomas system of a Pisot substitution, defined there by
  equality of the characteristic polynomial with a Pisot minimum
  polynomial. Section 1.2 gives the addressing automaton, and the
  introduction explicitly states the FactorEq first-order predicate.
  We use these results solely for the effective input to the
  application: neither addition regularity nor the equality
  predicate is new. Our structural theorem needs only the latter.
- **[WZ] Nathan Wozny and Luca Q. Zamboni**, *Frequencies of factors
  in Arnoux–Rauzy sequences*,
  [journal PDF](https://www.impan.pl/shop/en/publication/transaction/download/product/83538).
  Section 2 identifies the cyclic Tribonacci coding. Theorem 3.2,
  (3.6) and Lemma 3.5 give the occupied frequencies and multiplicity
  updates at all lengths. Section 5 uses these prior formulas to
  compute the scaled joint extrema and exact metric masses; it
  does not assert a new Tribonacci factor enumeration.
