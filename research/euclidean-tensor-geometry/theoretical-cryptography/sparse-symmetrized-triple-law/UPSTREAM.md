# Source scope and related results

**[RS] Radcliffe and Scott, Reconstructing Subsets of Reals**, Electronic
Journal of Combinatorics 6 (1999), R20.
[Publisher](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r20);
[original PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r20/pdf).
Their definition retains the direction of translations. In the paragraph
immediately before Theorem 1 on p. 2 they give the diameter-slice solution
for finite sets and the A+B versus A−B pair ambiguity. Theorem 1 covers
locally finite subsets. In §2 here the endpoint slice is its positive
weighted version and not our stability mechanism; its endpoint mass can
vanish in a sequence. The three-site weighted example uses their familiar
homometric operation.

**[BLW] Bartelt, Lohmann and Wirnitzer, Phase and amplitude recovery from
bispectra**, Applied Optics 23 (1984), 3121–3129.
[Publisher](https://opg.optica.org/ao/abstract.cfm?uri=ao-23-18-3121).
**[YI] Yellott and Iverson, Uniqueness properties of higher-order
autocorrelation functions**, JOSA A 9 (1992), 388–404.
[Original PDF](https://escholarship.org/content/qt55h0930b/qt55h0930b.pdf?t=nvyiox).
The latter pp. 388–390 discuss the analytic proof and limits of exact
oriented uniqueness already found by BLW; §2 gives the general triple
autocorrelation/Fourier setting. We do not recast those assertions as new.

**[JK] Jaming and Kolountzakis, Reconstruction of functions from their
triple correlations**, New York J. Math. 9 (2003), 149–164.
[Journal PDF](https://nyjm.albany.edu/j/2003/9-12p.pdf).
Lemma 2.1 and equations (2.1)–(2.4) give the phase additivity mechanism.
Theorem 2.2(1) covers exact oriented uniqueness for compactly supported
integrable functions and credits an independent proof by Rautenbach and
Triesch. Sections 2.3 and 3 discuss phase freedoms and nonuniqueness on
unbounded real and finite cyclic domains; the cyclic phase obstruction
underlying our explicit lift is classical. Their §2.4 Proposition 2.7,
despite the heading “stability,” says an already exactly identical
3-deck to an indicator comes from an indicator. It is not a quantitative
total-variation modulus.

**[G] Gamo, Triple Correlator of Photoelectric Fluctuations as a
Spectroscopic Tool**, J. Appl. Phys. 34 (1963), 875–876.
[AIP issue](https://pubs.aip.org/aip/jap/issue/34/4); DOI
[10.1063/1.1729553](https://doi.org/10.1063/1.1729553).
This is the classical real-bispectrum phase approach with reversal
ambiguity. **[Sh] Shirley et al.**, Lincoln Laboratory Journal 5(3)
(1992), [original PDF](https://archive.ll.mit.edu/publications/journal/pdf/vol05_no3/5.3.3.targetdiscrimination.pdf),
see pp. 407–408, equations (68)–(72) and Figure 22, explicitly take the
magnitude and real part to recover the two imaginary signs pointwise.
Webster et al., JOSA A 20 (2003), 2057–2070,
[author copy](https://www.eng.yale.edu/caolab/papers/JOSAA03.pdf),
§3B equation (36), give the closely related real-bispectrum phase
formula. Equation (5) in our proof is the same square identity in a real
Laurent algebra. The sparse product norm, global TV estimate and
symmetry-dependent modulus are the distinct assertions, not the formula
for the missing imaginary part.

**[BBMZS] Bendory, Boumal, Ma, Zhao and Singer**, Bispectrum Inversion
with Application to Multireference Alignment,
[author copy](https://web.math.princeton.edu/~amits/publications/1705.00641.pdf).
Section II, just after equation (II.5), notes finite local sensitivity of
the mean/power/bispectrum inversion when a fixed cyclic signal has
nonvanishing DFT; Proposition II.1 addresses exact uniqueness on a
specified Fourier support. Our directed argument instead uses
torsion-free exponent algebra and uniformizes an injective derivative
across all sparse support relations, including zero atom masses and no
Fourier nonvanishing premise. The norms, model, and quantifiers differ.

**[GR] Giesbrecht and Roche, Detecting Lacunary Perfect Powers and
Computing Their Roots**, J. Symbolic Comput. 46 (2011), 1242–1259,
[version](https://arxiv.org/pdf/0901.1848), especially §3.1 Theorem 3.1
(deterministic with a supplied sparsity cap for univariate integer
roots) and §3.2 (sparse Newton iteration). The algorithm here does not
claim unconditional efficient perfect-power detection for arbitrary
sparse inputs. Observation structure supplies the cap needed by an
elementary Laurent square-root procedure, and the final probability-law
check is part of the decision. The field of any accepted representation
and the precise quadratic conjugation are assertions about these
observations, not about general root extraction.

**Earlier circular comparison.** The pinned ordinary research result
[`454f6abe…`](https://github.com/mxym/math/commit/454f6abe2ca88fdd24e29134bdcf3115a866f36e)
uses a prescribed finite Fourier support and phase subgroup relations
on the circle, giving W1 root control from TV at a separating order
under a radial lower bound. Here positions are arbitrary with bounded
**spatial** atom count on a torsion-free group. The observation order is
three, both inverse and observation use TV, small masses are allowed,
and exact rational table recognition is included. The circular
stabilizer problem and its order bounds are not being repeated.

**Weak transport comparison.** The local equations projection in §7.1
is an elementary finite-family instance of A. J. Hoffman's error-bound
principle, *On Approximate Solutions of Systems of Linear Inequalities*,
J. Res. Natl. Bur. Standards 49 (1952), 263–265,
[original PDF](https://nvlpubs.nist.gov/nistpubs/jres/049/4/V49.N04.A05.pdf).
Balancing the residual masses on an already given tree is classical;
see S. N. Evans and F. A. Matsen, *The phylogenetic Kantorovich–Rubinstein
metric for environmental sequence samples*, JRSS B 74 (2012), 569–592,
[author's PDF](https://matsen.fredhutch.org/papers/evans2012phylogenetic.pdf),
§2, equation (5). We use an elementary transport coupling on a nested
family of equalities extracted from the observations, not a formula for
Wasserstein distance on the original space. The distinct steps are
coherent translation across the entire hierarchy and the product of
the two independent directed scale suprema. These steps avoid using
different alignments at different resolutions or losing an exponent
by one-scale rounding. Neither the earlier circular bandlimit result
nor the cited finite-cyclic bispectrum sensitivities compare these
unrestricted sparse Euclidean position perturbations.
