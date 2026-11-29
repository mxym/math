# Exact finite jets from radius-two data in a near-normed quaternion family

The [flat tangent theorem](FactorQuaternionTangentChains.md) rules out certain second-order norm corrections. Here is a general consequence of the [cubic stability receiver](FactorQuaternionCubicStability.md) without a flat baseline: at any exact normed base tensor, all coefficients of a finite near-unit deformation jet are recovered from radius-two data if its norm error is little-oh of the squared scale. A single ordering works simultaneously for the whole jet. This puts a condition on a possible perturbative BQP compiler; it does not supply one.

## Theorem

Fix an integer $d\ge1$ and consider real four-coordinate multilinear tensors, with
\[
            F_s=F_0+sH_1+\cdots+s^d H_d+o(s^d)
\]
uniformly on the independent unit circles as $s\to0$ on one side. Suppose
\[
                   \sup_v\left|\ |F_s(v)|^2-1\ \right|=o(s^{2d}).
\]
Then the $d$-jet of $F_s$ is the $d$-jet of a genuinely normed quaternion word with one fixed variable order. Its values at any specified unit pairs are determined by the $d$-jets of its $1+n+\binom n2$ radius-two basis entries. In the exact rational-input case the reconstruction and evaluation take polynomial bit time in $n,d$ and the data lengths. If the jets are supplied in a fixed algebraic field the same conclusion holds using its exact arithmetic. The promise does not require deciding whether an arbitrary supplied full tensor family meets the norm condition.

## 1. Existence of one common ordering

For every sufficiently small nonzero $s$, apply cubic stability to $F_s$ with exact low-order entries. The recovered word $W_s$ has error $o(s^d)$ for fixed $n$, by the displayed norm hypothesis. Its leading unit $L(s)$ and imaginary unit axes $U_i(s)$ are obtained by normalizing the empty entry and the imaginary parts of the relative singleton entries. Those normalization denominators are nonzero at $s=0$, since $F_0$ is exactly normed. Taylor expansion of these same normalization operations therefore gives their unique finite jets, from the radius-one input, and the remainders are $o(s^d)$.

There are finitely many output orders. Along some sequence of $s\to0$ one fixed order $\pi$ is used. The polynomial jets of the resulting fixed-order product and $F_s$ agree: if their difference had a first nonzero coefficient through order $d$ then at a point where that coefficient is nonzero it could not be $o(s^d)$ along this sequence. In particular the same $\pi$ matches *every* coefficient. To realize an actual normed family rather than just formal parameters, take the truncated jets of the leading unit and the imaginary axes as polynomials, normalize each on a neighborhood of zero, and multiply them in $\pi$. Because their norm squares already equal one modulo $s^{d+1}$, normalizing does not change their jets. This produces an analytic exactly normed word with the stated jet.

## 2. The order and the output jet are cheaply determined

Work in the truncated scalar ring modulo $s^{d+1}$, with quaternion coefficients. From the leading and singleton data compute the unit parameter jets above; the normalization uses the formal inverse square root of a real series with constant term one, calculated by its coefficient recurrence. For each pair $i,j$, compare the two predicted word entries
\[
                 L U_i U_j,\qquad L U_j U_i
\]
against the measured pair-entry jet, all in the truncated ring. If exactly one agrees, impose its relative order. If both agree, the pair is unconstrained. On the promised inputs at least one agrees, and the constraints are acyclic by §1. A topological sort gives an allowed order.

For an unconstrained pair the two axis products agree modulo $s^{d+1}$ after canceling the invertible $L$. Their factors $a_i+b_iU_i$ and $a_j+b_jU_j$ consequently commute in the same truncated ring at every unit input pair. Any two linear extensions of a finite partial order can be related by adjacent swaps of incomparable elements, for instance by moving each next desired element left across the elements blocking it. Those swaps do not change the word jet. Thus the computed order matches the promised exact one, and polynomially many truncated arithmetic operations give every requested output coefficient. Taylor coefficients use only denominators and products of polynomial length: the normalization recurrences start with norm one, their coefficients have degree $O(d)$ in the input jets, and products have total degree bounded by a polynomial in $n,d$. One can also carry out a fixed effect or squared-norm formal evaluation of the output jet with the same bit bound.

## 3. The exponent cannot be weakened to an arbitrary big-oh

For $n\ge2$ choose a flat monomial $A$ and dephased components
\[
                    P_s=1,\qquad Q_s=s^d(z_1+z_2)/2.
\]
The norm defect is $O(s^{2d})$. But it has no representing exact normed-word $d$-jet: the dephased squared modulus of the displayed $d$-th perpendicular term has a nonzero mixed Fourier coefficient at $z_1/z_2$, as in the flat theorem. More explicitly, in the squared-norm identity for an exactly normed family matching this jet, all terms below degree $d$ except the leading monomial are zero. The mixed contribution at degree $2d$ from the squared $d$-th perpendicular coefficient cannot be canceled by linear first-component analytic terms; products of terms of degree greater than $d$ cannot contribute at degree $2d$. This shows that the strict little-oh hypothesis is meaningful even when $n$ is fixed.

A compiler might try to let a BQP decision appear as a finite-order variation of a compact normed model, using only cheap radius-two jets. The result above would be a deterministic receiver **if** it gave the all-independent-angle norm accuracy and a genuine decision gap in the relevant coefficient. The missing construction and the total uniform runtime remain the issues. No equality or separation of $P$ and $\mathrm{BQP}$ follows by itself.

Run `python3 verify_factor_quaternion_word_jets.py` for exact finite jets, ambiguous order swaps and higher-order obstructions.
