# An exact-or-small receiver for arbitrary Clifford product-port amplitudes

The [two-basis path receiver](FactorTwoBasisPurity.md) used a four-copy purity screen for a monomial Clifford sandwiched between biased product vectors. Here an analogous screen works for an **arbitrary Clifford**, including arbitrarily many Hadamards and arbitrary geometry, if the input product's Bloch weights lie in a fixed balanced region. There is no monomial or affine information-set hypothesis. The result is normalized complex amplitude estimation, not sampling a complete measurement outcome distribution.

On one input wire let \(t(0)=1\) and \(t(X),t(Y),t(Z)\) be the squared Bloch components of its pure local state, so the three latter numbers sum to 1. Identify Pauli labels modulo phase with \(\mathbb F_2^2\). Call the local profile admissible for this receiver when all \(t(u)>0\) and for some common fixed \(\eta<1\),
\[
             t(u)t(v)\le\eta t(u+v)\qquad(u,v\ne0).
 \tag{1}
\]
For example the squared Bloch profile \((1/3,1/3,1/3)\) satisfies (1), as do its sufficiently small perturbations. Another algebraic example is the unit vector \((17,6+6i)/19\). Take the input product from any fixed finite algebraic alphabet obeying (1), and take the output port to be any normalized product from a fixed finite algebraic alphabet, with no Bloch restriction. Given a Clifford gate word \(U\) of specified phase, there is a uniform deterministic algorithm computing
\[
                     \langle\phi_{\mathrm{prod}}|U|\psi_{\mathrm{prod}}\rangle
\]
to additive \(\varepsilon\) in time polynomial in the input length and \(1/\varepsilon\). It finds a polynomial bond-dimension exact Choi contraction or certifies the amplitude is at most \(\varepsilon\) in absolute value. The exact branch retains the global complex phase. The hypothesis excludes states with a vanishing Bloch component, including the usual single-\(T\) equatorial injection state. This is a complementary receiver to the previous \(\pi/8\) two-basis result. There is no general BQP compiler to these product ports at a preserved gap.

## 1. Two purities and a damped symplectic projection

Let \(W=\mathbb F_2^{2n}\) be Pauli label space with the direct sum symplectic form. Let \(F\) denote the symplectic transformation induced by \(U\). Given any output region \(S\), pull back its support subspace and the support subspace of its complement:
\[
                 W_S=F^{-1}V_S,\qquad W_{\bar S}=F^{-1}V_{\bar S}.
\]
They are complementary and symplectically orthogonal. Their associated projection \(P=F^{-1}D_S F\) onto \(W_S\) is idempotent and self-adjoint for the symplectic form. Here \(D_S\) is the output coordinate projection keeping the entire two-bit blocks in \(S\).

For \(\xi=U|\psi_{\rm prod}\rangle\), the reduced purity obeys
\[
         \pi_S:=\operatorname{tr}\rho_S^2
              =2^{-|S|}\sum_{u\in W_S}\prod_i t_i(u_i).
 \tag{2}
\]
This is Pauli-basis orthogonality on \(S\); Clifford conjugation sends local-output Pauli observables to the indicated labels, and the signs vanish on squaring. The reduced states of the two sides of a pure state have the same nonzero eigenvalues. Multiply the two expressions for \(\pi_S=\pi_{\bar S}\). Writing \(u=Pw\), \(v=(I-P)w\) gives a bijection \(w\leftrightarrow(u,v)\), hence
\[
           \pi_S^2= 2^{-n}\sum_{w\in W}
                     \prod_i t_i((Pw)_i)t_i(((I-P)w)_i).
 \tag{3}
\]
Each local \(t_i/2\) is a probability distribution on \(\mathbb F_2^2\). For a term in (3), when one summand label is zero, the local product exactly equals \(t_i(w_i)\); when neither is zero, (1) incurs a factor at most \(\eta\). Consequently
\[
           \pi_S^2\le
           \mathbb E_{w_i\sim t_i/2}
                      \eta^{\,|\{i:(Pw)_i\ne0,\ ((I-P)w)_i\ne0\}|}.
 \tag{4}
\]
Each full block is zero with probability \(1/2\) and dominates a fixed positive fraction \(\alpha\) of its uniform distribution. Use fixed rational \(\eta,\alpha\) bounds if desired. This comparison is precisely where the all-positive balanced-profile hypothesis is used.

