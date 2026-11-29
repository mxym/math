# Metric cost of a cyclotomic rotation on a simplex lattice

A same-rank, single-metric representation of an arbitrary Euclidean lattice as a cyclotomic lattice module would have to make a primitive root of unity an integral isometry. Even making a quarter-turn an integral isometry can require increasing metric distortion. Here is a sharp order of growth for a canonical family, including examples on which **all successive minima are already equal**. The main argument works for every fixed cyclotomic field, with sharper explicit constants in the dyadic case.

This is a Euclidean lattice theorem about a restricted representation requirement. It is not a result about the hardness of a lattice problem, a Ring-LWE reduction, a noise distribution, or a particular construction.

## 1. Model and results

Let \(L\) be a full Euclidean lattice of rank \(n\), with squared norm \(D\) on its real span. For another positive quadratic form \(Q\) set
\[
 \kappa(Q,D)=
 \frac{\sup_{x\ne0}Q(x)/D(x)}{\inf_{x\ne0}Q(x)/D(x)} .
\]
Thus \(\sqrt{\kappa}\) is the product of the best Euclidean Lipschitz constants of the identity and its inverse. One can equivalently rescale \(Q\) so that lengths only expand, and then \(\sqrt{\kappa}\) is the smallest worst length expansion. This convention is invariant under common coordinate changes. If one instead balances expansion and contraction separately about one, the resulting symmetric factor is \(\kappa^{1/4}\).

Fix \(r\ge2\) a power of two with \(r\mid n\), and write \(\kappa_r(L,D)\) for the infimum of \(\kappa(Q,D)\) over \(Q\) for which there is an additive lattice automorphism \(T\) with
\[
                 T^r=-I,\qquad Q(Tx)=Q(x).
\tag{1}
\]
Here \(X^r+1=\Phi_{2r}(X)\) is irreducible. This is precisely the compatibility condition with some \(\mathbb Z[\zeta_{2r}]\)-module structure and a metric invariant under multiplication by \(\zeta_{2r}\). The action itself is not fixed. The infimum is attained: in any bounded-distortion search one may normalize to \(D\le Q\le K D\), a compact set, and an integral \(T\) preserving such a form is bounded in \(D\)-operator norm and thus has only finitely many possibilities. This allows all positive place-wise Hermitian metrics, not just a prescribed canonical one. Indeed the distinct complex character pairs give orthogonal real blocks for an invariant form, and within each pair invariance under a rotation of angle different from \(0,\pi\) is equivalent to the usual complex Hermitian condition. The upper bound below in fact constructs a free module.

Write \(A_{N-1}=\{x\in\mathbb Z^N:\sum_i x_i=0\}\) with its standard Euclidean norm, and use \(A_{N-1}^\vee\) for its Euclidean dual in the same hyperplane. Assume \(r\mid N-1\).

**Theorem.** Both lattices have equal successive minima within their own family. Their optimum \(\kappa_r\) is the same, and for every \(N\ge5\) it obeys
\[
 \kappa_r(A_{N-1})=\kappa_r(A_{N-1}^{\vee})
       \ \ge\ \frac{u(N-u)}{N-1},\qquad
                u=\left\lceil\sqrt{N-1}\right\rceil .
\tag{2}
\]
For each fixed \(r\), as \(N\to\infty\) along \(N\equiv1\bmod r\), their common optimum satisfies
\[
 (1-o(1))\sqrt N\ \le\ \kappa_r\ \le\ (4+o(1))\sqrt N .
\tag{3}
\]
The order upper bound is uniform for \(2\le r\le\sqrt N/4\). The lower bound (2) has no small-degree hypothesis. The exceptional admissible \(N=3,\ r=2\) has optimum 3. In particular, for fixed \(r\) the ordinary two-sided length distortion, after choosing a scale, is of order \(N^{1/4}\). No leading constant is asserted in (3).

For comparison there is an exact answer on any rectangular orthogonal lattice. If the orthogonal basis lengths are \(0<a_1\le\cdots\le a_n\), then
\[
      \kappa_r=\max_{1\le j\le n/r}
               \left(\frac{a_{jr}}{a_{(j-1)r+1}}\right)^2 .
\tag{4}
\]
The same successive-minimum obstruction applies to every lattice, but gives only 1 on the simplex and root lattices. Thus these minima alone do not characterize the cost even up to a bounded multiplicative factor.

**All fixed conductors.** If a fixed conductor \(c\ge3\) has degree \(r=\varphi(c)\), define the analogue of \(\kappa_r\) by asking that \(T\) be an integral isometry satisfying \(\Phi_c(T)=0\). Along \(r\mid N-1\), both simplex and root lattices have optimum \(\Theta_c(\sqrt N)\), still equal by duality. More generally the same order holds for every fixed number field containing a quadratic subfield when the allowed metrics are its positive place-wise metrics. See §5.

