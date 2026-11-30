# Rank-metric certificates for signed physical path tails

The [joint Fourier gauge](FactorJointPathCollisionBounds.md) uses
linear exposed frequencies. Here they can be genuinely quadratic and
the joint translation space can vanish. A pairwise Gaussian bound
on the exposed frequencies then gives a deterministic **physical**
error certificate. The certificate uses the effective exposed polar
matrix after conditional Gaussian elimination, not the raw one.

## 1. A second moment with the original normalization

Use a uniform selector \(t\in\mathbb F_2^k\) and an exposed block \(y\).
Suppose exact data elimination expresses one physical contribution as
\[
 \Gamma\,\mathbb E_y (-1)^{H(y)}\Phi(y),\qquad
 \Phi(y)=\mathbb E_t w(t)(-1)^{q_t(y)} .
\]
Here \(q_t\) is quadratic in \(y\), with coefficients given explicitly
as Boolean polynomials of fixed degree in \(t\). The common phase \(H\)
can be harder and is not averaged by this method. The signed weights
\(w(t)\) need not be calculated individually; a certified second
moment upper bound suffices. For example a uniform data polar rank
\(\rho\) gives \(|w(t)|^2\le2^{-\rho}\) after averaging valid Gaussian
data, and an exact algebraic zero can further restrict their support.

