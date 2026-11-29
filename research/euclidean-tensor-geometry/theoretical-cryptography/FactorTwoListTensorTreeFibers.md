# Two-list conditional-variance estimation for arbitrary-bond tensor trees

Fix the physical alphabet as a constant-size product of uniform prime digits, and fix a modular phase grade \(t\) as in [the moment-bounded phase theorem](FactorConditionalVariancePhaseFibers.md). Let \(u(x)\) be the scalar contraction of a **supplied explicit bounded-arity tree tensor network** with one such symbol, or a deterministic singleton, at each vertex. The network may have arbitrary explicit bond sizes. There is no pointwise or higher-moment bound on \(u\). Given an integer \(B\ge1\) with \(\|u\|_{L^2}\le B\), an additive finite abelian label \(g(x)=\sum_v g_v(x_v)\), and \(0<\varepsilon<1\), a uniform deterministic algorithm produces a sparse vector with
\[
  \left\|\widetilde F-
      \mathbb E\!\left[e(P(X))u(X)\mathbf e_{g(X)}\right]\right\|_{\ell_2(G)}
                            \le\varepsilon .
\]
Its bit time is polynomial in the explicit input size, \(B\) and \(1/\varepsilon\), with exponents depending only on the grade, digit sets and maximum arity. Tensor entries are Gaussian rational or in a common fixed effectively represented algebraic field.

**Quantum consequence.** For any fixed cyclic qudit dimension \(d\), the complex overlap of any phase-specified pure cyclic Weyl stabilizer state (free or nonfree) and any normalized pure state in an explicit bounded-arity open tree tensor network has an additive deterministic FPTAS. The tensor-tree bond dimension need not be fixed. In particular this includes **arbitrary explicitly represented polynomial-bond MPS**, with no condition on higher moments, in interaction with a stabilizer of unrelated geometry. This strengthens [the fixed-bond tensor-tree theorem](FactorStabilizerTensorTreeOverlap.md); the proof now uses no amplitude discretization or grid exponential in the bond dimension. The normalized overlap scale is essential. It is not a general Clifford product-input/product-output amplitude algorithm or a resolution of \(\mathsf P\) versus \(\mathsf{BQP}\).

## 1. Exact collision averages are available for tree weights

Use the vector test \(\mathbf f(x)=e(P(x))u(x)\mathbf e_{g(x)}\) and normalized uniform domain throughout. A group digit shift adds componentwise in the corresponding prime field. A restriction of any collection of digits or a coordinate shift only changes a vertex's local tensor table. Products and conjugates of a fixed number of copies on the same tree use tensor products of their bond spaces, with polynomial cost since the number of copies and arity are fixed.

For shifts \(a,b\) and a fixed prefix \(w\), expectations of the following over the uniform suffix \(x\) are exactly computable:
\[
 |u((w,x)+a)|^2,\qquad
 |u((w,x)+a)|^2\, |u((w,x)+b)|^2 .
\tag{1}
\]
A prefix is in a fixed order of individual digits, not necessarily whole physical sites. In fact one can additionally average over **independent variable shifts**, with any specified digits fixed. E.g. \(a=a_0+y,b=b_0+z\) may use different shifts \(y,z\) of which the unknown digits are independent uniform, along with the common suffix \(x\). In the four-copy combined network, after fixing any given digits, the remaining randomness at each physical or virtual vertex is independent of the others. Sum the corresponding constant-size local table over the local joint values, then contract the tree. Thus the assertion is about averages of the magnitude products, not evaluating a nonlocal threshold. Complex conjugation preserves the common field; each nonnegative scalar in (1) is real. Exact sums and comparisons have polynomial bit time using the fixed field and explicit tensor data.

Below, we use the [small-bias shift-average bound](FactorConditionalVariancePhaseFibers.md)
\[
 0\le \mathbb E\|T_L h\|^2-\|\mathbb E h\|^2
       \le \delta^2\mathbb E\|h\|^2
 \tag{2}
\]
on any such uniform digit group. A \(\delta\)-biased kernel \(D\) is an explicit uniform multiset of size polynomial in the number of digits and \(1/\delta\), e.g. the finite-field trace evaluation there; group products handle a fixed number of primes. Shifting \(D\) by an arbitrary offset multiplies each character mean by a unit scalar. Any uniform mixture of translated blocks \(D+t_j\) is therefore still \(\delta\)-biased.