## 2. Lower bound: a dense defect in odd ambient dimension

Write \(P=P_N\) for the orthogonal projection onto \(\mathbf1^\perp\) in \(\mathbb R^N\). The projected lattice \(\Lambda_N=P\mathbb Z^N\cong\mathbb Z^N/\mathbb Z\mathbf1\) is \(A_{N-1}^{\vee}\). To see equality with the dual, note that \(P\mathbb Z^N\) pairs integrally with every \(e_i-e_N\); conversely if \(y\perp\mathbf1\) pairs integrally with these vectors, then all coordinates of \(y-y_N\mathbf1\) are integers and its projection is \(y\). Set \(v_i=Pe_i\), so \(D(v_i)=(N-1)/N\).

Every (1) supplies \(J=T^{r/2}\) with \(J^2=-I\), still \(Q\)-isometric. Consequently
\[
 D(Jx)\le \kappa(Q,D)D(x).
\tag{5}
\]
For each \(Jv_i\), take an integer representative \(a_i\) with a modal coordinate value subtracted from all entries, making zero a most frequent value. Let \(s_i=|\operatorname{supp}(a_i)|\), \(s=\max_i s_i\), and define the integral \(N\times N\) matrix \(M=[a_1,\ldots,a_N]\). Then \(PM=JP\) on the entire ambient real space and
\[
                          P(M^2+I)=0 .
\tag{6}
\]
In particular each column of \(M^2+I\) is a constant integer vector. Since \(N\) is odd, \(M^2=-I\) would give \((\det M)^2=-1\). So some column is nonzero and has all \(N\) entries nonzero. A column of \(M^2\) is a linear combination of at most \(s\) columns of \(M\), each with at most \(s\) nonzero entries. Adding the corresponding column of \(I\) gives at most \(s^2+1\) nonzero entries. Hence \(s\ge u\).

For every integral vector \(a\),
\[
 D(Pa)=\frac{1}{N}\sum_{i<j}(a_i-a_j)^2 .
\tag{7}
\]
Use a column attaining \(s\). If \(s\le N/2\), the pairs with one zero and one nonzero entry give \(D(Pa)\ge s(N-s)/N\ge u(N-u)/N\). If \(s>N/2\), all coordinate values have multiplicity at most \(N/2\) because zero was modal. If these multiplicities are \(c_i\), then \(\sum_i c_i^2\le N^2/2\); at least \(N^2/4\) unordered pairs have distinct values. This also gives \(D(Pa)\ge N/4\ge u(N-u)/N\). For \(N\ge5\) we used \(u\le N/2\). Now \(Pa=Jv_i\) in (5), proving (2) on the dual.

The argument is insensitive to how the lattice action is represented: any integral lift of a quarter-turn to the odd-dimensional presentation space has a defect, and at least one column of that defect has full support. The modal representatives make support visible to the original Euclidean norm rather than to an arbitrary basis.

There is also an exact interpretation of the quarter-turn optimum on any lattice. For a fixed real \(J^2=-I\), let \(s_J=\|J\|_{D\to D}\). Its \(D\)-singular values have extremes \(s_J,1/s_J\) because \(J^{-1}=-J\). The form \(Q_J(x)=D(x)+D(Jx)\) is invariant and has
\[
              \kappa(Q_J,D)=\frac{1+s_J^2}{1+s_J^{-2}}=s_J^2.
\]
Equation (5) shows this is best for that \(J\). Thus \(\kappa_2=\inf_{J^2=-I}\|J\|_{D\to D}^2\), where the infimum is over integral actions. This observation is not needed in the upper bound for \(r>2\).

## 3. Upper bound: integral decomposition at two scales

Let \(N=\sum_{j=1}^g m_j\) with \(g\ge2\) and \(m_j\ge2\). Partition the coefficient coordinates into these blocks. Given \(a\in\mathbb Z^N\), let \(b_j\) be the last entry in block \(j\), \(U_j=P_{m_j}(a\text{ in block }j)\), and \(B=P_g(b_1,\ldots,b_g)\). This gives the integral direct-sum identification
\[
                   \Lambda_N\simeq\Lambda_g\oplus\bigoplus_j\Lambda_{m_j}.
\tag{8}
\]
In fact each \(U_j\) has a unique integer representative with last entry zero, and the choices of integer representative \(b\) of \(B\) differ by an overall constant. Adding \(b_j\) back to those representatives supplies the inverse modulo global constants. The ambient real extension is an isomorphism as well.

