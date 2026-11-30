# Paired activation certificates for overlapping quartic phase couplings

A deterministic polynomial-time test finds a quantitative signed
rank screen for quadratic Gaussian gauges with overlapping linear
couplings. It no longer needs the diagonal activation map
\(D_y z\). The screen applies to the normalized circuit observable,
not to a rescaled raw phase with unspecified accuracy. A three-flag
coherent example has physical bias \(5/8\). This gives a positive
structured subcase for the attempted deterministic evaluation of
general quantum circuits; it is not an arbitrary-circuit compiler
or a resolution of \(P\) versus \(BQP\).

## 1. Given the residual presentation

All variables/linear maps inside signs are binary. Let \(z\in
\mathbb F_2^d\), \(y\) consist of uniform independent raw activation
bits, and \(w\) denote independent spectator bits. A nonempty
coordinate block \(H_i\) (disjoint from all other blocks) defines
\(m_i(y)=\prod_{a\in H_i}y_a\). For checking weighted degree, each bit
in \(H_i\) has weight \(1/|H_i|\). Give unused activation bits any
positive weights. We consider the observable
\[
 \begin{split}
 \beta &= \Gamma'\mathbb E_{y,z,w}(-1)^{F(y,z,w)},\\
 F &= q\bigl(Mz+\sum_{i=1}^{l}m_i(y)u_i(v_i^\mathsf{T}z)
                           +\ell_0(y,w)\bigr)+R(y,z,w).
 \end{split}                                                     \tag{1}
\]
Here the outer \(q\) is a Boolean quadratic with alternating polar
\(A\); \(M\) is any fixed matrix; the columns \(u_i\) are in the
target space of \(q\); each \(v_i\) is a column encoding a linear
functional on \(z\). In particular the \(v_i\)'s may be dependent,
and different terms can affect the very same input and output
coordinates. The offset \(\ell_0\) has no \(z\) dependence. The
remainder \(R\) has \(z\)-degree at most two, and the coefficient of
each \(z_j z_t\) has weighted \(y\)-degree strictly below two (for
each fixed \(w\)). These conditions hold for every ordinary cubic
\(R\) with no pure \(zzz\) term when all \(H_i\) are singletons.
If a rank-one map is given as a nonzero binary matrix instead of
a product, one nonzero column and the scalar multiples of that
column recover \(u_i,v_i\) by elementary linear algebra.

