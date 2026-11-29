# Upstream and comparison scope

* **[Fr98]** Anna E. Frid, [*On the frequency of factors in a D0L
  word*](https://www.jalc.de/issues/1998/issue_3_1/abs-029.pdf),
  JALC 3 (1998), 29–41. The author's abstract expressly gives
  the general recurrence for an individual factor and a
  complete frequency description under the uniform marked
  circular hypotheses. The general ancestor-interpretation
  formula is reproduced as Proposition 2.1 in
  [Balková, Kybernetika 48 (2012), 371–385](https://www.kybernetika.cz/content/2012/3/371/paper.pdf);
  its Theorem 2.4 restates Frid's explicit uniform marked
  table by multiplicities. We do not count either formula as
  new.
* **[Fr99]** Anna E. Frid, [*Applying a uniform marked morphism
  to a word*](https://dmtcs.episciences.org/255/pdf), DMTCS 3
  (1999), 125–140. Equation (6) is the sum over interpretations
  for a uniform morphism; §§5.2–5.3, Theorem 3 and Eq. (8)
  are exact frequency tables in the marked circular setting.
  Crucially Theorem 7 and Eq. (13) already give the entire
  all-length table in that fixed-point setting, not just an
  individual factor's frequency. Simple scaling consequences
  for those old tables are not new. The present offset sweep
  handles arbitrary primitive nonuniform and unmarked systems,
  with merged classes at a fixed offset and recurrence-driven
  cutoff locations.
* **[Mo, BSTY, DL]** Brigitte Mossé, [*Reconnaissabilité des
  substitutions et complexité des suites automatiques*](https://www.numdam.org/item/10.24033/bsmf.2283.pdf),
  Bull. SMF 124 (1996), 329–346, Theorem 1; Valérie Berthé,
  Wolfgang Steiner, Jörg M. Thuswaldner and Reem Yassawi,
  [*Recognizability for sequences of morphisms*](https://arxiv.org/pdf/1705.00167v2),
  Definition 2.1, Remark 2.2(4) and Theorem 5.3 for the
  two-sided centered representation language; Fabien Durand
  and Julien Leroy, [*The constant of recognizability is
  computable for primitive morphisms*](https://arxiv.org/pdf/1610.05577),
  Theorem 5 and Proposition 13 (computability in their fixed
  point convention and linear recurrence). The letter-and-offset
  rule follows by compactness from centered recognizability.
  We use an effective finite search over legal words, not a
  new general bound on the one-step constant.
* **[Kr, Kl]** Dalia Krieger, [*Critical exponents in fixed points
  of non-erasing morphisms*](https://doi.org/10.1016/j.tcs.2007.01.020),
  TCS 376 (2007), 70–88, and her
  [thesis](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/3eb22b0d-c1e0-4d21-91f7-80a483e528b4/content),
  §6.3, Lemma 6.7 and Corollary 6.8, already use bounded
  neighboring contexts for eventual periodic stretch vectors of
  powers. Karel Klouda, [*Bispecial factors in circular non-pushy
  D0L languages*](https://arxiv.org/pdf/1201.1186), Lemma 25 and
  Theorem 36, constructs bounded deterministic prolongation graphs
  and finite generation of bispecial triplets. These are close
  precedents for finite boundary states and their substitution
  recurrences. Our shared-central-tile truncation supplies the
  two comparisons needed by the table; the new use is simultaneous
  projection of the cylinder class constraints and its histogram
  and critical-frequency consequences, not the principle that
  bounded prolongations give finite-state evolution.
* **[FE, ANS]** The pinned
  [centered reciprocal cylinder-density theorem](https://github.com/mxym/math/commit/7bb68cbd0db08cad3f42a468897f73c8e415431e)
  already proves Hausdorff and radius-packing identities from
  the two extreme frequencies in an aperiodic linearly
  recurrent subshift. The pinned
  [abstract-numeration envelope](https://github.com/mxym/math/commit/de8e4427bb8596f5d82f8bd6bdcefbd0f5019d23)
  computes exact joint extremes when synchronized factor equality
  is supplied, with a primitive Pisot application. General
  linearly recurrent systems from that result need not be
  primitive substitution subshifts, so neither proof substitutes
  for the other in general. Here the method uses no synchronized
  equality input, computes multiplicities as well, and treats
  arbitrary primitive aperiodic substitutions for the critical
  constants, including an explicit non-Pisot case.

The finite comparison covered substitution frequency formulas,
recognizability, bispecial and stretch recurrences and the pinned
density and ANS results. No exhaustive priority claim is made.
The critical metric convention is fixed, as is radius packing
rather than a diameter-normalized variant.
