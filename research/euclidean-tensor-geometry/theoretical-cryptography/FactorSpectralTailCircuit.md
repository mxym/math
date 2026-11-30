# Gap-free spectral shrinkage for a robust low-tail circuit simulation

**Result.** A pure nearest-neighbour one-dimensional quantum circuit with
small **Schmidt tails of its true states at the bonds actually updated**
admits deterministic polynomial-time simulation to the corresponding
physical output accuracy. No reference tensors, Schmidt subspaces, gaps,
or low *exact* Schmidt ranks are needed as input. The condition is a
restriction on the actual circuit, not a proof that any BQP circuit can
be compiled to satisfy it.

## 1. A relative Frobenius inequality with a sharp constant for this filter

Let \(X\) be a complex rectangular matrix with ordered singular values
\(\sigma_i\), including zeros, and let \(1\le r\le D\). If \(D\) is at least
the smaller dimension, use \(S_D(X)=X\). Otherwise set
\[
  \tau=\sigma_{D+1},\qquad
  S_D(X)=U\,\mathrm{diag}\bigl(\sqrt{(\sigma_i^2-\tau^2)_+}\bigr)\,V^*,
        \qquad X=U\,\mathrm{diag}(\sigma_i)\,V^* .                   \tag{1}
\]
The output has rank at most \(D\) and does not depend on the choice of
basis at a tie. In particular an entire block at the cutoff goes to zero.
For every rank-\(\le r\) matrix \(M\),
\[
 \|S_D(X)-M\|_F^2
              \le \frac{D+1}{D+1-r}\,\|X-M\|_F^2 .                 \tag{2}
\]

**Proof.** The cases \(D\) at least the smaller dimension or \(\tau=0\)
give identity. Otherwise write \(Y=S_D(X)\), \(N=X-Y\), use their common
singular frames, and denote their nonnegative singular-frame coefficients
by \(y_i,n_i\), not necessarily sorted. Put \(a=(D+1)/r>1\),
\(b=a(a-1)\) and \(\kappa=a/(a-1)\). The excess
\(\kappa\|X-M\|_F^2-\|Y-M\|_F^2\) is
\[
 (\kappa-1)\bigl(\|M-(Y+aN)\|_F^2-b\|N\|_F^2\bigr).              \tag{3}
\]
By Eckart--Young, to minimize the first squared distance over rank
\(\le r\) it suffices to keep the \(r\) largest coefficients of \(Y+aN\).
Write \(J\) for these indices, with arbitrary ties; there are \(r\) indices
after padding with zeros if needed. The right parenthesis at this minimum
is a sum of a contribution \(-bn_i^2\) from \(i\in J\) and a contribution
\[
 (y_i+a n_i)^2-bn_i^2=a\sigma_i^2-(a-1)y_i^2                      \tag{4}
\]
from each \(i\notin J\). Always \(0\le n_i\le\tau\). For each of the first
\(D+1\) indices, including the index at \(\tau\), (4) is
\(\sigma_i^2+(a-1)\tau^2\ge a\tau^2\). For the others, (4) is
\(a\sigma_i^2\ge0\). There are at least \(D+1-r\) unselected indices among
the first \(D+1\), and at most \(r\) negative contributions. Hence the
parenthesis is at least
\[
         \tau^2\bigl((D+1-r)a-rb\bigr)=0.
\]
This proves (2) uniformly, including repeated and vanishing singular
values. The proof works with complex matrices: (3) uses the real part
of the Hilbert--Schmidt pairing, and Eckart--Young holds over \(\mathbb C\).

The constant is attained for this filter by \(X=I_{D+1}\) and \(M=aP\)
where \(P\) is an orthogonal projection of rank \(r\):
\(Y=0\), \(\|M\|_F^2=ra^2\), and
\(\|X-M\|_F^2=r(a-1)^2+D+1-r=ra(a-1)\).
For comparison, for **any** rank-\(\le D\) output rule, take
\(X=I_{D+r}\), let its output be \(W\), and choose a rank-\(r\) projection
\(P\) into the right kernel of \(W\). Then \(\langle W,P\rangle_F=0\),
and \(M=(D+r)P/r\) forces a squared factor at least \(1+r/D\),
including when \(W\) is non-Hermitian. Thus (2) is minimax optimal at
\(r=1\); for \(r>1\) no general minimax equality is claimed.

## 2. Physical circuit consequence

Consider an explicitly specified circuit on \(n\) sites with \(T\ge1\)
one-site or adjacent two-site unitary gates. The computational-basis
input is specified, and gate entries have uniform polynomial-time
bit approximation (for example a fixed standard finite gate set).
For each two-site gate \(t\), let \(\psi_t\) be the **true** state just after
that gate, and define \(\delta_t\) as the Frobenius norm of the Schmidt
tail after \(r\) values across the bond that gate straddled. Set
\(\delta_t=0\) for one-site gates. This promises nothing directly about
other bonds at that time. For \(0<\epsilon\le1\), assume
\[
                   \sum_{t=1}^T \delta_t\le\epsilon/32 .           \tag{5}
\]
Given the circuit, \(r\) and \(\epsilon\), we can estimate its one-site
final \(Z\) expectation to additive error at most \(\epsilon\) in bit
time polynomial in \(n,T,r,\log(1/\epsilon)\) and the written gate
encoding. The same applies to a bounded-norm local observable, or a product of
one-site operators each with norm at most one, when the supplied local
matrices have such bit approximations.
We do not need to compute the \(\delta_t\)'s or the true ranks.
This is a promise guarantee, not an efficient test of (5).

