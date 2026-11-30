# Cubic descent at a terminal activation certificate and physical Gaussian screening

**Results.** A terminal paired set from the
[overlapping activation rule](FactorPairedActivationCertificates.md)
does more than give a large-rank screen. If its size is \(m\),
a specified quartic residual becomes a signed sum of at most
\(2^{2m}\) explicit cubic phase averages, even when the full outer
quadratic polar rank is huge. Its coefficient \(\ell_1\)-norm is
at most \(2^{m/2}\), the physical multiplier stays in the
formula, and no cubic approximation is assumed. For a further
checkable subclass of those cubics, integrate private
conditional quadratics and screen or contract only a space
of public parity observables. This can give polynomial bit
complexity with exponentially large physical normalization,
when a product of **exact local Gauss envelopes** is small.
Neither result supplies a generic circuit compiler or
decides \(P\) versus \(BQP\).

## 1. A cubic normal form from maximality alone

Suppose the observable after a justified Gaussian gauge is
\[
 \beta=\Gamma'\mathbb E_{y,z,w}(-1)^F,\qquad
 F=q\left(Mz+\sum_i y_i u_i(v_i^\mathsf{T}z)+\ell(y,w)\right)
                              +R(y,z,w).
\]
Here all words are independent uniform binary words; raw flags
\(y_i\) are single bits; \(q\) is quadratic; \(M\) is a fixed map;
\(\ell\) is affine; and \(R\) is any cubic (including pure \(z\)
cubics). Cubic descent itself needs no \(zz\)-polar condition on
\(R\). Using this form as a companion to the previous high-rank
bound additionally needs that bound's incidence condition, which
rules out pure \(z\) cubics. Transfer \(q(0)\) into \(R\) so
\(q(0)=0\), and write \(A=B_q\) for the alternating polar.

Let \(I\) be a terminal set of the pair-addition algorithm:
\((v_i:i\in I)\) are independent, the polar on the span
\(U=\operatorname{span}(u_i:i\in I)\) is nondegenerate of
dimension \(m=|I|\), and no pair can be added preserving both
conditions. We use **terminality**, not maximum cardinality.
Split the target space as \(U\oplus U^\perp\) relative to \(A\),
which remains valid when the original polar has a radical.
The two projectors are computable by binary linear equations.
Orthogonality and \(q(0)=0\) give separate quadratic phases
\(q_U+q_\perp\) on these projections.

For each \(b\in\mathbb F_2^m\), restrict to the affine fibre
\(v_i^\mathsf{T}z=b_i,\ i\in I\). Choose a representative
\(z_b\) and an explicit linear parametrization of its direction
space \(Z_0\), the common kernel of these \(m\) functionals.
Within this fibre the conditional distribution is still uniform
in the remaining coordinates. Let \(\lambda_i\) be the
restriction of \(v_i\) to \(Z_0\), and \(\bar u_i\) the projection
of \(u_i\) to \(U^\perp\). For any two distinct nonzero
\(\lambda_i,\lambda_j\), the two functionals are independent
on \(Z_0\) over \(\mathbb F_2\); hence \(v_i,v_j\) are independent
modulo the selected span. Adding them would preserve the
polar condition if \(A(\bar u_i,\bar u_j)\ne0\), by the
Schur-complement argument for the terminal certificate.
Thus this pairing is zero.

Group indices by the nonzero value \(\lambda_i=\lambda\).
Writing \(t_\lambda=\lambda z_0\) for the free-coordinate
readout and \(W_\lambda(y)=\sum_{i:\lambda_i=\lambda}y_i\bar u_i\),
the entire \(U^\perp\)-projected argument on the fibre has form
\[
                      S_b+\sum_\lambda t_\lambda W_\lambda,
\]
where \(S_b\) is affine in all its remaining variables.
For example \(y_i v_i^\mathsf{T}z_b\) belongs to \(S_b\).
Between different \(\lambda\)'s the polar pairings used in
\(q_\perp\) vanish. Inside a group the same \(t_\lambda\)
multiplies every input and \(t_\lambda^2=t_\lambda\).
Consequently the projected quadratic evaluates to
\[
 q_\perp(S_b)+
   \sum_\lambda t_\lambda\left(q_\perp(W_\lambda)+
                                      B_q(S_b,W_\lambda)\right).     \tag{1}
\]
The first term is quadratic and each summand in the second
term is cubic or lower. No rank bound on \(q_\perp\) was needed.