The average of block \(j\) is \(b_j-(U_j)_{\rm last}\). Decomposing global squared length into within-block and between-block variances gives
\[
 D= \|U\|^2+\min_{c\in\mathbb R}
        \sum_j m_j\bigl(b_j-(U_j)_{\rm last}-c\bigr)^2 .
\tag{9}
\]
Let \(F U=P_g((U_j)_{\rm last})_j\), so \(\|F\|\le1\), and take as the substitute metric
\[
                        Q=\|U\|^2+\|B\|^2 .
\]
Put \(D_m=\|U\|^2+m\|B-FU\|^2\). Then \(D_{m_{\min}}\le D\le D_{m_{\max}}\). By applying a singular value decomposition to \(F\), each paired block of \(D_m\) relative to \(Q\) has the matrix
\[
                 \begin{pmatrix}1+m\sigma^2&-m\sigma\\-m\sigma&m\end{pmatrix},
                    \qquad 0\le\sigma\le1 .
\]
Its trace is at most \(1+2m\) and determinant is \(m\); any unpaired component has eigenvalue \(1\) or \(m\). Therefore
\[
       \frac{m_{\min}}{1+2m_{\min}}\,Q\le D\le(1+2m_{\max})Q,
   \qquad \kappa(Q,D)\le(1+2m_{\max})(2+1/m_{\min}) .
\tag{10}
\]

We choose the block sizes so that all factors on the right of (8), including the residual \(\Lambda_g\), occur in multiples of \(r\). For sufficiently large \(N\) take \(g\) the largest integer at most \(\sqrt N\) with \(g\equiv r-1\bmod r\); then \(g>r-1\). Set the first \(r-1\) block sizes equal to \(g\). Divide the remaining \(g-r+1\) blocks into \(r\)-tuples, with one common size within each tuple. Since \(N-(r-1)g\) is divisible by \(r\), these sizes can all be floor or ceiling of
\[
              \frac{N-(r-1)g}{g-r+1}
                      = g+\frac{N-g^2}{g-r+1}.
\tag{11}
\]
For fixed \(r\), all sizes and \(g\) are \(\sqrt N+O_r(1)\); for \(r\le\sqrt N/4\) they are \(\Theta(\sqrt N)\) with uniform constants. For the latter, \(g>\sqrt N-r\), \(g-r+1>\sqrt N/2\), and \(N-g^2\le2r\sqrt N\), sufficing on both sides of (11).

On every group of \(r\) isometric factors, cyclically permute the factors with one sign change upon wraparound. The resulting product action \(T\) has \(T^r=-I\), it preserves the product metric, and it is integral. Each group of \(r\) copies of a free additive group with this action is a free \(\mathbb Z[\zeta_{2r}]\)-module, by using one copy's additive basis as module basis. The upper bounds now follow from (10).

## 4. Duality, successive minima, and the rectangular benchmark

For any lattice, dualizing the metric on its dual additive lattice replaces \(D,Q\) by \(D^{-1},Q^{-1}\) in dual coordinates. The relative eigenvalues are reciprocated, leaving \(\kappa\) unchanged. If \(T\) is a compatible action the contragredient \(T^{-\mathsf T}\) is a dual-compatible action, still satisfying \((T^{-\mathsf T})^r=-I\). This proves equality of primal and dual optima in both directions.

In \(A_{N-1}\), the shortest vectors have squared norm 2 and the roots \(e_i-e_N\) span. In \(\Lambda_N\), the squared lower bound \((N-1)/N\) for any nonzero vector follows from (7): for a modal-zero representative with \(1\le s\le N/2\) use \(s(N-s)\ge N-1\), and for \(s>N/2\) use the same multiplicity bound as above. The \(v_i\) span and attain this bound.

For \(N=3\), use the primal \(A_2\). Its shortest squared norm 2 is followed by 6: a squared norm below 6 can only consist of coordinates in \(\{-1,0,1\}\) with zero sum, since using a coordinate of absolute value at least 2 already costs at least 6 with the compensating entries. If \(\kappa_2<3\), a quarter-turn \(J\) sends every root to a root by (5). It bijectively permutes the six roots, whose matrix of summed outer products is scalar on the hyperplane, so it is Euclidean orthogonal. The regular hexagon has no orthogonal rotation by a quarter-turn, contradicting \(J^2=-I\). The standard root basis has Gram \(\begin{pmatrix}2&1\\1&2\end{pmatrix}\); taking \(Q\) the identity in that basis and its signed coordinate swap attains 3.

For each radius, the rational span of all \(Q\)-short lattice vectors is \(T\)-stable. It is a vector space over \(\mathbb Q[X]/(X^r+1)\): a nonzero polynomial class is invertible by the Euclidean algorithm. Its rational dimension is therefore a multiple of \(r\). It follows that \(Q\)-successive minima occur in groups of \(r\) equal values, counting multiplicities. Rescale so \(D\le Q\le\kappa D\). Each successive minimum in length increases by a factor between 1 and \(\sqrt\kappa\). Hence \(\kappa\) is at least the maximum squared ratio between the last and first \(D\)-successive minima in each indexed group of \(r\). For a rectangular lattice these original minima are exactly the \(a_i\), since lattice points strictly shorter than \(a_i\) can use only basis vectors of length strictly smaller than \(a_i\). Assign all \(r\) basis lengths in group \(j\) the common new length \(a_{jr}\) and use the signed cyclic action on that group. The rescaled metric comparison gives (4).

