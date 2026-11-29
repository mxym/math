# Upstream and comparison scope

- **[Pe]** Arjun Pemmasani, [*What the occupation law of a finite
  Markov chain determines: time reversal and principal minors*,
  arXiv:2611.14587v2](https://arxiv.org/html/2611.14587v2),
  November 16, 2026. Section 5 explicitly asks how many visits
  are needed if only one stationary count law is given.
  Lemma 4.1(b) treats the discrete chain \(I+hQ\), with
  \(0<h\max_i(-Q_{ii})\le1\) when the maximum is positive,
  and shows equivalence of the resolvent with the collection
  of discrete count laws for **all** visit numbers. Theorem 4.2
  concerns a fixed time in continuous time, and does not give
  the corresponding finite discrete horizon. Lemma 4.4 uses
  a bordered determinant; Theorems 4.12 and 4.17 classify the
  stationary all-horizon fibre by memoryless-block reversals
  and count it. These are prior. We directly consider a
  single homogeneous component of the discrete transform.
  The proof covers the strict step-size range, leaves the
  general equality boundary open, and gives order, not an
  exact formula, for the worst-case threshold.
- **Principal-minor equivalence.** Abhranil Chatterjee, Sumanta
  Ghosh, Rohit Gurjar and Roshan Raj,
  [*Characterizing and Testing Principal Minor Equivalence
  of Matrices*](https://arxiv.org/pdf/2410.01961), Theorems
  1.1–1.2, characterize irreducible principal-minor-equivalent
  matrices and give an equivalence test. Pemmasani uses these
  results for the stationary fibre. We do not reprove or extend
  the cut-transpose characterization; our transfer polynomials
  can be recovered before invoking any such result.
- **Ordered triple data are different.** Elisabeth Gassiat,
  Alice Cleynen and Stéphane Robin,
  [*Inference in finite state space non parametric Hidden
  Markov Models and applications*](https://alice.cleynen.fr/wp-content/uploads/2015/03/GCR_2015.pdf),
  Theorem 1, gives identifiability from the joint law of three
  consecutive **ordered** observations under appropriate hidden
  model hypotheses. The generic statement here uses fully visible
  state labels but only their multiplicities, not the joint
  ordered triple law or a hidden-state identifiability result.

The lower construction concerns irreducible chains with strictly
positive diagonal and common support zeros elsewhere. The generic
positive-matrix claim is distinct, and the all-horizon ambiguity
on the exceptional set remains as in [Pe]. We did not locate
an earlier bound or the three-visit generic argument for the
precisely unordered fixed-horizon observation surveyed here.
No exhaustive priority or statistical claim is made.