It remains to remove the possibly quartic \(U\)-projection
part. In its \(m\) chosen coordinates, \(q_U\) is nondegenerate.
The normalized Walsh coefficients of \((-1)^{q_U}\) are the
\(2^m\) signs of absolute weight \(2^{-m/2}\), computable
by exact binary Gaussian sums. Each character introduces only a
linear combination of the projected argument entries, of degree
at most two on the fibre. Combining with (1) and the restricted
\(R\) gives a cubic ANF \(P_{b,s}\). With those Walsh signs
\(\sigma_s\in\{-1,1\}\), the formula is
\[
 \beta=\Gamma'\,2^{-3m/2}\!
     \sum_{b,s\in\mathbb F_2^m}\sigma_s\,
                          \mathbb E(-1)^{P_{b,s}} .                   \tag{2}
\]
The exact \(2^{-m}\) fibre weights are essential: this is
an average over **every** fibre, not the output of a
postselected circuit. A condition \(b\) never reduces the
physical multiplier without this factor. The unscaled
\(\ell_1\) weight in (2) is \(2^{m/2}\). Its proper use with
a deterministic cubic estimator is to require per-phase
error at most \(\epsilon/(G2^{m/2})\), where
\(G\ge|\Gamma'|\); the final error is then at most \(\epsilon\).
Total algebraic overhead is \(2^{2m}\operatorname{poly}(L)\)
for explicit input length \(L\), apart from the estimator.
Each composition has fixed degree, giving polynomial-size
ANFs in the written variables.

If \(m=0\), the quartic expression is already cubic after
collecting terms, not necessarily easy at a large
\(|\Gamma'|\). For instance use an arbitrarily large
number of hyperbolic output pairs whose two input
covectors within each pair agree, and whose polar with
the other pairs is zero. The full \(q\)-polar rank grows
without bound while there is no admissible pair at all.
This is the exact scope missing from a full-rank Walsh
expansion. It does **not** claim general cubic signs can
be estimated at exponentially fine counting precision.

## 2. Conditional Gaussian blocks with a physical absolute certificate

Suppose a cubic residual, or one term in (2), is supplied in
the more specific form
\[
    P(y,z)=R_0(z)+\sum_j Q_j(y_j,t_j(z)),
       \qquad t_j(z)=a_j^\mathsf{T}z+b_j.
\]
The \(y_j\)'s are disjoint private blocks, \(R_0\) is quadratic,
and for \(b=0,1\), \(Q_j(\cdot,b)\) is an explicitly given
quadratic. The \(a_j\)'s need not be independent, need not
be sparse, and need not be distinct. The form is cubic
since interpolation between the two conditional quadratics
adds at most one to their degree. Given a proposed partition,
whether a cubic ANF has this form is checkable: terms must
be wholly public or use private variables from only one
block, the private part of each monomial has degree at
most two, and the public coefficient of every private
monomial is affine with linear part zero or the specified
\(a_j\). Pure public terms go into \(R_0\).
This typing is an additional structure, not implied by (1)
or automatically discovered for any circuit.

Compute the exact signed dyadic Gauss values
\[
            g_j(b)=\mathbb E_{y_j}(-1)^{Q_j(y_j,b)},\quad b=0,1.
\]
A normalized quadratic average is zero or
\(\pm2^{-r/2}\), with \(r\) its polar rank. In particular
any two nonzero unequal magnitudes differ by a factor at
least two. A direct proof/elimination is to substitute the
Boolean polar pivots one hyperbolic pair at a time:
\(\mathbb E_{x,y}(-1)^{xy+xL+yM}=(-1)^{LM}/2\)
pointwise in other variables; the remaining linear
phase averages to zero unless constant. This gives signed
numerators and bit lengths, not only an unsigned rank test.

For a constant \(t_j\), substitute it at once. If any
nonconstant factor has both values zero, the bias is zero.
Otherwise put \(M_0=\prod_j\max_b|g_j(b)|\), using the
actual magnitude for a constant parity. If \(M_0=0\)
return zero. Pull each normalized factor's sign into
\(R_0\), using an arbitrary sign at a zero branch.
The sign on the two branches is an affine sign in \(t_j\),
so the resulting \(R_0'\) is still quadratic. What remains
is a product of nonnegative factors each with maximum one.
If the magnitudes agree, both factors are one. For each
of the **active** checks (differing magnitudes with a
nonconstant parity), the normalized magnitudes are \(1,\rho_j\)
in some order, with \(0\le\rho_j\le1/2\).

Let \(k\) be the rank of the active \(a_j\)'s. For every
independent set \(B\) of active checks, uniform \(z\) has
independent fair answers on those parities, with either
affine orientation. Drop all other factors, which are
bounded by one, and discard the sign only for this upper
bound. The physical observable satisfies
\[
 \left|\Gamma'\mathbb E(-1)^P\right|\le
       G M_0\!\prod_{j\in B}\frac{1+\rho_j}{2}.
                                                                    \tag{3}
\]
In particular a basis gives \(G M_0(3/4)^k\). A minimum
product basis can be found by the usual weighted linear
matroid greedy rule, using exact ordering of the factors
\((1+\rho_j)/2\) (equivalently decreasing negative logs).
The simple unweighted basis suffices for the complexity
bound. Compare (3) to \(\epsilon\) by exact rational
arithmetic; if it certifies outputting zero, do not
enumerate the affine responses.

Otherwise use any active basis to enumerate the \(2^k\)
parity fibres. All normalized magnitudes in (3) are
constant in each fibre, while the sign remains \(R_0'\).
Evaluate its normalized quadratic Gauss average exactly
in binary coordinates on that fibre, multiply by the
exact magnitudes, and average the fibres with weights
\(2^{-k}\). Include \(M_0\) and the known physical
multiplier. This gives the exact signed dyadic answer
when \(\Gamma'\) is dyadic, or a separately rounded answer
when the supplied scalar is efficiently approximable.
It is not amplitude magnitude sampling or a relative
approximation. In particular local signs that agree in
absolute value are **not** dropped from the computation.

If the full-basis test in (3) fails to certify zero, \(k\le
\log(G M_0/\epsilon)/\log(4/3)\) by using a full basis.
The time is therefore polynomial in \(L\), the written
scalar/rational bit lengths, and
\(\max(1,G M_0/\epsilon)\), even when \(G\) is exponentially
large. A value \(2^\gamma\) from a polynomial-size
circuit has polynomially many binary bits, as do all
products of the dyadic Gauss coefficients in the algorithm.
The bound is sharp in this class: with independent \(z_j\)
and \(Q_j=t_j y_{j,1}y_{j,2}\), \(t_j=z_j\), the physical
bias with \(\Gamma'=1\), \(R_0=0\) is exactly \((3/4)^k\).
A small-rank *exact* solver in this theorem depends on the
rank of active parities, not on the ambient number or
polar rank of private bits.

## 3. Coherent test at a genuinely exponential normalizer

Take \(r\) private data pairs \(a_j,b_j\) and one wide
uniform public parity \(t(z)\), used by **all** pairs, with
\(t\) nonconstant. A plus-readout control interferes the
diagonal phase \(\sum_j t(z)a_jb_j\) with zero. For an actual
work-layer realization, for each \(j\) prepare two work
bits in plus, apply \(x_1x_2+x_1a_j+x_2b_j\), do two
Hadamards, apply \(r_1r_2+r_1b_j+r_2a_j\) at the two work
outputs \(r_1,r_2\), and do another two Hadamards. This
leaves phase \(a_jb_j\) and resets work to zero. Switch
\(a_j,b_j\) by the readout control before applying this
gauge, and add the controlled \(a_jb_j+t(z)a_jb_j\).
All conditional monomial arities are bounded after
evaluating the parity by CNOTs. The controlled relative
phase is therefore exactly the desired one on all
computational data words; no indicator or measurement
postselection is involved. A known output sign flip
changes the sign of the bias.

The circuit's signed representation with the work bits
uneliminated is
\[
  2^r\mathbb E_{x,y,z}\!
   \left[(-1)^{\sum_j
    (x_{j,1}x_{j,2}+x_{j,1}a_j+x_{j,2}b_j+a_jb_j+t(z)a_jb_j)}\right].
\]
Each local expression is quadratic in its four private bits
when \(t\) is fixed. Its two normalized Gauss values are
\(1/2,1/4\): the first work sum gives
\((-1)^{a_jb_j}/2\) and the \(t a_jb_j\) average is
\(1,1/2\). Thus \(M_0=2^{-r}\) despite the true normalizer
\(\Gamma'=2^r\), and all active checks have joint rank
one. The exact normalized result is
\((1+2^{-r})/2\), larger than \(1/2\) at every finite \(r\).
The acceptance probabilities for either sign therefore
give genuine constant gaps about \(1/2\). Estimating the
raw cubic average to an ordinary constant tolerance would
not recover either sign at large \(r\). The example does
not imply the required block structure occurs on an
arbitrary compiled quantum circuit.

## Verification and scope

Run `python3 verify_factor_terminal_cubic_blocks.py` without
`-O`. It checks exact ANF identity and signed equality on 144
activation residuals (56 initially truly quartic, terminal
sizes 0, 2 and 4), compares 420 signed block contractions
against direct public-word sums (685 negative local branch
rows), and checks both work-control values and six exponential
normalizer cases through \(r=256\); there are also four
exact equality fixtures for (3).

The [signed role contraction](FactorSignedRoleContraction.md)
integrates a bit that occurs at most linearly in all chosen
role variables, which leaves a literal equation/indicator.
Here private **quadratic** blocks can leave two nonzero
unequal signed weights; the effective normalization and the
active parity span are the additional certificate. Section 1
does not contradict the earlier
[cubic-to-quartic obstruction](FactorCubicGaussWedge.md):
it acts on already quartic phases using a special rank-one
presentation and a potentially exponential expansion.
Ordinary Gauss identities, Walsh expansion, and maximum
weight matroid basis arguments are not claims of priority.
At small numerical normalization, fixed-degree Boolean PRGs
such as [Viola's](https://www.cs.columbia.edu/~viola/papers/d.pdf)
already give ordinary additive estimates; the large
normalization case here depends on the explicitly certified
local envelopes, not on such an unscaled approximation.