Maintain an open-boundary matrix-product state (MPS) with all bond
dimensions at most \(D=2Tr\). On a two-site update combine the gate and
the two adjacent tensors, in isometric left and right environments.
The new central matrix has side lengths at most \(2D\) and its Frobenius
norm equals the Euclidean norm of the state. Apply (1) at the new
central cut, and split the filtered central matrix into two site tensors
sharing at most \(D\) coordinates. Other bond dimensions do not increase:
the environments and their outer bond spaces are unchanged. One-site
updates need no rank growth. Finite bit precision is justified in §3;
allow Euclidean error \(\eta=\epsilon/(32T)\) **before** each filter and
another \(\eta\) **after** it.

Matricization across the updated bond is an isometry from state
Euclidean norm to Frobenius norm. The rank-\(r\) Eckart--Young
approximation to the true \(\psi_t\) is a suitable \(M\) in the ambient
matrix space even if it lies outside the chosen environments. The
filter of a matrix embedded into isometric environments is the embedded
filter of the small matrix, since only zero singular values are added.
Unitarity of the exact gate and (2), applied to the local update's
actual perturbed input, now give
\[
 e_t\le q e_{t-1}+(q+1)(\delta_t+\eta),\qquad
 q=\sqrt{\frac{D+1}{D+1-r}},\qquad
 e_t=\|\psi_t-\widetilde\psi_t\|_2 .
\]
This inequality also covers a one-site gate without filtering. It does
not bound the drift by the discarded weight of the approximate input as
a replacement for the true-state tail. Since \(e_0=0\) and
\[
 q^T\le \exp\left(\frac{Tr}{2(D+1-r)}\right)<2 ,
\]
every prefix has error at most \(4\sum_{s\le t}(\delta_s+\eta)\), and
\(e_T\le\epsilon/4\). No rescaling of the state is required. The genuine
expectation error for \(\|O\|\le1\) is at most
\[
       (2+e_T)e_T\le9\epsilon/16 .
\]
For \(Z\) the expectation of the rounded MPS can be contracted exactly;
the slack also permits a final small readout rounding. In the ordinary
decision problem, a known gap \(|\langle Z\rangle|\ge1/3\) is preserved by
taking \(\epsilon<1/3\).

**Rényi-tail corollary.** Fix \(\alpha\in(0,1)\). At each updated cut
let \(p_i=\sigma_i(\psi_t)^2\) in decreasing order and let
\(H_\alpha=(1-\alpha)^{-1}\log_2\sum_i p_i^\alpha\).
Since \(p_i\le(\sum_j p_j^\alpha/i)^{1/\alpha}\), integrating the
decreasing power gives
\[
 \delta_t^2=\sum_{i>r}p_i
 \le \frac{\alpha}{1-\alpha}\,
          2^{(1-\alpha)H_\alpha/\alpha}r^{-(1-\alpha)/\alpha}.
\]
A supplied uniform bound \(H_\alpha=O(\log(n+T))\) with fixed constants
therefore permits a polynomial \(r\) at inverse-polynomial (or constant)
physical accuracy. This uses the elementary static tail bound but
also supplies the chronological algorithm, without MPS advice, for
the stated circuit.

## 3. Finite-bit realization, including singular updates

The argument is not an exact-real-arithmetic assumption. The following
implementation suffices; efficient numerical work can use more economical
canonical sweeps.

1. Store dyadic tensor entries with controlled precision. For every prefix
   needed on the left, compute the exact Gram of its at most \(D\) boundary
   vectors by contracting the prefix left to right. The analogous right
   Grams are exact. Since each elementary product uses at most \(2n\)
   dyadic entries and the number of summed terms has logarithm
   \(O(n\log(2D))\), all Gram coefficients have polynomial bit length
   when the stored entries do. In each Gram choose a linearly independent
   subset by exact pivoting. Gram--Schmidt on **unnormalized** vectors uses
   only rational arithmetic, with coefficient/norm bounds obtainable
   directly from principal minors and Cramer's rule. The normalized
   bases use the positive square roots of those rational squared norms.
   A zero pivot is recognized exactly, and a nonzero rational pivot has
   reciprocal of at most polynomial bit length.
2. Re-expand each orthonormal prefix basis in the preceding orthonormal
   basis times the physical site. This re-expansion is isometric because
   the raw prefix lies in that previous space tensored with the local
   site. Its entries can be computed from the Gram contractions and
   rational basis changes, times the square roots for normalization.
   The same applies on the right. Obtain the central matrix in these
   **exact abstract** environments by expressing the raw boundary
   vectors in them. Approximate this matrix after the gate to Frobenius
   error as small as desired in polynomial bit time. This approximates
   the full state by the same Euclidean error because the environments
   are exact isometries in the analysis, not separately perturbed here.