The multiplier \(\Gamma'\) is supplied by a signed circuit
identity or other proven normalization. It is not estimated
from the raw bias. Equations below are for additive error in
\(\beta\); for a final \(Z\)-expectation the probability error is
half that error.

## 2. The certificate and the physical error

Let \(C_{ij}=u_i^\mathsf{T}Au_j\). Call \(I\) **admissible** if the
\(v_i\) for \(i\in I\) are linearly independent and \(C[I,I]\) is
nonsingular. In particular \(|I|=2k\) is even. If \(k>0\), put
\(p_*=\min_{i\in I}2^{-|H_i|}\). Then
\[
                    |\beta|\le|\Gamma'| (1-p_*^2/2)^k.            \tag{2}
\]
For the empty certificate use \(1\) in place of \((1-p_*^2/2)^k\).
With singleton controls equation (2) is \(|\Gamma'|(7/8)^k\).
The bound is uniform under conditioning on any value of \(w\)
and of all those raw activation bits not in the selected blocks.

To prove it, fix these values. The unselected terms become
part of \(M\), still arbitrary. Complete the independent
functionals \(v_i^\mathsf{T}z\), \(i\in I\), to invertible binary
coordinates on \(z\). Uniform \(z\) stays uniform. In the selected
principal block of the new \(z\)-polar, the coefficient of highest
\(y\)-weight in entry \((i,j)\) is
\(C_{ij}m_i(y)m_j(y)\). The other terms from \(q\) use at most one
of the selected \(m_i\)'s in each polar monomial: the cross terms
with the fixed \(M\) have weight at most one, and the terms using
only \(M\) have zero weight. The shift \(\ell_0\) has no polar
contribution. Changing binary \(z\)-coordinates can create
linear terms through \(z_j^2=z_j\), but a quadratic polar entry
from \(R\) is a fixed linear combination of the old polar
entries. Conditioning cannot raise weighted degree. Consequently
the selected block meets all hypotheses of the
[Pfaffian footprint rank theorem](FactorPfaffianRankFootprints.md)
with leading matrix \(C[I,I]\).

The rank of the whole polar is at least that of this principal
block. The footprint theorem bounds its rank from below in
distribution by \(\operatorname{rank} C[S,S]\), where \(S\subseteq I\)
independently retains \(i\) with probability \(2^{-|H_i|}\).
Using
[principal-rank Bernoulli domination](FactorQuarticPrincipalRank.md)
with parameter \(p_*\) gives a further lower bound on the
half-rank, distributed as \(\mathrm{Bin}(k,p_*^2)\).
For unequal retention probabilities, couple \(S\) to a
Bernoulli-\(p_*\) subset of \(S\) and use the monotonicity of
principal-submatrix rank. A normalized quadratic Gauss sum has
absolute value zero or \(2^{-\operatorname{rank}/2}\). Taking
the mean and then undoing conditioning proves (2).
It is sharp within the class: coordinate \(u_i,v_i\), disjoint
pairs in \(q\), equal-sized blocks and \(M=\ell_0=R=0\) attain the
bound. No restriction on \(v_i\) or lower terms outside \(I\)
entered the proof.

One may use a rational upper bound \(G\ge|\Gamma'|\); the decision
to output zero when \(G(1-p_*^2/2)^k\le\epsilon\) is an exact rational
comparison, of polynomial bit cost in the explicit arrays, block
sizes, and the written accuracy and normalizer bound. In particular
no approximate signed cancellation is inferred from a small
unnormalized phase.

## 3. Deterministic discovery, and its exact algebraic meaning

**A polynomial-time certificate.** Start at \(I=\varnothing\).
Add a pair of remaining indices whenever the enlarged set is
admissible. Test admissibility by binary matrix rank, and stop
when no pair can be added. For a fixed indexing this is a uniform,
deterministic algorithm. Its output \(I\) has size at least
one third of the maximum admissible size \(s\).

For the proof, let \(I\) be terminal, \(m=|I|\), and let \(J\) be
maximum. The vectors \(u_i\) for \(i\in I\) span a nondegenerate
\(m\)-dimensional subspace \(U\), so the entire target splits as
\(U\oplus U^\perp\), even when the ambient form is degenerate.
By eliminating the \(U\)-projections (a Schur complement), adding
\(i,j\) preserves the Gram condition exactly when their
\(U^\perp\)-projections pair nontrivially. Choose \(J'\subseteq J\)
as a basis of the image of the \(v_i\)'s of \(J\) modulo the span of
the \(v_i\)'s of \(I\). Because \(v(J)\) is independent, this
deletes at most \(m\) indices. Thus \(J'\) is disjoint from \(I\).
Every distinct pair in \(J'\) is independent modulo the selected
\(v\)'s, so terminality forces its \(U^\perp\) pairing to vanish.
Therefore \(C[J',J']\) comes entirely from the projections into
\(U\) and has rank at most \(m\). On the other hand deleting each
index loses at most two from the rank of \(C[J,J]\), since it
deletes one row and one column. Hence \(s-2m\le m\).

This ratio is attained by the pair-addition rule with a particular
index order. Take \(u\)-space with hyperbolic pairs \((e_i,f_i)\),
\(i=0,1,2\), and independent \(v\)-coordinates \(s_0,\ldots,s_5\).
Offer the first pair \((e_0,s_0),(f_0,s_1)\). Then offer the six
activations
\[
   (e_1,s_2), (f_1,s_2+s_0), (e_2,s_3), (f_2,s_3+s_1),
                         (e_0,s_4),(f_0,s_5).
\]
The last six coordinates are admissible, and six is the ambient
rank cap. If the first pair is taken, the only nonzero residual
pairings are those among the next two original hyperbolic pairs;
each now has parallel \(v\)'s modulo the first two. The algorithm
stops with two. This is not a lower bound on other algorithms.

**Meaning of the optimal size.** Use separate formal indeterminates
\(t_i\), put \(D_t=\operatorname{diag}(t_i)\), and assemble \(V\)
with columns \(v_i\). The generic rank of the leading-symbol
pencil \(V D_t C D_t V^\mathsf{T}\), over \(\mathbb F_2(t_1,\dots,t_l)\),
is exactly \(s\). For a row subset \(J_0\) of even size, the
[Ishikawa–Wakayama Pfaffian minor-summation identity](https://doi.org/10.1080/03081089508818403) gives
\[
 \operatorname{pf}\bigl((V D_t C D_t V^\mathsf{T})[J_0,J_0]\bigr)
    = \sum_{|I|=|J_0|}\!\det(V[J_0,I])\operatorname{pf}(C[I,I])
                                                     \prod_{i\in I}t_i .
\]
Use the integral polynomial identity followed by reduction
modulo two. Distinct \(I\)'s have distinct monomials, so a
nonzero term cannot cancel with another. An alternating
matrix has a nonsingular principal submatrix of size equal to
its rank; and some row minor of \(V[:,I]\) is nonsingular
exactly when its columns are independent. These observations
prove the equality. Do not substitute only Boolean \(t_i=0,1\)
when defining generic rank. The practical guarantee in (2)
uses fair Boolean blocks and a footprint argument, not generic
rank by itself.

Finding maximum admissible size is an instance of the
maximum-cardinality intersection of the linear delta-matroid
of nonsingular principal submatrices with the linear matroid
of independent columns (the matroid interpreted as its
independent-set delta-matroid). See the randomized general
theory of [Koana–Wahlström](https://doi.org/10.4230/LIPIcs.STACS.2025.62).
The ordinary Pfaffian identity and that optimization problem
are not new claims. The simple deterministic discovery bound
above is used here so (2) entails a deterministic circuit
rule; it is not presented as an exact deterministic solution
of that optimization literature.

## 4. Complement and the obstruction to making the rule universal

If \(m_i=y_i\), \(\ell_0\) is affine, and \(R\) is quadratic,
the outer sign \((-1)^q\) on its target space has a Walsh
expansion with \(2^{\operatorname{rank}A}\) terms on a
computable affine support. In an inner summand the phase is
\(R+s^\mathsf{T}(Mz+\sum_i y_i u_i(v_i^\mathsf{T}z)+\ell_0)\),
an ordinary quadratic. This gives exact signed Gauss evaluation
in \(2^{\operatorname{rank}A}\) times a polynomial in written
size. In the same setting except for cubic \(R\), a given
coordinate set of size \(b\) hitting all its cubic monomials
gives the same exact calculation after \(2^b\) conditionings.
Average these conditionings with their proper normalization.
This is the standard Walsh/Gauss complement, not a consequence
of low generic rank.

For example, if the residuals of written size \(L\) are promised
to satisfy \(\operatorname{rank}A=O(s+\log(L+2))\), with singleton
controls, affine \(\ell_0\), quadratic \(R\) or such \(b=O(\log L)\),
\(G\le\operatorname{poly}(L)\), and inverse-polynomial
\(\epsilon\), these two branches together are polynomial
at the physical precision. The algorithm itself does not need
to compute \(s\): try (2) first, then exact evaluation. When
(2) does not certify, \(m=O(\log L)\) and the proved
\(s\le3m\) and promise bound the exact branch. The claim also
covers simple planted subfamilies containing an independent
full-rank core with arbitrarily overlapping extra maps.
The acceptance gap of a restricted family is preserved when
the approximation is smaller than the promised gap to the
threshold.

In general \(A\) can have arbitrary rank while \(s\le2\)
(for example place all \(v_i\) in a two-dimensional space).
A tiny witness need not imply a short Walsh expansion.
Nor is there a proven small-scale, activation-block
representation (1) for the residual of every uniform BQP
circuit. These are outstanding proof obligations; the
present result neither rules out a better representation
nor supplies it.

## 5. Coherent overlapping physical test

For \(z=(z_1,z_2)\) and three independent fair flags,
take
\[
 a=y_1z_1+y_3(z_1+z_2),\qquad
 b=y_2z_2+y_3(z_1+z_2),\qquad q(a,b)=ab .
\]
The third activation overlaps both original covectors and
both target coordinates; there is no simultaneous independent
choice of all three covectors. Conditional on \(y_3=0\) the
signed average is \(7/8\). Conditional on \(y_3=1\) the
\((y_1,y_2)=(0,0)\) case gives \(a=b=z_1+z_2\), of sign mean
zero; the other three maps to \((a,b)\) are invertible and
give sign mean \(1/2\) each. Thus the physical bias is \(5/8\).

Concretely the two-work-bit dual bent phase is \(x_1 x_2\).
Add \(x_1a+x_2b\) to the work phase, apply two Hadamards,
and correct the Fourier output \(r\) by
\(r_1 r_2+r_1 b+r_2 a\). The signed phase is now constant
\((-1)^{ab}\) across all work outputs; another pair of Hadamards
returns work to zero. For a physical readout prepare data
and a control in plus, switch \(a,b\) by that control, and
measure \(X\) on the control. The required controlled phase
products have bounded arity, so can be implemented exactly
with Hadamard/Toffoli and clean bits. There is no
postselection. Before the Gauss elimination the true signed
representation is \(2\mathbb E(-1)^{x_1x_2+x_1a+x_2b}\).
After elimination it is (1) with \(\Gamma'=1\);
independent product copies use the true factor \(2^r\)
before gauge and bias \((5/8)^r\) after gauge, while (2) certifies
\((7/8)^r\). This illustration does not claim a speedup against
obvious direct evaluation of the small product fixture.

Run the standard-library verifier
`python3 verify_factor_paired_activations.py` in normal mode. It tests
1,200 exact witness instances with brute-force optimum, symbolic
Pfaffians for the subset with \(z\)-dimension at most five,
the explicit tight greedy case, 120 genuinely signed unequal
block instances with conditioned rank tails and dense random
lower perturbations, and both control values on every data
word of the coherent \(5/8\) test. The proofs do not depend on
random numerical estimates.
