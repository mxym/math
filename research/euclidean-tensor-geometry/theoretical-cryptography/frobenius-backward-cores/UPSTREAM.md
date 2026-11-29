# Upstream and comparison scope

* **Frobenius modules and fixed spaces.** B. Heinrich Matzat,
  [*Frobenius modules and Galois representations*](https://www.numdam.org/articles/10.5802/aif.2508/),
  Ann. Inst. Fourier 59 (2009), 2805–2818, Proposition 2.1,
  printed pp. 2813–2814, gives the ordinary Frobenius-module
  correspondence, the \(p^d\) fixed solutions and the
  additive-polynomial companion construction. Theorem 2.2
  addresses a different \(q\)-adic setup. The fixed-space
  construction itself and the use of the norm matrix as a
  finite-field Frobenius operator are standard. The point here
  is the effective use of the known stable part over
  an imperfect field, its connection to the maximal constant
  part, and a deterministic finite pole-envelope computation
  of exactly that part, without finding the general fixed
  field or all its solutions.
* **Stable parts of Frobenius actions.** Florian Enescu,
  [*Local cohomology and F-stability*](https://math.gsu.edu/fenescu/enescu_fstable.pdf),
  Definition 2.5 and Theorem 2.6, discusses the Hartshorne–Speiser
  stable part for Artinian modules with a specified coefficient field.
  Nicholas Switala and Wenliang Zhang,
  [*A prime-characteristic analogue of a theorem of Hartshorne–Polini*](https://arxiv.org/pdf/1905.12584v2),
  Definition 2.3(b), already define the stable part by the **actual**
  iterated images when a perfect subfield is specified. Their
  Proposition 2.4, citing SGA 7 II, Exp. XXII, Corollaire 1.1.10,
  identifies a finite-dimensional stable part with the span of fixed
  vectors over algebraically closed constants. Their Theorem 3.6
  concerns a related (F)-module problem over regular Noetherian rings
  with algebraically closed constants. Thus neither the stable-part
  definition nor the fixed-basis relation over algebraically closed
  constants is a new claim. Here we use the canonical perfect core
  of a possibly imperfect ambient field, the (K)-independence and
  finite constant-base-change argument, and the exact pole-envelope,
  arithmetic output and Hahn applications. No new general
  Hartshorne–Speiser–Lyubeznik theorem is claimed.
* **Pole bounds for functional equations.** Frédéric Chyzak,
  Thomas Dreyfus, Philippe Dumas and Marc Mezzarobba,
  [*Computing solutions of linear Mahler equations*](https://www.marc.mezzarobba.net/ecrits/ChyzakDreyfusDumasMezzarobba_MahlerSols_v2_2017.pdf),
  §§1.3 and 3, compute rational fixed solutions in their
  characteristic-zero Mahler model using denominator and
  numerator bounds. Mark van Hoeij,
  [*Rational Solutions of Linear Difference Equations*](https://www.math.fsu.edu/~hoeij/papers/issac98/r3.pdf),
  is a further precedent for valuation-based rational solution
  bounds. Neither a general denominator-bounding principle
  nor polynomial linear algebra is claimed as new. Our
  estimate uses the uniformly bounded **whole backward
  core** and controls all its vectors, including those
  not individually fixed over the given field. The finite
  iteration then gives the full geometric constant subobject
  and its arithmetic action, not just rational fixed solutions.
* **Hahn ray recurrences.** Kiran S. Kedlaya,
  [*On the algebraicity of generalized power series*](https://arxiv.org/pdf/1508.01836v3),
  Definition 2.2 and Corollary 11.8 (crediting Vaidya's Lemma
  4.1.1 and Huang–Stefănescu), gives the classical rank-one
  recurrence criterion. He records a more general but
  incomplete imperfect-coefficient condition in Corollary
  11.3; the present result pertains to the single-ray and
  finite weighted models only. The negative-ray locator and
  how to interpret the printed exponent are discussed in the
  [fixed generalized weighted-ray note, WR](https://github.com/mxym/math/commit/8173c74194f549b4a4d58994405e251379722361).
  WR §§2–4 establishes separate recurrences on arbitrary
  ordered ray charts, degree, and disjointness of the
  individual geometric translation groups. The increment
  here is descent of the minimal state space to the perfect
  coefficient core, the finite-perfect-core periodicity
  criterion even over infinite \(K\), and the exact
  coefficient field and arithmetic action in the splitting
  field. The earlier degree result does not itself supply
  the coefficient field from a minimal backward state space.

The bounded comparison covered stable Frobenius parts, rational
functional-equation solutions, Frobenius representations and
Hahn recurrences. It did not locate this combined exact core
and bit-time statement. No exhaustive priority, complexity for
arbitrary implicit fields, or classification of all transfinite
Hahn supports is claimed.