3. On a dyadic central matrix, an SVD (or its factors to prescribed
   absolute accuracy) can be computed deterministically in polynomial
   bit time at the \(O(D)\) dimensions used here. One elementary
   realization computes the rational Hermitian Gram, its characteristic
   polynomial, factors it over \(\mathbb Q\), and isolates all distinct
   real roots. For a positive eigenvalue use exact nullspace and
   rational-coefficient Gram--Schmidt over the eigenvalue field, with
   \(i\) adjoined in the complex case. Bases and their squared norms
   can be written using minors and Gram systems, with polynomial
   degrees and coefficient heights. Standard integer polynomial
   root separation, or a resultant norm bound for nonzero minor
   denominators, gives polynomial bounds on the extra precision
   required to evaluate ratios. Square roots complete normalization.
   Put \(u_i=M v_i/\sigma_i\) at \(\sigma_i>0\); zero singular values
   have no contribution. This handles repeated eigenvalues by taking
   a basis in the whole eigenspace. The filtered magnitudes are the
   square roots of order-resolved differences of eigenvalues, whose
   absolute approximations need no inverse power of an assumed gap.
   All these operations also follow from standard finite-bit algebraic
   linear algebra; polynomial complexity, not a fast SVD bound, is
   what is used here.
4. Factor the filtered centre into an isometric tensor and a remaining
   core containing the shrunk singular values. Surround it with the
   isometric prefix and suffix tensors. Its norm is at most the norm
   before the filter, since (1) only shrinks values. Unconditionally
   the running norm is at most \(1+2T\eta<2\): throughout the run the
   only norm increases are the two local numerical errors per gate.
   Replace all tensors by dyadic approximations of operator norm
   error \(h\le\eta/(10(n+1))\), using the linear-map flattening
   directed outwards from the core and Euclidean error \(h\) on the
   core itself. Telescoping the product of these maps bounds total
   state error by
   \(2((1+h)^n-1)+h(1+h)^n\le\eta\).
   The exact maps have entries of magnitude at most 2. Thus the
   final stored bit lengths can be bounded uniformly at each update,
   and do not accumulate unbounded algebraic representations.

This constructs an MPS of the declared bond cap, including when the
actual prefilter rank is below the cap or any threshold has multiplicity.
We apply the mathematical inequality to the dyadic central matrix
*actually* used before filtering. Continuity of singular vectors of
the ideal state and backward-error assumptions about its eigengaps
are unnecessary.

## 4. Prior results, scope, and replay

[Vidal](https://arxiv.org/abs/quant-ph/0301063) and
[Jozsa](https://arxiv.org/abs/quant-ph/0603163) prove classical
low-Schmidt-rank circuit simulations and establish the underlying local
MPS updates. [Vidal's time-evolution paper](https://arxiv.org/abs/quant-ph/0310089)
uses state truncation; the present guarantee uses the **true** low-rank
tails, not a claimed a priori bound on errors of ordinary hard
truncation. [Schuch--Wolf--Verstraete--Cirac](https://arxiv.org/abs/0705.0292)
study static entropy and MPS approximability; the elementary Rényi tail
estimate is not itself the contribution. [Liu--Barber](https://arxiv.org/abs/1804.08841)
already use spectral shrinkage to improve relative concavity against
lower-rank references. The assertions here are the sharp **Frobenius
comparison for (1)** and its gap-free physical circuit use, not priority
on spectral thresholding. For finite-bit algebraic primitives see
[Lenstra--Lenstra--Lovász](https://doi.org/10.1007/BF01457454);
modern spectral comparisons include
[Sobczyk, ICALP 2025](https://doi.org/10.4230/LIPIcs.ICALP.2025.131).

The checker uses standard-library exact rational arithmetic for 180
complex rank-limited matrix/reference pairs, 45 flat equality cases,
and 480 rational accumulation envelopes. It also verifies a real
six-qubit circuit of six adjacent gates creating three weak entangled
pairs across the middle. At a test cap \(D=3\) the central shrink is
nontrivial, bracketed with integer square-root bounds, and its
approximate physical \(Z\) value is within \(10^{-3}\) of the true
\(99940001/100020001\) without renormalizing. This is a local regression
for (2), not a large MPS benchmark or an application of the uniform guarantee (5)
with a reduced uniform cap. Run normally:
`python3 verify_factor_spectral_tail_circuit.py` (not -O).

Compiling any ordinary BQP circuit to a nearest-neighbour schedule
does not give (5). For example, an explicit nearest-neighbour circuit
can arrange \(m\) Bell pairs across a middle cut, with \(2^m\) equal
Schmidt weights there; any polynomial-rank tail then tends to one.
Those circuits are classically easy for other reasons, so this is a
limitation of this particular sufficient condition, not a classical
complexity lower bound. No claim of either \(P=BQP\) or \(P\ne BQP\)
is implied.
