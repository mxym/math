# Stable phase readout in a supplied stabilizer span

Let \(V=\mathbb F_2^n\) with normalized uniform measure. A **quadratic piece** is \(c\,\mathbf1_L(x)i^{q(x)}\), where \(L\subseteq V\) is an explicitly specified affine subspace and
\[
 q(x)=q_0+\sum_i a_i x_i+2\sum_{i<j} b_{ij}x_i x_j\pmod4 .
\]
Coefficients of pieces lie in a specified fixed number field \(K\subset\mathbb C\) closed under complex conjugation and containing the fixed roots of unity used below and \(\sqrt2\). Standard exact coordinates with rational entries are used. Let \(u\) be an explicit sum of \(M\) quadratic pieces with \(\|u\|_{L^2}\le B\) for a supplied integer \(B\ge1\). **There is no bound on the sum or the separate magnitudes of the coefficients.**

Fix \(h\) and a phase grade \(t\). An explicitly represented modular polynomial \(P:V\to\mathbb Z/2^h\) has grade at most \(t\) in the [conditional-variance convention](FactorConditionalVariancePhaseFibers.md): a nonconstant monomial with bit support \(S\) and nonzero coefficient \(c\) has grade \(|S|+h-1-v_2(c)\), and a constant has grade zero. Write \(e(P)=\exp(2\pi i P/2^h)\). This includes ordinary fixed-degree Boolean signs. Let \(g:V\to\mathbb F_2^m\) be any explicitly represented affine label. There is a uniform deterministic algorithm that, to any \(0<\varepsilon<1\), outputs a sparse vector satisfying
\[
 \left\|\widetilde F-\mathbb E_x
       [e(P(x))u(x)\mathbf e_{g(x)}]\right\|_2\le\varepsilon ,
\tag{1}
\]
in polynomial bit time in the explicit input size, \(B\) and \(1/\varepsilon\), with constants depending on \(h,t,K\). In particular it never scales its precision or number of shifts by \(\sum_j|c_j|\).

**Quantum consequences.** For a normalized, explicitly supplied coherent sum of \(M\) pure qubit stabilizer states, its phase-sensitive overlap with any grade-\(t\) diagonal phase applied to a single specified stabilizer state has a deterministic additive FPTAS in the input bit size and \(1/\varepsilon\). The expansion states can have unrelated supports and an arbitrarily ill-conditioned Gram matrix. Moreover, for any explicitly supplied \(M\) stabilizer vectors, it is possible to estimate the squared orthogonal projection of such a unit phase state onto their span, and to output an expansion approximating that projection vector in Euclidean norm, in the same polynomial bit complexity. The algorithm is not given or required to find an extent-minimizing decomposition. Nor does this simulate general input-product/output-product Clifford amplitudes, arbitrary adaptive circuits, or resolve \(\mathsf P\) versus \(\mathsf{BQP}\).

## 1. Exact affine moment and collision evaluation

Quadratic pieces are closed under affine pullback, pointwise multiplication and conjugation. Products of supports are intersections of affine equations. For phases the pullback of a bit \(x_i\) is an affine XOR; modulo four it has a representation with doubled quadratic terms. The doubled products in \(q\) only need the XOR values modulo two. Thus the indicated form of \(q\) is preserved. For any fixed number \(a\) of factors pulled back from \(u\) or \(\bar u\), their product is explicitly a sum of at most \(M^a\) pieces. A restriction with two or more variables pulled back to the **same** coordinate is permitted, as are shared affine variables.

The expectation of a single piece is exactly computable in polynomial bit time. Solve the affine constraints by binary elimination and substitute a parametrization; the resulting uniform sum is multiplied by the probability of the constraint. For an unrestricted phase eliminate one bit \(x_i\), writing its contribution as \(x_i(a+2\ell)\), with \(\ell\) a binary linear form and \(a\) constant modulo four. Its sum is \(1+i^a(-1)^\ell\). If \(a\) is even this is twice the indicator of \(\ell=a/2\bmod2\); solve and substitute that affine constraint. If \(a\) is odd it is \((1+i^a)i^{-a\ell}\), still a quadratic phase on the remaining variables after the constant factor. Induction evaluates the sum with at most the number of variables many eliminations. The sums, scalar factors and comparisons all have polynomial exact bit complexity; over a fixed field a nonzero ordered real sign is determinable in polynomial time. One explicit coefficient with large magnitude is only a large exact number, not a sampling cost.