## 5. Extension to all fixed conductors

Let \(K\) be a fixed number field of degree \(r\ge2\) containing \(\mathbb Q(\sqrt b)\), where \(b\) is a signed squarefree nonsquare integer. Use integral \(\mathcal O_K\)-module actions and allow all positive definite forms that are orthogonal across archimedean places, with real symmetric forms at real places and Hermitian forms at complex places. For a cyclotomic field this is equivalent to the one-isometry condition using \(\Phi_c(T)=0\), by the same real character decomposition as in §1. Every cyclotomic field of degree greater than one contains a quadratic subfield: its abelian Galois group has even order (complex conjugation is nontrivial for \(c\ge3\)), hence has a quotient of order two, whose kernel fixes such a subfield.

For the lower bound take \(J\) to be multiplication by the integral element \(\sqrt b\). Then \(J^2=bI\) and \(Q(Jx)=|b|Q(x)\), since its embedding magnitude is always \(\sqrt{|b|}\). The latter gives \(D(Jx)\le |b|\kappa(Q,D)D(x)\). The modal lift in §2 now has \(P(M^2-bI)=0\). This defect cannot be zero: it would imply \((\det M)^2=b^N\), impossible for odd \(N\) with negative \(b\) or positive squarefree \(b>1\). The same full-support column argument and (7) therefore give the lower bound in (2) divided by \(|b|\).

The block preparation (8)–(11) depends only on \(r\mid N-1\), not on \(r\) being dyadic. Fix an integral basis \(\omega_1,\ldots,\omega_r\) of \(\mathcal O_K\), and let \(H_K\) be its fixed positive Gram matrix under the usual Euclidean norm of the full archimedean embedding (with positive weights and counting conjugate places with multiplicity two, for example). On every group of \(r\) copies of \(\Lambda_m\), use the coefficient identification with \(\Lambda_m\otimes_{\mathbb Z}\mathcal O_K\), and replace the product metric by the tensor product of the metric of \(\Lambda_m\) and \(H_K\) in the \(r\) coefficient coordinates. This is a positive place-wise metric. Its relative eigenvalues against the former product metric lie between the least and greatest eigenvalues of \(H_K\). The bound in (10) thus increases by at most their ratio, a field-and-basis dependent constant, and gives the upper order \(\sqrt N\). The compatible dual action in this more general notation is the transpose action \(a\mapsto \rho(a)^{\mathsf T}\) on the additive dual. It is a ring action because \(\mathcal O_K\) is commutative; it has the same place decomposition, and the inverse metric on each place is again real positive symmetric or complex Hermitian. This proves dual equality as before.

The two independent mechanisms are therefore a quadratic element of uniform absolute magnitude, forcing a dense defect on the presentation space, and a block decomposition supporting a module basis. The explicit dyadic constants in §1 use a unit-magnitude element with square \(-1\) and a signed cycle that preserves the original product metric exactly.

## 6. Relation to previous formulations

[Lyubashevsky–Peikert–Regev](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) introduced the ideal-lattice framework in the canonical geometry. [Langlois–Stehlé, §2.1 and module-lattice reductions](https://perso.ens-lyon.fr/damien.stehle/downloads/MSIS.pdf) explains the canonical embedding and the distinction between general and module lattice problems. Roots of unity act by place-wise unit complex scalars in that embedding. More general prescribed-isometry existence questions for integral unimodular lattices are treated by [Bayer-Fluckiger](https://arxiv.org/abs/2001.07094); they do not impose the present comparison to a fixed positive metric on a fixed lattice. The separate [orthogonal-splitting](cyclotomic-orthogonal-splitting-rank.md) and [primitive embedding](primitive-hermitian-module-embedding.md) notes in this repository permit adding dimensions and compare other geometric requirements. The present argument controls how far one must move a specified metric when the additive rank is unchanged.

If a lattice is identified with a same-rank cyclotomic Euclidean module by an additive isomorphism, pulling back the module metric gives (1) on the given lattice. Hence (2) obstructs a dimension-preserving constant-distortion identification of that specific kind. It says nothing against embeddings into larger modules, constructions on sublattices or quotients, reductions not preserving the whole Euclidean norm, or other worst-case to average-case methods. In particular it does not evaluate the changes of algebraic setting and distributions studied in [Peikert–Pepin](https://eprint.iacr.org/2019/878).

The accompanying exact finite checks illustrate the support bound, the block construction including the signed-cycle identities, and the exceptional small shell. They are not used in place of the proofs above.