## 2. Diversify the shifts while omitting within-block correlations

Let \(S=|D|\), choose \(J\) translated blocks, write \(L\) for their disjointly indexed multiset union of size \(A=JS\). Distinguish two indices of \(L\) as cross-block when their block numbers differ, even if the actual shifts coincide. There is a deterministic polynomial-time choice of their translations such that
\[
   A^{-2}\sum_{a,b\in L:\ {\rm cross}}
                \mathbb E |u(X+a)|^2|u(X+b)|^2 \le B^4 .
\tag{3}
\]
If all translations are chosen independently uniformly, for fixed \(X\), base shifts and different block indices the two shifted arguments are independent uniforms. Thus the average of the left side over translations is at most \(B^4\). Fix the digits of all \(J\) translations one at a time by the method of conditional expectations: the objective is a sum of four-copy terms of exactly the form (1) with some shift digits unfixed. Evaluate those expected sums by local table averaging and tree contraction, and choose a digit minimizing the conditional objective. The objective contains polynomially many pairs for the parameters used below. Neither globally character enumeration nor testing a sparse exceptional shift set is needed.

For a prefix \(w\), use the notation \(\mathbf f_a^{(w)}(x)=\mathbf f((w,x)+a)\) on its common suffix. Define the nonnegative potential
\[
 M_w= A^{-1}\sum_a \mathbb E\|\mathbf f_a^{(w)}\|^2+
       A^{-2}\sum_{a,b:\ {\rm cross}}
           \mathbb E\|\mathbf f_a^{(w)}\|^2\|\mathbf f_b^{(w)}\|^2 .
\tag{4}
\]
This is normalized by the list sizes. It is exactly computable, \(M_\varnothing\le Q=B^2+B^4\), and its average over the next digit's children is \(M_w\). In particular \(M_{wc}\le rM_w\) when the next digit has \(r\) possible values. A key point is that the root bound \(Q\) does **not** grow with the number \(J\) of blocks. The individual cross products at a bounded prefix have \(L^2\) norm at most \(A\sqrt{M_w}\), even though \(\|u\|_4\) itself may be arbitrarily large.

Let \(\mathbf q=T_L\mathbf f\) and \(\mathbf q_c(x)=\mathbf q(wc,x)\). In expanding \(\mathbb E\|\mathbf q_c\|^2\), we omit terms with both first shifts from the same block. Their exact total equals
\[
      J^{-2}\sum_{j=1}^J
          \mathbb E\left\|S^{-1}\sum_{a\in D+t_j}
                         \mathbf f_a^{(wc)}\right\|^2
      \le M_{wc}/J
\tag{5}
\]
by Jensen. We do not ask the recursion to estimate large individual self-collisions and then cancel them. For each remaining pair, the inner product is a grade-\((t-1)\) test with tree weight \(u((wc,x)+a)\overline{u((wc,x)+b)}\) and zero additive label for the difference of the two labels. The \(L^2\) bound follows from (4); the original high moments are not used.

## 3. A second list handles conditional means and different children

Fix an accepted parent prefix \(w\) and suppose \(M_{wc}\le M_*\) for all its candidate children, with \(r\le r_0\) a fixed alphabet cap. Define on their common suffix
\[
R_c=A^{-1}\sum_a\mathbb E\|\mathbf f_a^{(wc)}\|^2,\qquad
\mathbf d_c=\mathbf q_c-r^{-1}\sum_e\mathbf q_e .
\]
Then \(R_c\le M_*\), \(\|\mathbf q_c\|_{L^2}\le\sqrt{M_*}\), and \(\|\mathbf d_c\|_{L^2}\le2\sqrt{M_*}\).