This gives the following exact computations: \(L^2\) norms of \(u\) after arbitrary fixed affine restrictions, and any average
\[
       \mathbb E_{x,a,b}
             |u(\Phi(x,a))|^2 |u(\Psi(x,b))|^2
\tag{2}
\]
with \(\Phi,\Psi\) affine maps of independent uniform bit vectors \(x,a,b\), with any chosen coordinates fixed. This includes two translated copies with a common suffix \(x\), arbitrary fixed prefixes, and independent partially fixed translations \(a,b\). The algorithm expands \(M^4\) affine Gauss sums, not the exponentially many possible translations. All output scales are exact even after cancellations.

A phase of grade at most \(t\) stays in that grade under an affine restriction, since an XOR modulo \(2^h\) has the expansion with coefficient \((-2)^{j-1}\) in ordinary degree \(j\le h\); each new degree is paid for by its coefficient valuation. Its difference under two fixed shifts has grade at most \(t-1\): a top-degree term in the bit-substitution \(x_i\mapsto1-x_i\) either cancels or picks up a factor of two, and all its proper terms lower the support size. The counts of modular monomials and affine-piece description sizes remain polynomial for fixed \(h,t\).

## 2. Phase-free affine fibers, simultaneously and stably

At grade zero, for any prefix \(b\) of \(g(x)\), compute the energy stored under that prefix:
\[
 \begin{split}
 E_b &= \sum_{y\text{ extending }b}
       |\mathbb E_x u(x)\mathbf1_{\{g(x)=y\}}|^2\\
     &=\mathbb E_{x,x'} u(x)\overline{u(x')}
                \mathbf1_{\{g(x)=g(x'),\,g(x)_{1:|b|}=b\}} .
 \end{split}
\tag{3}
\]
The right side is a sum of \(M^2\) exactly tractable pieces on \(2n\) bits, since both constraints are affine. Energy is nonnegative. For \(F_y=\mathbb E u(x)\mathbf1_{g(x)=y}\), \(\|F\|_1\le\mathbb E|u|\le B\) and \(\sum_b E_b\le B^2\) at any fixed depth. Choose \(r=\varepsilon^2/(4B)\), traverse the binary prefix tree, and prune any node of energy less than \(r^2\). A discarded leaf has magnitude \(<r\), so the total squared discarded mass is at most \(r\sum_y|F_y|\le\varepsilon^2/4\). At each depth there are at most \(B^2/r^2\) surviving nodes. The retained leaf values themselves are exact one-copy sums with an affine constraint. Multiply them by the constant phase. If needed, round each exact field output with a polynomial number of bits to leave the total error below \(\varepsilon\). There is no group enumeration and no assumed \(L^\infty\) bound on \(u\).

## 3. Transferring the two-list conditional-variance induction

Use the following shift-averaging argument of [the arbitrary-bond tensor tree theorem](FactorTwoListTensorTreeFibers.md), here with the exact Gauss oracle from Section 1 replacing tree contraction. The details below also show precisely the required collision queries.

Write \(f(x)=e(P(x))u(x)\mathbf e_{g(x)}\). There is an explicit \(\delta\)-biased multiset \(D\subset V\) of size \(\operatorname{poly}(n,1/\delta)\), by standard small-bias constructions, e.g. [Naor--Naor](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf). For any Hilbert-valued test \(f\), and convolution \(T_L\) by a uniform list of shifts with bias at most \(\delta\),
\[
     0\le\|T_L f\|_2^2-\|\mathbb E f\|^2\le\delta^2\|f\|_2^2 .
\tag{4}
\]
This is Plancherel on \(V\), with the constant Fourier component held fixed. Shifted copies of \(D\) and mixtures of them remain \(\delta\)-biased.

Choose \(J\) translations of \(D\) into a disjointly indexed union \(L\) of size \(A=J|D|\). Two indices of \(L\) are *cross* if they belong to different translated blocks. With independent uniform translations, the expected value of
\[
       A^{-2}\sum_{a,b\ {\rm cross}}
                 \mathbb E_x |u(x+a)|^2|u(x+b)|^2
\]
is at most \(B^4\), since for each fixed \(x\) and any cross pair the two arguments are independent uniform words. Fix the translations bit by bit by the method of conditional expectations using (2). This obtains the bound deterministically; the normalized weight of identical-block terms is not used. At a prefix \(w\), define
\[
 M_w=A^{-1}\sum_a\mathbb E_x|u((w,x)+a)|^2+
      A^{-2}\sum_{a,b\ {\rm cross}}
            \mathbb E_x |u((w,x)+a)|^2|u((w,x)+b)|^2 .
\tag{5}
\]
The variable \(x\) is the remaining uniform suffix. Restricting a prefix causes no change to the shift list. The child average equals \(M_w\); at the root \(M_\varnothing\le Q:=B^2+B^4\). Use \(q=T_L f\) and write \(q_c=q(wc,\cdot)\) and \(d_c=q_c-\frac12(q_0+q_1)\) on the common suffix of the two children.

For a bounded child \(M_{wc}\le M_*\), the ordinary moment \(\|q_c\|_2^2\) is a first-list double sum. Discard within-block pairs; their total is nonnegative and at most \(M_*/J\) by Jensen applied to each block. Every remaining inner product is a lower-grade expression with a weight that is a product of two shifted restricted \(u\) copies and has \(L^2\) norm at most \(A\sqrt{M_*}\). The two labels coincide precisely when their affine difference, itself an affine label (constant here), is zero. We invoke the lower-grade algorithm and take the zero fiber.

For the mean-square inquiries \(\|\mathbb E q_c\|^2\), \(\|\mathbb E d_c\|^2\), choose a fresh bias-\(\delta'\) tail list \(L'\) of \(J'\) separately translated blocks, with \(A'\) indices. By the same conditional choice, arranged using (2), the following normalized cross-tail objective is bounded by \(4M_*^2\):
\[
 (AA')^{-2} \sum_{c,e\in\{0,1\}}\sum_{a,b\in L}
               \sum_{\substack{s,z\in L'\\s,z\ {\rm cross}}}
  \mathbb E_x |u((wc,x+s)+a)|^2 |u((we,x+z)+b)|^2 .
\tag{6}
\]
Indeed independently translating distinct tail blocks gives a product of the child second moments. Their total, after averaging over first-list indices, is at most \(2M_*\). There is no cross restriction on the first list at this step. Replace each squared mean by the second moment after \(T_{L'}\), discarding within-tail-block pairs exactly as above. Since \(\|q_c\|_2^2\le M_*\) and \(\|d_c\|_2^2\le4M_*\), the total smoothing and omission error for these two quantities is at most \(5M_*((\delta')^2+1/J')\). Expand those squared norms as first and second shift sums, including the signed linear coefficients for \(d_c\). Each retained inner product is lower grade on the same suffix: the distinct fixed prefixes and shifts are both absorbable into translations of one full-domain point, before restricting. Its \(L^2\) norm as a weight is at most \(2AA'M_*\) by (6). These facts remain true for an empty suffix; a list of coincident zero shifts with distinct block indices is allowed.

Here are parameters for the deterministic recursive choice. For \(n\ge1\) take
\[
 \begin{gathered}
 a_0=\frac{\varepsilon^2}{256(n+1)},\quad
 \tau=\frac{a_0}{4(n+1)},\quad
 \lambda=\frac{a_0}{1+Q},\quad M_*=6(1+Q),\\
 \delta=\frac{\varepsilon}{16B(n+1)},\quad
 J,J'\ge100M_*/\tau,\qquad
 \delta'=\tau/[100(1+M_*)].
 \end{gathered}
\]
Use the least adequate integers for the block counts. At a surviving prefix, denote the conditional mean and variance of \(q\) by \(\mu_w,V_w\), choose the minimum estimated child score
\[
          V_{wc}+\|\mu_{wc}-\mu_w\|^2+\lambda M_{wc},
\]
and go to that child. The average exact score equals \(V_w+\lambda M_w\). The root value is at most \(2a_0\) by (4)--(5). At any later accepted prefix, previous score errors at most \(\tau\) imply \(V_w+\lambda M_w\le2a_0+2n\tau<3a_0\); thus all current children satisfy \(M_{wc}\le M_*\) **before** testing them. For each score the three necessary squared quantities are the ordinary second moment of \(q_c\), the squared mean of \(q_c\), and the squared mean of \(d_c\). The total nonrecursive smoothing/omission error is below \(\tau/4\) by the displayed choices. The sums of absolute expansion coefficients in the three expressions are at most \(1,1,4\), respectively. For each retained term call induction at additive \(\tau/32\) and an integer norm bound larger than \(2AA'M_*\) (or the first-list bound), and read its zero fiber. Then the score error is below \(\tau\), closing the accepted-prefix invariant.

At the leaf \(w\), \(\mu_w=q(w)\), an explicit sparse sum of the \(A\) shifted input evaluations. The sum of squared mean changes along the chosen path is at most \(2a_0+2n\tau\), so the distance from this leaf value to the original mean is at most \(\sqrt{3na_0}<\varepsilon/2\). For \(n=0\) evaluate directly. Each lower-degree call uses algebraically exact restriction/translation and multiplication of two sums of pieces, hence at most squares the number of pieces. The number of recursive levels is the fixed \(t\). The norm bounds and accuracy parameters have polynomial size in \(n,B,1/\varepsilon\); all exact data, including any cancellations and coefficient bit lengths, have polynomial bit size because fixed-field arithmetic is carried out on products of only a grade-dependent constant number of original pieces and bounded-degree Gauss operations. This proves (1).

## 4. Coherent state overlaps and robust linear projection

The [Dehaene--De Moor normal form](https://arxiv.org/abs/quant-ph/0304125) writes a phase-specified pure stabilizer amplitude as \(2^{-r/2}\mathbf1_L i^{q(x)}\) times a known root of unity, where \(r=\dim L\); a quadratic phase given on the affine coordinates can be extended to the ambient space by an affine left inverse. The amplitude of an explicitly supplied coherent sum \(\psi=\sum_j c_j s_j\) is therefore a quadratic-piece sum. Its large coefficients pose no problem when evaluated using exact input.

Let \(s\) be a supplied pure stabilizer, with affine support \(L\) of dimension \(r\), and let \(x=\Phi(y)\) parametrize it bijectively by uniform \(y\in\mathbb F_2^r\). For \(D_P|x\rangle=e(P(x))|x\rangle\), the desired overlap is \(\mathbb E_y[e(P(\Phi(y)))u(y)]\), where
\[
                  u(y)=2^{r/2}\bar\psi(\Phi(y))\,i^{q_s(\Phi(y))}
\]
times the known global phase. This is a quadratic-piece sum, and \(\|u\|_2^2=\sum_{x\in L}|\psi(x)|^2\le1\). Thus the overlap is estimated at its **actual normalized scale** without exponential rescaling. Interchanging the endpoints uses the adjoint phase and complex conjugation, and any surrounding Clifford gates can be absorbed by their phase-aware action on stabilizers. Affine labels permit obtaining all the indicated fiber overlaps simultaneously.

For the projection statement, calculate the exact Gram matrix of the supplied stabilizers by Section 1. Test ranks exactly, and form a linearly independent orthogonal basis \(b_j\) by exact projections onto each previous span, equivalently the corresponding principal Gram solves. Each \(b_j\) is an explicit expansion in the original list. Fixed-field determinant/cofactor bounds show that all coefficients and the nonzero norms have polynomial bit descriptions; in particular all nonzero squared norms are at least \(2^{-\operatorname{poly}(\text{input size})}\), by the coefficient field norm or algebraic separation. Choose exact dyadic multipliers so \(v_j\) are orthogonal with \(\tfrac12\le\|v_j\|\le1\). This avoids adjoining square roots of many individual Gram eigenvalues. Estimate each \(\langle v_j|D_P|s\rangle\) to \(\varepsilon/(16(M+1))\). Summing the quotients of their squared moduli by \(\|v_j\|^2\) estimates the total projection probability to within \(\varepsilon\). Inserting the approximate overlaps divided by \(\|v_j\|^2\) as coefficients of \(v_j\) gives the projection vector with error at most \(\varepsilon\) by orthogonality. The needed numerical divisions are by quantities at least \(1/4\). One never infers small errors in an ill-conditioned original coordinate basis from approximating its overlaps term by term.

## 5. Scope and verification

[Bravyi et al.](https://arxiv.org/abs/1808.00128) give the standard stabilizer-rank and extent simulation framework, and [the rank/extent bound of arXiv:2610.06819](https://arxiv.org/abs/2610.06819) controls the size of an optimized expansion in terms of rank, not the total coefficient sum of arbitrary supplied data. The exact Gauss calculations here are standard by themselves, and the two-list induction was developed for explicit tree weights in the preceding research note. The difference is the new moment service **on a coherent affine-quadratic sum with unrelated supports**, and the exact prefix-energy base. This gives robust additive phase estimates and a stable projection algorithm even when reducing the error of term-by-term phase estimates in proportion to their coefficients would be impractical. We neither find a low-rank expansion nor bound its minimum coefficient norm, and no weak simulation of an arbitrary quantum circuit is claimed.

Run normal Python 3:
~~~sh
python3 verify_stabilizer_span_phase_fibers.py
~~~
The checker compares its affine-quadratic Gauss solver, partially fixed translation collisions, conditional prefix energies, and exact cancellation cases with explicit independent finite sums. The normal replay verifies 200 affine Gauss sums, 24 conditional collisions (including exact cancellation at coefficient magnitude at least 2^120), 728 prefix energies, 239 pruned leaves and an orthogonal projection identity. The theorem's uniform bit complexity is analytic.
