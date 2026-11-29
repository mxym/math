# Primary sources and scope

- **[Du] Fabien Durand**, *Linearly recurrent subshifts have a finite
  number of non-periodic subshift factors*,
  [arXiv:0807.4430v1](https://arxiv.org/pdf/0807.4430v1).
  Proposition 5, attributed there to Durand–Host–Skau, includes the
  standard bounds on return gaps and powers. Proposition 13 already
  proves constant-factor bounds on all normalized cylinder frequencies;
  Theorem 15 gives unique ergodicity. These are not our new claims.
  The proof in §2 uses repulsion specifically to spread a near-extremal
  cylinder through linearly many distinct short translates, then
  obtains both typical densities with their exact constants.
- **[RG] Exact Hausdorff and packing measures from rotation gaps**,
  [fixed predecessor](https://github.com/mxym/math/tree/40b6b18b2964f841193e8d4bc6f51641f48922dc/research/euclidean-tensor-geometry/theoretical-cryptography/rotation-gap-exact-gauge-measures).
  Sections 2–4 and 7–8 in that model already use first separation,
  cylinder replacement, short translation spreading and countable
  packing outerization for a rotation-cut geometry. Here they are
  used in the two-sided word metric for arbitrary aperiodic linearly
  recurrent shifts; bounded powers replace circular spacing.
  No new general mass-distribution principle is claimed.
- **[BS] Jason P. Bell and Jeffrey Shallit**, *Automatic sequences
  of rank two*, [publisher PDF](https://www.numdam.org/item/10.1051/ita/2022006.pdf).
  Theorem 4.1 and §4 already give first-order automata and state the
  exact FactorEq predicate. The proof of Theorem 1.2 recalls the
  linear earliest-occurrence bound for automatic words. We use
  these standard tools, with a direct digit description of the
  equality automaton. The new quantity is a single exact rational
  label for every normalized factor frequency using the stable tail
  weight and bounded nonnegative counts, and then the exact joint
  envelope table.
- **Anna Frid**, *Applying a uniform marked morphism to a word*,
  [publisher PDF](https://dmtcs.episciences.org/255/pdf),
  [DOI](https://doi.org/10.46298/DMTCS.255).
  Equation (6) computes factor frequencies by their interpretations;
  Theorem 3 and §7.2 give frequency-table propagation for circular
  marked uniform substitutions. For an earlier general interpretation
  formula see Frid, *On the frequency of factors in a D0L word*
  (1998), also restated as Proposition 2.1 in [Ba].
  The uniform finite-state argument here does not require marking
  or a chosen unique decomposition of each observed factor. Its
  output is the simultaneous minimum–maximum table with exact
  affine-power boundaries on length phases, not a word histogram
  or a new method for evaluating one fixed word.
- **[De] F. M. Dekking**, *On the Thue-Morse measure*,
  [primary PDF](https://dml.cz/bitstream/handle/10338.dmlcz/701974/ActaCarolinae_033-1992-2_6.pdf),
  Theorem 1 and the paragraph before it give exact frequency counts
  and the sharp length-times-frequency endpoints 1/6 and 2/3.
  **[Ba] Ľubomíra Balková**, *Factor frequencies in generalized
  Thue–Morse words*, [publisher PDF](https://www.kybernetika.cz/content/2012/3/371/paper.pdf),
  supplies the general tables in Theorem 4.7. Section 5 of our
  proof uses these known profiles only to check the normalization
  and derive the Hausdorff and radius-packing masses of that example.