We need the squared means of \(\mathbf q_c\) and \(\mathbf d_c\), and cannot assume that an arbitrary secondary shift preserves the collision bound of the first list. Construct a **new** tail list \(L'\) of \(J'\) translated blocks of a bias-\(\delta'\) kernel \(D'\) on the suffix, with \(A'=J'|D'|\). Choose the translations by minimizing the conditional expectation of
\[
 \frac{1}{A^2(A')^2}
 \sum_{c,e}\sum_{a,b\in L}
 \sum_{\substack{s,z\in L'\\{\rm cross\ in}\ L'}}
      \mathbb E_x \|\mathbf f_a^{(wc)}(x+s)\|^2
                  \|\mathbf f_b^{(we)}(x+z)\|^2 .
\tag{6}
\]
No restriction on the blocks of \(a,b\) is made in (6). With independent uniform secondary translations the unconditioned objective is at most \((\sum_c R_c)^2\le r_0^2 M_*^2\), since on a cross pair the two suffix translations are independent. Each conditional objective again uses (1), with fixed distinct child digits and partially fixed independent tail shifts averaged locally. All retained products then have \(L^2\) norm at most \(AA'r_0M_*\). On an empty suffix the kernel is the singleton zero; repetitions of offsets in different blocks are harmless, and the same calculation applies.

To estimate \(\|\mathbb E\mathbf q_c\|^2\) and \(\|\mathbb E\mathbf d_c\|^2\), compute \(\mathbb E\|T_{L'}\mathbf q_c\|^2\) and \(\mathbb E\|T_{L'}\mathbf d_c\|^2\) respectively. Equation (2) bounds their total smoothing error by \(5 M_*(\delta')^2\). Omit terms with both secondary offsets in the same block; their exact contributions are averages of the squared norms of one-block translates, at most \(M_*/J'\) and \(4M_*/J'\), by \(L^2\) contraction of each shift average. For cross pairs in \(L'\), expand the weight into two first-list sums and, for \(\mathbf d_c\), the explicit child difference. A fixed pair is the inner product at **one common suffix** between two different shifts/restrictions of \(\mathbf f\), so the modular grade drops by one. To see this even for \(c\ne e\), put both assigned child digits into the translations of the same full input prefix before restricting. The zero label is the difference of the site-additive labels under those local changes. The bound from (6) applies to all these lower-grade tests, whether or not \(a,b\) came from different first blocks.

## 4. Completing the deterministic recursion

Use induction on grade, with Section 5 below at grade zero. For the current \(n\)-digit instance, take
\[
 \delta=\frac{\varepsilon}{16B(n+1)},\quad
 c_0=\frac{\varepsilon^2}{256(n+1)},\quad
 \tau=\frac{c_0}{4(n+1)},\quad
 Q=B^2+B^4,\quad
 \lambda=\frac{c_0}{1+Q},\quad
 M_*=3r_0(1+Q).
\]
Choose \(J,J'\ge\lceil100 M_*/\tau\rceil\), at that stated polynomial size, and \(\delta'=\tau/(100(1+M_*))\). Construct the first list once. At each accepted parent construct the second list for its common tail as in Section 3. Work with \(\mu_w=\mathbb E \mathbf q(w,X_{\rm tail})\) and conditional variance \(V_w\). The exact score of a candidate \(c\) is
\[
    V_{wc}+\|\mu_{wc}-\mu_w\|^2+\lambda M_{wc}.
\]
Its average over \(c\) is the parent potential \(V_w+\lambda M_w\). At the root the potential is at most \(2c_0\) by (2), (3) and (4). If scores at previously accepted nodes were within \(\tau\) and each time the minimum estimated score was chosen, the potential at the current parent is at most \(2c_0+2n\tau<3c_0\). It follows that every tested child indeed has \(M_{wc}\le M_*\) by (4), **before** using any lower-grade calls there.

Estimate the first ordinary second moment by Section 2 and the two smoothed second moments by Section 3. Subtract the smoothed \(\mathbf q_c\)-moment from the ordinary one, and add the smoothed \(\mathbf d_c\)-moment. The sum of omission and tail smoothing errors is at most
\[
             M_*/J + 5M_*/J' + 5M_*(\delta')^2 <\tau/4.
\]
Expand retained cross terms; the sums of absolute expansion coefficients are at most \(1,1,4\), respectively. Invoke the induction estimator at additive \(\tau/32\) on each required test, with a common valid integer second-norm bound \(1+A^2(A')^2r_0^2(1+M_*)^2\). Read only the zero fiber, taking real parts after the sums. All errors together are below \(\tau\). This justifies the use of the accepted-prefix guarantee at later levels and makes the argument non-circular.

As in the earlier [conditional-variance path](FactorConditionalVariancePhaseFibers.md), choose a minimum estimated child score, with deterministic ties. The excess over the exact minimum is at most \(2\tau\). The sum of squared mean increments along all \(n\) choices is at most \(2c_0+2n\tau<3c_0\). Cauchy–Schwarz bounds the distance between the final mean (just the value of \(\mathbf q\) at that leaf) and the original mean by \(\sqrt{3n c_0}<\varepsilon/2\). Explicitly sum the polynomially many first-list terms at the final leaf; this gives a sparse vector rather than a full allocation of \(G\).

All list sizes, all numbers of collision evaluations and all recursive norm and accuracy parameters are polynomial in \(n,B,1/\varepsilon\). Every lower call uses a product of two copies of the tree with fixed different offsets and the same suffix; the disjoint local input averaging used for (1) stays valid. The recursive depth is the fixed phase grade. Counts and coefficient sizes are therefore polynomial in the original explicit input and the indicated numerical parameters, even when the bond cap is not fixed. In particular the proof does not construct a bounded-width automaton for the new weights.

## 5. Phase-free tree fibers: canonical messages and sparse pruning

At grade zero the modular phase is constant. Compute the exact squared \(L^2\) norm of the scalar weight by two-copy transfer. If zero return zero. Otherwise divide by this norm in the analysis and restore it at the end (using \(B\) to set output precision). A normalized scalar weight \(u(x)\) on the uniform domain is precisely \(\sqrt{\prod d_v}\) times the amplitude of a normalized tree state. Conjugate the tensors if needed to view it as a bra. Use the [tree Gram normalization](FactorStabilizerTensorTreeOverlap.md), Sections 2 and 4, to write its uniformly scaled messages \(m_v\) with local multilinear maps \(L_{v,x}\) satisfying
\[
  m_v=L_{v,x}\bigotimes_c m_c,\qquad
  \mathbb E_x L_{v,x}L_{v,x}^*\preceq I.
\tag{7}
\]
For bit implementation at arbitrary explicit bond dimension, the Gram recursion (one adjoint and one forward copy) still has polynomial bit complexity. Nonzero Gram eigenvalues and distinct eigenvalue gaps are \(\ge2^{-\operatorname{poly}(N)}\): take the coefficient-field norm of a characteristic polynomial, clear denominators, and use ordinary algebraic root separation on its squarefree part of polynomial degree and coefficient bit size. The status of zeros and spectral root counts can be found by exact polynomial or inertia computations over the fixed field. Approximating the spectral projectors using interpolation on the distinct roots and forming their square-root combinations requires only polynomially many bits, since there are polynomially many factors, each of at most exponential norm. This reasoning also applies to singular bonds; the support inverse ignores their zero eigenspaces. Use Gaussian-rational approximations to the maps shrunk so (7) remains exact. The covariance argument of that earlier note gives root \(L^2\) error at most twice the sum of per-vertex row-block approximation errors, also in arbitrary bond dimension. The Grams can be computed before rescaling the network: the root support inverse square root itself normalizes the root scalar. Thus we may work with exactly rational contractions satisfying (7), losing at most a chosen fraction of the task error after rescaling. This approximation of the maps is not a grid discretization of the messages.

Let \(D_{\max}\) denote a bound on the explicit message dimension. Each exact \(\mathbb E m_vm_v^*\preceq I\) by independence and (7), so \(\mathbb E\|m_v\|\le\sqrt{D_{\max}}\). Compute bottom-up the table of vector messages
\(\mathbb E[m_v\,\mathbf1_{\{\text{subtree label}=y\}}]\). Merge children by tensor product and additive label convolution, sum over the vertex symbol, and prune vector entries whose Euclidean norms are less than \(h\). At each merge the current table has an exact interpretation: each entry is the expectation of the true local message on a subset of words (the words whose labels passed all already applied pruning masks). This holds by multilinearity and independence, and deleting one entry simply excludes that label's entire remaining set of words. Therefore the sum of vector norms at any node before or after a mask is at most \(\mathbb E\|m_v\|\le\sqrt{D_{\max}}\). There are at most \(\sqrt{D_{\max}}/h\) retained entries, and fixed arity makes merges polynomial.

Here is a bound on error transport that does not multiply bond-dependent losses at every tree level. Introduce the final masks one at a time in bottom-up order and telescope at the root. For the mask at \(v\), its discarded local table \(E_v(y)\) has every norm \(<h\) and all earlier sibling masks still act by retaining subsets of their independent local words. No ancestor mask of \(v\) has been applied yet. Condition on all words outside the subtree of \(v\). The outside contraction is a scalar row \(A_{\rm out}\) applied to \(v\)'s message, and it adds a fixed outside label. For every vector \(z\) in \(v\)'s message space, inserting \(z\) in place of this message gives \(\mathbb E_{\rm out}|A_{\rm out} z|^2\le\|z\|^2\): propagate its deterministic covariance \(zz^*\preceq\|z\|^2 I\) upwards using (7) and the independent sibling covariances \(\preceq I\), which remain bounded after their masks. Taking the trace on a basis gives \(\mathbb E\|A_{\rm out}\|^2\le D_{\max}\). Thus the change at any root label is bounded by \(h\sqrt{D_{\max}}\), even though the chosen \(E_v\) entry depends on the outside label:
\[
 \left|\mathbb E_{\rm out} A_{\rm out}
                       E_v(y-g_{\rm out})\right|
                  \le h\,\mathbb E_{\rm out}\|A_{\rm out}\|
                  \le h\sqrt{D_{\max}}.
\]
This argument uses no assertion that a pointwise message is contractive. After all masks the root error vector has \(\ell_\infty\le n_{\rm v}h\sqrt{D_{\max}}\); its \(\ell_1\) norm is at most one, since the removed full words form a single subset and the root \(L^2\) norm is at most one. Hence its \(\ell_2\) norm is at most \(\sqrt{n_{\rm v}h\sqrt{D_{\max}}}\). Choose \(h\) an inverse polynomial in \(B,1/\varepsilon,n_{\rm v},D_{\max}\) to allocate the desired normalized error, and multiply back by the original norm and the constant phase. This proves the induction base with no higher moment or grid requirement.

## 6. Quantum application and limits

Use the [cyclic stabilizer digit gauge](FactorWeightedPhaseDigitGauge.md) to flatten the stabilizer, with no freeness assumption. The local Fourier and radix reindexing acts on one tensor index of the other state and preserves the tree and its bond dimensions. After gauging, the stabilizer amplitudes are \(\alpha d^{-n_{\rm phys}/2}\) times a modular phase of fixed grade, with each primary phase using only its own prime digits. Put \(u(x)=d^{n_{\rm phys}/2}\langle\chi_{\rm gauged}|x\rangle\); represent this with local \(\sqrt d\) factors. Then \(\|u\|_2=1\), and the desired complex overlap is \(\alpha\) times the fiber sum (take trivial \(G\) for just the overlap). The global phase is supplied as in the digit gauge and approximable separately. The normalized scale is enforced with no exponential conversion.

Tree contraction, covariance normalization and the [method of conditional expectations](https://www.designofapproxalgs.com/book.pdf), Chapter 5, are prior methods. [Pérez-García–Verstraete–Wolf–Cirac](https://arxiv.org/abs/quant-ph/0608197) give standard MPS canonical forms, and [Van den Nest](https://arxiv.org/abs/0911.1624) gives randomized overlap estimation on computationally tractable states. The new part here is diversification of biased-kernel translations by exact collision averages, the normalized guard with omission of within-block terms at both levels, and sparse covariance error transport for the base tree fibers. The algorithm requires **a single explicit tree for the weight**, so collision copies remain on the same tree. Merely assuming an efficiently evaluable full-word weight, or two unrelated network topologies in a product, does not give the conditional collision contractions. No weak simulation of general circuits or equality/separation of the complexity classes is implied.


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_two_list_tensor_tree_fibers.py
~~~

The self-contained checker tests 16 first and 16 secondary lists by exact conditional objectives and collision calculations, with 1,884 such checks and 108 within-block omission identities or bounds. It also compares sparse tree fibers to independent enumeration on 24 trees and 1,092 words, testing all 120 bottom-up mask changes including variable message dimensions. The actual algorithm uses tensor contractions rather than the checker's enumeration.