Select an invertible scalar \(r\)-by-\(r\) submatrix of \(P\) with each selected row or column in its own input qubit block, and **all row blocks disjoint from all column blocks**. Find one by successively trying any unused row block and a different unused column block, and any scalar row and column within them, extending when the determinant remains nonzero. It need not be maximum. For (4) condition on all blocks outside the selected column blocks. Keep only the contributing rows for which the full corresponding row block has \(w_i=0\). Their number \(s\) is a sum of \(r\) independent fair indicators. On these rows, any nonzero selected scalar component of \(Pw\) is a block with both local labels nonzero, because \(w_i=0\). These \(s\) scalar forms have row rank \(s\) on the designated pivot scalar columns. Select \(s\) independent pivot columns among those columns, all in distinct qubit blocks, and fix the rest. Any given subset of the resulting pivot blocks can independently be refreshed uniformly with probability \(\alpha\). The image of the refreshed blocks is uniform on an affine subspace of dimension at least the number of refreshed blocks (their designated scalar columns remain independent). Such a subspace has an information set of that size. Thus for an affine output image \(y\) the expectation of \(\eta^{|y|}\) is no more than \(((1+\eta)/2)^{\#\text{refreshed}}\). Average over refreshes and then over \(s\). This gives the explicit screen
\[
                    \pi_S^2\le (1-\alpha(1-\eta)/4)^r.
 \tag{5}
\]
For a normalized product output, the absolute overlap is at most \(\pi_S^{1/4}\), from the largest Schmidt coefficient across this cut. Therefore a large pivot count certifies an exponentially small product-port amplitude.

## 2. Small pivots locate a compatible input cut

If the disjoint-block pivot procedure stops after \(r\) pivots, every off-block entry of its Schur complement on wholly unused qubits is zero. Otherwise an unused row/column pair of qubits would permit another scalar pivot. As in ordinary Schur completion, choose a block diagonal \(D\) that absorbs the remaining diagonal **qubit** blocks on the unused coordinates: on wholly unused blocks, \(P-D\) is represented by the rank-\(r\) matrix \(P_{:,J}P_{I,J}^{-1}P_{I,:}\), where \(I,J\) are the selected scalar row/column positions. The difference elsewhere is supported on the \(2r\) used qubit blocks of rows or the same used blocks of columns, thus adds at most \(8r\) to rank. We construct \(k=\operatorname{rank}(P-D)\le9r\).

Although \(D\) is not initially a projection, writing \(D=P+E\) and \(\operatorname{rank}E=k\) gives
\[
             \operatorname{rank}(D^2-D)\le3k,\qquad
             \operatorname{rank}(D-D^*)\le2k
\]
where \(D^*\) is the symplectic adjoint. The first follows by expanding \(PE+EP+E(E-I)\), and the second by self-adjointness of \(P\). These defects are block diagonal. At most \(5k\) qubit blocks fail idempotence or self-adjointness. A self-adjoint two-by-two block over \(\mathbb F_2\) has form \(\bigl(\begin{smallmatrix}a&b\\c&a\end{smallmatrix}\bigr)\). Its square is scalar, and idempotence forces \(b=c=0\); hence it is 0 or the identity. Set all the bad blocks to zero. The resulting whole-qubit coordinate projection \(D'\) has
\[
                             k'=\operatorname{rank}(P-D')\le11 k.
 \tag{6}
\]
Let \(I'\) be the input region selected by \(D'\). This is a genuine input qubit cut, with \(\bigl|\,2|I'|-2|S|\,\bigr|\le k'\) from the rank difference of the two projections.

## 3. Small Choi entropies and a common ordering

Use the normalized Choi state \(J(U)=2^{-n/2}\sum_x |x\rangle\otimes U|x\rangle\) on all input and output qubits. It is a stabilizer state with binary stabilizer graph \(\{(v,Fv):v\in W\}\); signs and transposition of the first Pauli affect neither supports nor ranks. At the cut \(I'\cup S\), a supported stabilizer includes any \(v\) supported in \(I'\) with \((P-D')v=0\). This subspace has dimension at least \(2|I'|-k'\). Accordingly the log Schmidt rank, which for stabilizer states equals the number of cut ebits, is at most
\[
       |I'|+|S|-(2|I'|-k') \le \tfrac32 k'.
 \tag{7}
\]
Here one may see the Schmidt rank directly: on a region \(R\) the reduced state is a constant times the projector on the stabilizer subspace defined by the signed stabilizers supported in \(R\), since all other terms disappear under the complement trace. This gives \(\sigma(R)=|R|-\dim G_R\) for the exact log rank.

Run (5) on each prefix \(S\) in any chosen output order, certifying zero whenever \((1-\alpha(1-\eta)/4)^r\le\varepsilon^8\). If no cut passes this screen, \(r=O(\log(1/\varepsilon))\) at all cuts, and (6)--(7) construct for **every** output prefix some low-log-rank input/output cut. We do not need those constructed choices to be nested.

Indeed \(\sigma(R)\) is a submodular integer rank oracle. If \(r_G(\bar R)\) denotes the binary rank of the stabilizer labels projected onto the complement, then \(\sigma(R)=|R|-2n+r_G(\bar R)\); projection rank is the rank function on grouped pairs of Pauli coordinates. Minimize \(\sigma\) at each fixed output prefix, choosing the unique inclusion-minimal minimizer (cardinality tie-break). Use [polynomial-time submodular minimization](https://homepages.cwi.nl/~lex/files/minsubm6.pdf). As in the [two-basis construction](FactorTwoBasisPurity.md), intersection and union are feasible for the two nested boundary prescriptions; submodularity and minimality force the chosen minimizers to be nested. At any such cut with input part \(I\) and output part \(S\), \(\dim G_R\le2\min(|I|,|S|)\) by injectivity of the stabilizer graph projection onto either full port. Therefore
\[
                       \bigl|\,|I|-|S|\,\bigr|\le\sigma(R).
\]
Between adjacent chosen cuts there are one new output qubit and only \(O(1+\log(1/\varepsilon))\) new input qubits. Inserting these individually changes \(\sigma\) by at most one per qubit, directly from the projection-rank oracle. Thus an efficiently found full boundary order has Choi Schmidt dimension polynomial in \(1/\varepsilon\) at every cut. No geometric order or special form of \(F\) was supplied.

## 4. Exact phase-sensitive contraction

For each prefix \(R\) of this order, compute the subgroup \(G_R\) of supported signed stabilizers by binary linear algebra and Pauli sign tracking. If its rank is \(d_R\), a Clifford decoder sends its generators to \(+Z_1,\ldots,+Z_{d_R}\). This gives an explicit orthonormal basis \(B_R\) for the prefix reduced support: apply the inverse decoder to \(|0^{d_R},z\rangle\), for all \(2^{\sigma(R)}\) possible \(z\). The reduced support on a longer prefix is in the tensor product of the previous support with the added qubit, for any pure global state. Hence the complete transition matrix is given by the scalar overlaps
\[
                    \langle b^{R}_a\otimes s\,|\,b^{R+j}_b\rangle,\qquad s=0,1.
\]
All states in these overlaps have explicit Clifford preparations. These overlaps with their phases can be computed exactly by binary quadratic algebra. For example expand a Clifford overlap into a gate word over Hadamard, phase, CNOT and Pauli gates; its path bits have affine endpoint constraints, equal-modulus amplitudes, and a fourth-root quadratic phase. Binary Gaussian sums (or the two quadratic signs of [the balanced-path note](FactorBalancedAffinePaths.md)) evaluate the sum in polynomial time. This is an exact amplitude calculation, not a tableau-only comparison up to phase. At the full prefix compute the phase of its unique basis vector against the actual Clifford preparation of \(J(U)\) the same way.

Sequentially contract these transition matrices with \(\langle\bar\psi_{\rm prod}|\) on the input labels and \(\langle\phi_{\rm prod}|\) on the output labels in the found order. The bar means entrywise conjugation, so this Choi matrix element is precisely \(2^{-n/2}\langle\phi_{\rm prod}|U|\psi_{\rm prod}\rangle\). Multiply by \(2^{n/2}\) only in exact arithmetic. At every stage there are polynomially many entries and a fixed number field, with polynomial bit growth from the polynomial-length gate words and product factors. The costly high-entropy cases were screened at the actual unitary scale (5); the contraction does not try to estimate an exponentially small Choi overlap to fixed error and then multiply. This proves the exact-or-small deterministic bound.

[Stabilizer reduced support and cut entropy](https://arxiv.org/abs/quant-ph/0406168) and [phase-sensitive Clifford quadratic normal forms](https://arxiv.org/abs/quant-ph/0304125) are established tools. The new step here is the two-purity Pauli-label comparison for balanced product magic, followed by its constructive block-defect and nested-order consequences. The algorithm does not cover arbitrary magic-state injection with conditioned intermediate measurement records; in that setting the unitary-scale normalization in (3) is no longer the desired branch normalization. No full unrelativized \(P=BQP\) result follows.

Run \(\texttt{python3 verify_factor_balanced_clifford_ports.py}\) in normal mode. It compares dense Clifford reduced states with (2)--(4), tests the exact symplectic block screen and rounding to 0/1 qubit projections, verifies minimum prefix cuts and their nesting on small instances, and independently checks Choi ranks by dense partial traces. It is a finite checker of the mathematical reductions, not a scalable implementation of submodular minimization.
