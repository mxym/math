# Exact stationary occupation covariance fibres and their realization boundary

## 1. Statements

Let \(P\) be a finite row-stochastic matrix on \(d\) labelled states,
with a specified full-support stationary law \(\pi\). Start the chain
in \(\pi\). At horizon \(N\) record the vector \(C_N\) of visits to
each labelled state, not their order. The data considered here are
\(\pi\) and the covariance matrix of \(C_N\) for selected horizons.
Equivalently one can include the first moments, which are \(N\pi\).
Both the unknown chain and its comparators start in the **same**
\(\pi\). No individual transition or ordered count is observed.

Use the real Hilbert space \(H=\mathbf 1^\perp\) in \(L^2(\pi)\).
Let \(S=(P+P^*)/2\), \(A=(P-P^*)/2\) on \(H\), where \(P^*\) is the
stationary time reversal, and put \(V=\operatorname{im}A\),
\(W=\ker A\), \(v=\dim V\), \(r=\dim W=d-1-v\). In the following
\(D=S_{VV}\), \(X=S_{VW}\), \(L=S_{WW}\) denote orthogonal blocks.

**Fibre theorem.** For \(v>0\), the chains giving precisely the same
occupation covariances at all horizons are \(S+A'\) on \(H\), with
\[
 A'|_V=A B,\quad A'|_W=0,\qquad
 B\in O(V),\quad B^*A=A B,\quad
 [B,D]=[B,XL^jX^*]=0\quad(0\le j<r).                       \tag{1}
\]
Extend the operator by the identity on the constant line and retain
exactly those with nonnegative entries in the state basis. If \(v=0\)
the fibre is the singleton \(P\). The bound on \(j\) can be replaced
by the number of distinct eigenvalues of \(L\) on which \(X\) is
nonzero, minus one.

For even \(v\ge4\), covariances through horizon \(r+4\) force all
later covariance equalities, and this inclusive horizon is optimal
uniformly at every such \(d,v\), even against strictly positive
rational comparators of the same \(v\). For \(v\le2\), horizon 3
already forces all covariance equalities, and \(v=2\) has examples
for which horizon 3 is necessary. These are prefix bounds, not a
claim about one covariance matrix at an isolated time.

For generic strictly positive \(P\) at any fixed full-support
\(\pi\), horizons through 4 determine \(P\) up to time reversal.
At exceptional data there are also genuine continuous fibres of
strictly positive chains; for \(d\ge2m+1\) the entire
\(O(2m)/U(m)\) family can occur (continuous for \(m\ge2\)).

**Realization theorem.** From rational \(\pi\) and rational matrices
proposed as the covariances at horizons 2, 3 and 4, deciding whether
a stationary chain realizes the data is NP-hard, for either
nonnegative or strictly positive realization. This holds with
rational numerators and denominators bounded by fixed polynomials
in the size of the source Boolean formula. The instances have a
signed realization with the right marginal and a uniformly
contractive mean-zero operator; their symmetrized pair laws are
strictly positive at every positive lag and their symmetrized
covariance sequence is positive definite on mean-zero variables.
Thus elementary PSD and pair-law feasibility do not remove the
obstruction.

On the explicitly certified rational planar-sign subclass in §5
the decision problem is NP-complete, and counting realizations
**modulo time reversal** is #P-complete under parsimonious
reductions. In the constructed instances every admissible
realization is rational and strictly positive, and they all agree
at every horizon. This does not assert an NP upper bound or a
finite-counting definition for arbitrary real fibres.

## 2. Covariances, reciprocal resolvent, and the orthogonal slice

Write \(\operatorname{sym}T=(T+T^*)/2\). For real \(f,g\in H\),
stationarity gives
\[
 \mathbb E[f(X_i)g(X_{i+k})]=\langle f,P^k g\rangle_\pi .
\]
Consequently the operator \(G_N\) of the covariance bilinear form
on \(H\), with \(G_0=0\), is
\[
 G_N=N I+2\sum_{k=1}^{N-1}(N-k)\operatorname{sym}(P^k),\qquad
 G_{k+1}-2G_k+G_{k-1}=2\operatorname{sym}(P^k) \quad(k\ge1).   \tag{2}
\]
Both \(G_0,G_1\) are known without observations. Thus observation
through \(N\) is equivalent to the symmetrized powers through lag
\(N-1\).

Over formal Laurent series at \(z=\infty\), set \(T=zI-S\). Then
\[
\begin{split}
 R(z)&=\operatorname{sym}\big((zI-P)^{-1}\big)\\
 &=\tfrac12\big((T-A)^{-1}+(T+A)^{-1}\big)
   =(T+A)^{-1}T(T-A)^{-1},\\
 R(z)^{-1}&=zI-S-A(zI-S)^{-1}A
          =zI-S-\sum_{j\ge0} (A S^j A)z^{-j-1}.             \tag{3}
\end{split}
\]
Here the adjoint acts coefficientwise, leaving \(z\) fixed.
The identity itself is the standard nonreversible resolvent
symmetrization; it is not a new resolvent formula. In particular,
for \(h\ge2\), agreement through lag \(h\) is equivalent to equality
of \(S\) and of \(A S^j A\) for \(0\le j\le h-2\).
To see the truncation exactly, two reciprocal series with leading
term \(z^{-1}I\) differ by \(O(z^{-h-2})\) precisely when their
inverses differ by \(O(z^{-h})\), by multiplication on both sides.
For lag one only \(S\) is recorded. This comparison does not
require eigenvalue simplicity.

Let \(A'\) be an alternative skew part. Equality at lag two says
\(A'^2=A^2\), so the two kernels agree, since
\(-A^2=A^*A\). Both skew maps preserve \(V\), where each is
invertible. Define \(B=A^{-1}A'\) on \(V\). Directly
\[
 BB^*=A^{-1}A'^2 A^{-1}=I,\qquad B^* A=A B .
\]
Conversely these two relations imply that \(A B\) is skew and
\((AB)^2=A^2\): multiply \(B^*A=AB\) on the left by \(B\) and
on the right by \(B^*\) to get \(B A=A B^*\). In particular
\([B,A^2]=0\), also following because \(A,AB\) separately commute
with their common square.

Let \(H_j=(S^j)_{VV}\), with \(H_0=I_V\). Using both
\(A'=A B=B^*A\), equality \(A'S^j A'=A S^j A\) is equivalent
to \(B H_j B^*=H_j\) after cancelling the invertible edge factors
\(A|_V\). The compressed resolvent has the Schur-complement
identity
\[
 \left(\sum_{j\ge0} H_j z^{-j-1}\right)^{-1}
 =zI_V-D-X(zI_W-L)^{-1}X^*.
                                                                  \tag{4}
\]
Thus commuting with all \(H_j\) is equivalent to commuting with
\(D\) and every \(XL^j X^*\). More precisely, commuting with
\(H_0,\ldots,H_b\), \(b\ge1\), is equivalent to commuting with
\(D\) and these matrices through \(j=b-2\), with no \(j\)
constraints if \(b=1\). Apply the same formal truncation rule to
conjugation by \(B\). Cayley--Hamilton shows that \(j<r\) suffices,
including \(r=0\), when the Schur term is absent. Alternatively
interpolate on eigenvalues \(\lambda\) of \(L\) for which
\(XE_\lambda X^*\ne0\). For a real self-adjoint \(L\) this holds
exactly when \(XE_\lambda\ne0\).

The displayed constraints give \(A'\) on \(H\) before positivity.
Its canonical extension to \(L^2(\pi)\) annihilates constants,
and both a stochastic map and its adjoint fix constants. It
follows that the extension is row-stochastic with invariant
\(\pi\) exactly when its state-basis entries are nonnegative.
This proves (1). From (2)--(4), when \(h=r+3\), all necessary
matrices through \(H_{r+1}\) are forced. Translating lag to
horizon gives \(r+4\). If \(v=2\), equality of the square on the
two-dimensional plane allows only \(A'=\pm A\): every real
skew-adjoint map on a plane is a scalar times a fixed quarter
turn. Either choice solves all constraints. If \(v=0\), lag
two forces \(A'=0\). All cases include reducible alternatives
as long as the specified full-support stationary law holds.

## 3. Sharpness and cardinality

Choose any even \(v\ge4\) and \(r\ge0\). Work with uniform \(\pi\)
and decompose \(H\) as \(V\oplus W\). Split \(V\) into orthogonal
planes and put a nonzero skew map on each. Write \(A'\) for the
map reversing exactly the second plane. Choose unit vectors
\(a,b\) in the first and second planes, respectively, and an
orthonormal basis \(w_1,\ldots,w_r\) for \(W\). On \(H\), let
\(S\) be a small nonzero multiple of the symmetric path matrix
on
\[
                    a,w_1,\ldots,w_r,b
\]
and zero on the complementary directions. In the case \(r=0\)
the path consists of the single edge \(ab\). For \(k\le r\),
\(H_k=(S^k)_{VV}\) has no mixed entry between the two planes:
no length-\(k\) walk connects the path endpoints. At \(k=r+1\)
that entry is nonzero, since the shortest path is unique and
its edge weights are nonzero. The involution \(B\) is the
identity on all other planes and minus the identity on the
second; it commutes through \(H_r\) and does not commute with
\(H_{r+1}\). Equations (2)--(3) give agreement through horizon
\(r+3\) and failure at \(r+4\).

To realize these as strictly positive rational chains, take
any rational orthogonal basis of the mean-zero hyperplane.
Use its vectors unnormalized and replace the edges above by
symmetric outer product pairs, and each plane turn by a nonzero
skew outer product pair. Nonzero norms only change the nonzero
edge weights in the corresponding orthonormal coordinates.
Extend all perturbations by zero on constants, add
\(\mathbf 1\mathbf 1^\mathsf T/d\) to \(S\), and take a common
sufficiently small positive rational scaling. All entries of
both sums are then positive, and the row and column sums are
one. The same base with \(A\) on just one plane and alternative
\(2A\) gives the rank-two lower bound at horizon 3.

For the generic assertion, require the nonzero eigenvalues of
\(-A^2\) to have multiplicity exactly two, one per plane, with
maximum possible skew rank on \(H\). These conditions are open
and dense among skew maps, by real skew canonical form and
arbitrarily small perturbations of the plane speeds. Then \(B\)
commutes with \(-A^2\) and acts as a scalar sign on each plane.
The commutation with \(D\) forces equal signs whenever its
corresponding cross-plane block is nonzero. For a fixed such
\(A\), those conditions are open dense in symmetric \(S\) on
\(H\); in fact one can require each cross-plane block to be
nonzero. Keeping all perturbations inside the open positive
region proves openness and density for the pair \((S,A)\).
A single plane or no plane needs no connectivity condition.
Horizon 4 detects \(A S A\), so only the two time orientations
remain. For any fixed full-support \(\pi\) and \(d\ge5\), horizon
3 cannot replace 4 in an open-dense assertion: in a nonempty
open region with distinct speeds and the skew norm uniformly
small compared with every symmetric state-basis entry (in
oriented Euclidean coordinates), every independent choice of
plane signs remains positive. They share \(S,A^2\), so at least
four candidates occur through horizon 3.

For an exceptional family, take a fixed \(2m\)-plane \(V\) in
the mean-zero space for uniform \(\pi\), \(S=0\) on \(H\), and
\(A=\eta J\) on \(V\) for any real orthogonal complex structure
\(J\) there, with \(A=0\) on \(V^\perp\). All these choices have
the same square and the same higher transfers, and every
alternative has exactly this form. All are strictly positive
as chains once \(0<\eta<1/d\) because on the full state basis
the symmetric operator is the uniform rank-one kernel and
every entry of \(A\) is bounded in magnitude by its norm.
Orthogonal conjugation acts transitively on the structures,
and the stabilizer of a fixed \(J\) is \(U(m)\).
This yields \(O(2m)/U(m)\), not just a few discrete signs.

## 4. Positive pair laws do not ensure stochastic realization

Take a 3-CNF with \(m-1\ge1\) Boolean variables and \(q\ge1\)
clauses. Use sign variables \(\sigma_1,\ldots,\sigma_m\), the
last being distinguished. Each clause with literals
\(\ell_1,\ell_2,\ell_3\) is replaced by one NAE constraint on
their signs and \(\sigma_m\) (not all four signs equal).
Let the resulting integer row \(c_j\) sum the corresponding
signed unit vectors (the last coefficient is \(+1\)). Count
literal repetitions with multiplicity. Then clause \(j\)
passes precisely when \(|c_j\cdot\sigma|\le2\); the other
value is 4 in absolute value. With \(\sigma_m=-1\) it passes
precisely for the original disjunctive clause. Simultaneous
negation preserves every NAE constraint.

Work first in ordinary Euclidean coordinates. Use disjoint
index sets \(U_0,V_0\) containing the rare coordinates \(a\)
and \(b_1,\ldots,b_q\), respectively. In each set add one
ordinary coordinate for each unordered pair of variables and
two private ordinary coordinates for each variable. The
positive vector \(w\) is \(\epsilon\) on all rare coordinates
and 1 elsewhere. Put \(Z=w^\mathsf Tw\),
\(\pi_i=w_i^2/Z\), and take \(\epsilon=1/e\) where
\[
                       K=40(m+q+1)^3,\qquad e=100K^2 .
\]
Construct mutually orthogonal nonzero vectors \(\tilde u_i\)
supported in \(U_0\), and separately \(\tilde v_i\) in \(V_0\),
with
\[
 \tilde u_i(a)=1,\qquad
 \tilde v_i(b_j)=c_{ji},\qquad
 \tilde u_i\perp w,\quad \tilde v_i\perp w.                    \tag{5}
\]
The construction in each group starts by prescribing these
rare rows. If the prescribed entries of columns \(i,k\),
\(i<k\), have inner product \(g_{ik}\), put entries
\(1,-g_{ik}\) in those two columns in their shared pair row
and zero in every other column. This cancels each undesired
inner product without affecting any other pair. Give column
\(i\) a 1 in its first private row, and put the negative
remaining weighted sum in its second private row. These rows
make the columns nonzero and perpendicular to \(w\), without
changing their mutual inner products.

The coordinates are in \(e^{-1}\mathbb Z\), and the norms
are at most \(K\). For the bound, rare entries have absolute
value at most 4, each pair-row entry at most
\(\max(1,16q)\), and a last private entry has absolute value
at most \(4q+1+(m-1)\max(1,16q)\). Each column has at most
\(q+m+2\) nonzero entries. With the displayed \(K\) this
suffices for both groups. Write \(u_i=e\tilde u_i,v_i=e\tilde
v_i\), now integer, and \(R_i=\|u_i\|^2\|v_i\|^2\). Set
\[
\begin{split}
 A_i&=\frac{\epsilon^2}{3Z}
  (\tilde u_i\tilde v_i^\mathsf T-\tilde v_i\tilde u_i^\mathsf T),\\
 \Pi_i&=\frac{u_i u_i^\mathsf T}{\|u_i\|^2}
       +\frac{v_i v_i^\mathsf T}{\|v_i\|^2}.
\end{split}                                                       \tag{6}
\]
The orthogonal projections \(\Pi_i\) are onto disjoint
two-dimensional summands. The matrices \(A_i\) are skew of
rank two with precisely those images. Choose \(\beta_i\) in
\(\{1,\ldots,m\}\) so all \(\beta_i R_i\) are different, greedily
avoiding at most one choice per earlier product. With
\(T_0=m\max_i R_i\), set
\[
  \lambda_i=\frac{\beta_i R_i\epsilon^4}{100ZT_0},\qquad
  S=\frac{ww^\mathsf T}{Z}+\sum_i\lambda_i\Pi_i,\qquad
  A=\sum_i A_i.                                                  \tag{7}
\]
The numbers \(\lambda_i\) are positive, distinct, and at most
\(\epsilon^4/(100 Z)\). Also \(S w=w\), \(A_i w=0\),
\([S,A_i]=0\), \(A_i A_k=0\) for \(i\ne k\).
Every signed sum \(A_\sigma=\sum_i\sigma_i A_i\) has
\[
                 \|A_\sigma\|
                =\max_i\|A_i\|
                \le \epsilon^2 K^2/(3Z)
                =\epsilon/(300Z).                             \tag{8}
\]

Consider the signed Euclidean operator \(Q=S+A\) and the
signed transition matrix \(D_w^{-1} Q D_w\), where \(D_w\)
is the diagonal matrix of the coordinates of \(w\). It has
row sums one and stationary marginal \(\pi\) regardless
of negatives. Supply \(\pi\) and the exact covariance
matrices which (2) formally computes from \(Q\) at horizons
2, 3 and 4. More explicitly, compute (2) on \(w^\perp\),
extend \(G_N\) by zero on \(w\), and output
\(D_w G_N D_w/Z\). For any stochastic realization this formula
is the ordinary covariance matrix of the labelled counts:
the Euclidean image of the \(\pi\)-centered test function is
its \(D_w\) image projected onto \(w^\perp\), and the
inner product divides by \(Z\).

Even without a stochastic realization the proposed
symmetrized pair laws at positive lags are admissible.
On \(w^\perp\), \(\|Q\|\le\epsilon/(50Z)<1/4\) by (7)--(8).
At lag one the symmetric part \(S\) is strictly positive
entrywise: its baseline entries are at least
\(\epsilon^2/Z\), while the perturbation has norm at most
\(\epsilon^4/(100 Z)\). At each \(j\ge2\), the \(w^\perp\)
part of \(\operatorname{sym}(Q^j)\) has norm at most
\((\epsilon/(50 Z))^j < \epsilon^2/Z\), and its constant
part is \(ww^\mathsf T/Z\). Hence the matrices of their
symmetric pair laws, \(D_w\operatorname{sym}(Q^j)D_w/Z\),
are strictly positive and have marginal \(\pi\).
The sequence \(\operatorname{sym}(Q^j)|_{w^\perp}\) is also
a positive definite lag sequence. In any finite Toeplitz
quadratic form with mean-zero test vectors, use
\(2ab\le a^2+b^2\) and sum the contraction bound over
lags to bound the total off-diagonal contribution by
\(2(1/4)/(1-1/4)=2/3\) times the diagonal sum. In
particular all nontrivial normalized count covariance
operators \(G_N\) have a positive lower bound \(N/3\)
on \(w^\perp\).

All proposed data have polynomially bounded rational
numerators and denominators, not merely polynomial bit
length. One may use the common integer denominator
\(Z_0=e^2 Z\) for the constant projector terms
\(w_iw_j/Z\). All \(R_i,T_0,e,Z_0\) are positive integers
bounded by fixed powers of \(m+q+1\). In each
\(\lambda_i\Pi_i\), the numerator \(R_i\) cancels both
possible projection denominators separately. In terms of
\(Z_0\) a common denominator for all these corrections is
\(100 Z_0 T_0 e^2\), and for all \(A_i\) it is
\(3 Z_0 e^2\). The proof uses fixed lag at most 3, so taking
powers and applying the conversion \(D_w G_N D_w/Z\) gives
common denominators bounded by a fixed polynomial. The entries
at these fixed horizons are bounded, e.g. by (2) using the
contraction bound, so the numerators are also polynomially
bounded. The state count, number of entries, norms, and arithmetic
cost are polynomial in the formula size.

## 5. The planar signs are all lifts, and positivity selects the formula

Suppose a stationary chain realizes the supplied data.
Convert into Euclidean coordinates by \(D_w\), and let its
skew part be \(\widehat A\). Equation (3) through lag 3
gives the same \(S\), and
\[
                  \widehat A^2=A^2,\qquad
                  \widehat A S\widehat A=A S A=A^2S .
                                                                  \tag{9}
\]
On \(V=\bigoplus_i\operatorname{im}A_i\) the skew parts are
invertible; they vanish on its orthogonal complement.
Multiplying the second equation on the left by
\(\widehat A^{-1}\) on \(V\) shows \(S\widehat A=\widehat A S\)
there. Its distinct \(\lambda_i\) force it to preserve each
specified plane. A real skew map on each plane with the
specified square is exactly \(A_i\) or \(-A_i\).
It follows that all candidates are exactly \(Q_\sigma=S+A_\sigma\).
Conversely, every one has the same full symmetrized power
series before testing positivity: \(S,A_\sigma\) commute and
\(A_\sigma^2=A^2\), so every symmetric power uses only
even powers of \(A_\sigma\), or this follows directly from
(3). Distinct sign vectors give distinct operators.

The only possible failures of strict positivity are the
pairs \(a,b_j\). Indeed if at least one coordinate is
ordinary then the baseline symmetric entry is at least
\(\epsilon/Z\), and (7)--(8) leave strict slack. Diagonals
have positive baseline and no skew correction; the
symmetric correction is PSD. For two rare coordinates
in the same group the skew entry is zero, and the baseline
\(\epsilon^2/Z\) dominates the symmetric perturbation.
For \(a,b_j\) the correction to \(S\) vanishes because each
\(\Pi_i\) splits across the two disjoint groups. Equations
(5)--(6) give, exactly,
\[
 S(a,b_j)=\epsilon^2/Z,\qquad
 A_\sigma(a,b_j)=\frac{\epsilon^2}{3Z}\,c_j\cdot\sigma .
                                                                  \tag{10}
\]
Both ordered entries of this pair are strictly positive
when \(|c_j\cdot\sigma|\le2\). One is strictly negative
otherwise. Diagonal similarity by positive \(D_w\)
preserves all these signs. In particular the nonnegative
and positive answers coincide, and the number of stochastic
lifts is exactly twice the number of satisfying assignments
of the original 3-CNF. Time reversal transposes \(Q_\sigma\),
negating all signs, with no fixed lift. The quotient count
equals the original count.

For clarity, the *certified planar-sign subclass* of data
comes with rational \(w,S,A_1,\ldots,A_m\), where \(w>0\)
specifies \(\pi\), \(S\) is real symmetric with \(Sw=w\),
the \(A_i\) are rank-two skew maps annihilating \(w\), their
images are mutually orthogonal, and \(S A_i=\lambda_i A_i\)
with distinct rational \(\lambda_i\). One checks these
properties by exact rational arithmetic, rejects malformed
certificates, and checks that the three data matrices equal
the formal output for \(S+\sum A_i\). The proof of (9)
applies to the entire certified subclass, whether or not
the presentation of (5)--(7) was used. Guessing one sign
per plane and checking entries is an NP certificate;
guessing the signs with \(\sigma_m=-1\) counts exactly
one representative of each time-reversal pair. Thus this
counting function is in #P. The standard Boolean circuit
encoding of a verifier with deterministic gate values,
using clauses of length at most three and uniquely
determined gate variables, gives parsimonious #P-hardness
of counting 3-CNF assignments. Clauses can be padded by
repetition here. The reduction above is parsimonious after
the stated quotient, proving the two restricted
completeness results. The hardness reduction does not
require the recipient to be given the planar certificate.