Cauchy–Schwarz gives an error at most \(|\Gamma|\,\|\Phi\|_2\) upon
omission. The required second moment is
\[
 \|\Phi\|_2^2
  =\mathbb E_{t,t'} w(t)w(t')
                   \,\mathbb E_y(-1)^{q_t(y)+q_{t'}(y)}.
\]
For this real phase, signs inside the Gram matrix may cancel. We use
a conservative bound from the absolute value, which is at most
\(2^{-\mathrm{rank}(B_t+B_{t'})/2}\), where \(B_t\) is the alternating
polar matrix of \(q_t\). Missing affine support sets can only make
this inner average zero.

On chosen coordinate blocks \(Y_L,Y_R\), both of dimension \(m\),
suppose the within-block portions of \(B_t\) are independent of \(t\).
Let \(M(t)\) be the cross portion. The polar difference on these
\(2m\) coordinates is an off-diagonal alternating block, of rank
\(2\,\mathrm{rank}(M(t)+M(t'))\). It is a principal submatrix of the
full polar difference. All other terms may be discarded for this
lower rank bound. Thus the absolute Gram kernel is at most
\[
                      2^{-\mathrm{rank}(M(t)+M(t'))}.
\]
This uses quadratic pairwise correlations, not the existence of
any common linear-frequency direction. The rank-metric viewpoint
is classical; see [Gabidulin, *Theory of Codes with Maximum Rank
Distance*](https://www.mathnet.ru/php/archive.phtml?jrnid=ppi&option_lang=eng&paperid=967&wshow=paper).

## 2. Recognizing a commuting matrix certificate

Supply an invertible reference matrix \(M_*\), or use any one that
can be found among the explicitly checked candidates. It does not
need to occur as \(M(t)\). Normalize each nonconstant coefficient
matrix of \(M(t)\) by left multiplication by \(M_*^{-1}\). Require
these matrices to commute. This hypothesis is testable and is not
asserted for arbitrary pencils. Generate their unital algebra
\(\mathcal A\subseteq\mathrm{Mat}_m(\mathbb F_2)\) by spanning products
with generators until the basis dimension stops growing.

Since \(\mathcal A\) is commutative, squaring is linear. Compute the
kernel of \(a\mapsto a^2+a\) on the matrix basis. Its elements are
the idempotents. Start with \(I\) and refine every current projection
\(E\) by its two products with \(e\) and \(I+e\), over a basis of
idempotents, dropping zeros. The resulting idempotents \(E_i\)
are nonzero and orthogonal with sum \(I\). Each is primitive:
every idempotent is a linear combination of the basis, and acts
on each final projector as zero or identity. Set
\(d_i=\mathrm{rank}(E_i)\).

Nilpotents form the ideal \(J=\ker(a\mapsto a^{2^\ell})\) with
\(2^\ell\ge m\), since the matrices act on an \(m\)-dimensional
space. This is also a binary linear kernel. Each component
\(E_i\mathcal A/E_iJ\) is a finite field. One elementary proof is
that idempotents lift from the quotient: if \(e^2+e\) is nilpotent
then \(e^{2^\ell}\) is idempotent and has the same residue. Thus
the reduced finite commutative component has no idempotents except
zero and identity. Each nonzero element of such a component has
a nonzero idempotent power: choose a sufficiently large exponent
that is a multiple of the eventual period of its powers. This
power is not zero because the quotient is reduced. Consequently
the power is the identity and the element is a unit. A unit in
the quotient lifts to a unit in the component by a finite
geometric inverse for \(1+\) a nilpotent. The use of the fixed
space of Frobenius is familiar from [Berlekamp, *Factoring
Polynomials Over Finite Fields*](https://onlinelibrary.wiley.com/doi/abs/10.1002/j.1538-7305.1967.tb03174.x);
no polynomial or integer factorization assumption is used here.

Write \(L_i(t)\) for the residue of
\(E_i M_*^{-1}(M(t)+M(0))\) in \(E_i\mathcal A/E_iJ\) in binary
coordinates. If \(L_i(t)\ne L_i(t')\), the corresponding difference
operator is invertible on the image of \(E_i\). Its block rank is
therefore \(d_i\), even when \(\mathcal A\) has nilpotents. Summing
over these orthogonal invariant subspaces gives
\[
 \mathrm{rank}(M(t)+M(t'))\ge
          \sum_i d_i\,1_{L_i(t)\ne L_i(t')}.
\]

For each residue label retain affine linear readouts of \(t\):
linear combinations of its output coordinates whose degree-\(\ge2\)
coefficients vanish. Their span is computable by elimination of
the nonlinear coefficient columns; no nonlinear evaluation or
fiber enumeration is necessary. Select a set of these readouts
\(B_i t\) in each component, with **jointly independent** covectors
over the selector space. If weights are known to vanish off an
affine support \(C\), instead make the covectors jointly
independent after restricting to its direction space. One may
greedily retain independent rows in any order; the optimum is not
needed. Let \(r_i\) be the number retained in component \(i\),
and \(\mu=\Pr[t\in C]\), or \(\mu=1\) without a given support.
Equality of \(L_i(t),L_i(t')\) implies \(B_i(t+t')=0\).
The absolute Gram entry is now bounded by
\[
 K(t,t')=\prod_i
      \big(2^{-d_i}+(1-2^{-d_i})1_{B_i(t+t')=0}\big).
\]
For each \(t\in C\), its row sum with uniform global measure
and with columns restricted to \(C\) is exactly
\[
 \mu\kappa,\qquad
 \kappa=\prod_i\big(2^{-d_i}+(1-2^{-d_i})2^{-r_i}\big).
\]
Indeed, for \(t'\) uniform in \(C\), \(t+t'\) is uniform in its
direction space; the retained readout vectors in different
components are independent. With the symmetric kernel \(K\),
apply \(2|w(t)w(t')|\le |w(t)|^2+|w(t')|^2\) to obtain
\[
 |\Gamma|^2\|\Phi\|_2^2
       \le|\Gamma|^2\mu\kappa\,\mathbb E_t|w(t)|^2.
\]
If all nonzero weights have squared magnitude at most
\(2^{-\rho}\), the right side is at most
\(|\Gamma|^2\mu^2 2^{-\rho}\kappa\). This accounts for the
physical normalization before making a truncation decision.
All matrices, projected residue labels and dyadic factors have
polynomial bit size for fixed ANF degree. Basis growth takes
at most \(m^2\) dimension increments. We do not assume a
polynomial search for a useful coordinate pair of blocks or for
an invertible reference in an arbitrary matrix space.

## 3. Pay the Gaussian scale, then use the effective polar matrix

For a more general starting phase, condition on \(t\) and write it
as \(H(y)+C_t(y)+Q_t(x)+\ell_t(y)^{\mathsf T}x\). The explicit
data-only quadratic \(Q_t\) has polar matrix \(A_t\), and
\(\ell_t(y)\) is affine in \(y\). Suppose \(A_t\) is pointwise
invertible, with a fixed-degree polynomial inverse \(G_t\) that
is supplied or found by a linear Boolean coefficient solve and
verified by \(A_tG_t=I\). Uniform translation of \(x\) by
\(G_t\ell_t(y)\) gives the effective phase
\[
          q_t(y)=C_t(y)+Q_t(G_t\ell_t(y)).
\]
The data Gauss sign can depend on \(t\) but not on \(y\), and
its squared magnitude is \(2^{-\dim x}\). This calculation,
which is a standard completion of the square, permits applying
the matrix certificate to genuine public/data-coupled paths.
The certificate has to be applied **after** this step. A
quadratic phase in \(y\) produced by the completion can cancel
one already present in the raw ANF.

For an exact example let \(k\) be even, use multiplication
matrices \(M(t)\) for \(t\in\mathbb F_{2^k}\), and write
\(y=(a,b)\) with \(a,b\in\mathbb F_2^k\). Given a binary field
basis (for example specified by a verified irreducible polynomial), define \(\zeta(y)_i=a^{\mathsf T}M(e_i)b\).
Consider the genuine
[four-data-Hadamard echo](FactorConditionalGaussianSigns.md)
on \(k\) work wires. Along the three internal data paths use
characters \(a,M(t)b,a\), respectively.
The exposed chars and the field basis are classical reversible
controls, prepared and returned with Hadamards. The literal
return, after writing the first plus third internal path as
\(u\), has physical factor \(2^k\) and data phase
\[
          u^{\mathsf T}v+a^{\mathsf T}u+(M(t)b)^{\mathsf T}v .
\]
It has data polar rank \(2k\), no raw selector-dependent public
quadratic, and effective public phase \(a^{\mathsf T}M(t)b\).
Add the selector quadratic \(p(t)=\sum_i t_{2i}t_{2i+1}\) and
the common public phase \(p(\zeta(y))\). These are explicit
bounded-degree phases, implementable with reversible Boolean
gates and phase kickback. Binary Gaussian orthogonality gives
\[
 \mathbb E_t (-1)^{p(t)+t\cdot\zeta(y)}
                =2^{-k/2}(-1)^{p(\zeta(y))}.
\]
The true return is \(2^{-k/2}\); an ordinary interference
measurement can read it as a bias, with no postselection.
The bound from Section 2 is the square root of
\(2^{-k}(2-2^{-k})\), within a factor \(\sqrt2\).
The linear-frequency detector on the effective phase has no
nonzero exposed-translation direction for this split: the
difference from a nonzero field multiplier is nondegenerate.
It gives no such decay. A two-bit enable flag can add \(3/4\)
identity bias and put the tail on its remaining branch, or
flip the whole sign for the other side of a constant gap.

In the same raw echo, instead add only
\(a^{\mathsf T}M(t)b\) as a public phase. The raw selector-dependent
public polar difference is then nondegenerate for every unequal
pair of selectors, but the effective phase cancels exactly and
the physical return is **one**. Thus separately paying a data
rank and using the raw public pair-rank bound gives a false
certificate. This example also uses ordinary reversible
controls, not an artificial Gaussian prefactor.

## 4. Replay and scope

Run `python3 verify_factor_rank_metric_path_bounds.py` in the
research directory. It tests 768 pair ranks on disguised commuting
algebras with reduced field and nilpotent components, 32 exact
weighted Gram systems including affine support, eight independent
direct moment evaluations, 588 conditional completions of the
square (with moving polynomial inverses), and two four-parameter
series of physical field examples. The small physical examples
are summed through their literal normalized path ANFs. In
particular the raw-rank counterexample is tested at true return
one, not merely at raw bias \(2^{-k}\).

Commuting useful matrix blocks, a good split and a paid data
scale are hypotheses, not generic properties of BQP paths.
The result gives rigorous error control in a regime where the
previous translation method is trivial, but does not bound a
general path ledger or prove \(P=\mathrm{BQP}\).
