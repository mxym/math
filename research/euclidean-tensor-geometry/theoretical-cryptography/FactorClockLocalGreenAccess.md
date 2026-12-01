# Local preconditioning and sparse boundary witnesses for an anchored quantum clock

Can the positive Green-function reduction be made classically accessible by a uniformly short-range preconditioner, or by retaining just a sparse set of boundary coordinates in a variational solve? For the explicit five-sparse PromiseBQP-complete family below, there is a sharp depth/conditioning tradeoff for the former and a single-source exponential support obstruction for the latter. These are statements about specified access mechanisms, not lower bounds on arbitrary classical algorithms.

## 1. A well-conditioned-by-polynomial Green problem with a long relative response

Let \(U_1,\ldots,U_T\) be the given real work gate list, \(V=U_T\cdots U_1\), \(e_b\) the computational start, and \(P\) the diagonal flag-1 projector; \(p=\|PV e_b\|^2\). In this note \(T\ge2\),
\[
 a=1/T,\qquad \mu=1/[2T(T-1)].
\]
Use exactly the following positive quadratic form:
\[
 x^{\mathsf T} A x
   =a\|x_0\|^2+\sum_{t=1}^{T}\|x_t-U_t x_{t-1}\|^2
      +\mu\|P x_T\|^2 .
 \tag{1}
\]
Write \(G=A^{-1}\), \(f=e_0\otimes e_b\), and \(g=e_T\otimes V e_b\). The vector \(g\) is used only in the proof of the lower bound, not as data supplied to a computing algorithm.

Gauge the propagation by the partial products to the scalar stiffness matrix \(K\) of a chain, with anchor \(a\). Its inverse before the mark is \(K^{-1}_{st}=T+\min(s,t)\), by inverting the first differences. In the unmarked final projector sector the scalar inverse is unchanged, and in the marked sector it is a rank-one update at time \(T\). With the stated \(\mu\), this gives
\[
 \begin{split}
 f^{\mathsf T} G f &= T-\tfrac12p,\\
 (G f)_T &= (T I-P) V e_b,\\
 f^{\mathsf T} G g &= T-p,\qquad
 g^{\mathsf T} G g=2T-2p.
 \end{split}                                                    \tag{2}
\]
All formulas apply to the same marked system. In particular the additive gap about \(T-1/4\) is \(1/12\) for the \(1/3,2/3\) acceptance promise without postselection. The additional property needed here is the **constant relative endpoint correlation**
\[
 \frac{f^{\mathsf T}Gg}{\sqrt{(f^{\mathsf T}G f)(g^{\mathsf T}G g)}}\ \ge\ \frac{1}{2\sqrt 2}. \tag{3}
\]
The form (1) gives \(\|A\|\le4\) and the inverse of \(K\) gives \(\lambda_{\min}(A)\ge[2T(T+1)]^{-1}\). A piecewise linear triangular time vector vanishing at the endpoints, with work orientations transported by the gates, has Rayleigh quotient \(O(T^{-2})\), so \(\kappa(A)=\Theta(T^2)\). A computational-basis row contains at most five entries for explicit native Hadamard/Toffoli/NOT/identity gates; the entries are polynomial-bit elements of \(\mathbb Q(\sqrt2)\) obtainable directly from the given list. Thus the threshold is PromiseBQP-complete on this family by [real gate universality](https://arxiv.org/abs/quant-ph/0301040) and (2); membership uses the source circuit included in the description. No hidden row or amplitude oracle is used.

This is the same open-clock idea as in [the comparison-rigidity result](./FactorClockComparisonRigidity.md), but with a different anchor and marker chosen for (3). Nothing below requires a comparison-positive matrix or a moving frame.

## 2. A sharp time-range versus spectral-conditioning tradeoff

A square invertible real matrix \(S\) has *clock width* \(r\) if its work blocks \(S_{ts}\) vanish for \(|t-s|>r\). It can mix all data basis states inside each permitted block, and can depend arbitrarily on the entire gate list. Let \(B=S^{\mathsf T} A S\) have condition number \(\kappa\).

**Lower bound.** For every such \(S\),
\[
                  (2r+1)\sqrt\kappa\ \ge\ T/2 .                    \tag{4}
\]
There is no bit precision or computational assumption on \(S\) in this direction. To prove it, first recall the relative Chebyshev inverse bound for SPD \(B\): there is a polynomial \(q_{k-1}\) of degree at most \(k-1\) with
\[
 \|I-B q_{k-1}(B)\|\le 2\left(\frac{\sqrt\kappa-1}{\sqrt\kappa+1}\right)^k.
 \tag{5}
\]
For nontrivial condition number this follows by scaling a degree \(k\) Chebyshev polynomial to equal one at zero and then dividing its complement by the variable. The scalar case uses the exact constant reciprocal. This is the polynomial mechanism behind [Demko, Moss and Smith's band-inverse decay bounds](https://www.ams.org/mcom/1984-43-168/S0025-5718-1984-0758197-9/S0025-5718-1984-0758197-9.pdf).

The width of \(B\) is at most \(2r+1\). Take \(k=\lfloor T/(2r+1)\rfloor\). For \(k\ge1\), the width of \(S q_{k-1}(B)S^{\mathsf T}\) is at most \(k(2r+1)-1<T\), so its \(f,g\) bilinear form vanishes. Since \(G=S B^{-1}S^{\mathsf T}\), (5) and Cauchy–Schwarz in the \(B^{-1}\) metric give
\[
 |f^{\mathsf T} Gg|
   \le 2 e^{-2k/\sqrt\kappa}
             \sqrt{(f^{\mathsf T}G f)(g^{\mathsf T}G g)} .
\]
Apply (3): \(k\le \frac12\log(4\sqrt2)\sqrt\kappa\), which implies (4). If \(k=0\) the claimed bound already holds. All quantities are tied to the actual input direction; this is not a slow-mode witness chosen in an unrelated work sector.

**Matching upper bound for the structural tradeoff.** For each integer \(0\le r\le T\), write \(\nu=16/(r+1)^2\) and take the degree-\(r\) inverse polynomial of (5) for \(A+\nu I\), using the enclosing interval \([\nu,4+\nu]\). Its relative residual is less than \(1/2\): the condition on that interval is \(1+(r+1)^2/4\le \frac54(r+1)^2\). Thus \(D=q_r(A+\nu I)\) is positive, has clock width \(r\), and satisfies
\[
 \tfrac12(A+\nu I)^{-1}\preceq D\preceq\tfrac32(A+\nu I)^{-1}.
\]
The lower block Cholesky factor \(D=S S^{\mathsf T}\) retains width \(r\). Indeed the recursion for each block below that band starts from a zero block and has no previous-column products with both factors in band. The spectrum of \(S^{\mathsf T}AS\) is that of \(A^{1/2}D A^{1/2}\), so
\[
 \kappa(S^{\mathsf T}AS)\le 3\bigl(1+2\nu T(T+1)\bigr)
     =O\bigl(1+(T/(r+1))^2\bigr).
\]
The polynomial \(D\) is uniform and uses \(r\) sparse-matrix applications **to a supplied full vector**. This is not efficient succinct access to that full vector or to the Cholesky factor. For power-polynomial preconditioning at width \(O(\log n)\), separate entries can also be computed by enumerating at most \(5^{O(r)}\) paths from their row. Equations (3)–(4) prove that these local access primitives alone cannot reduce the total polynomial-propagation radius below a constant fraction of the computation. They do not rule out efficient symbolic manipulation over that radius.

## 3. Cutting at the endpoint: exact complement and failure even for one sparse witness

If all intermediate clock slices are eliminated, the exact endpoint Schur energy is
\[
      a\|x_0\|^2 +\tfrac1T\|x_T-V x_0\|^2 +\mu\|P x_T\|^2.       \tag{6}
\]
In the gauged work frame it follows by linear interpolation and Cauchy–Schwarz on the \(T\) differences; the optimal differences are all equal. Thus the long-range block is \(-V/T\), not a scalar local coupling. Formula (6) is computable as a *composition* of input gates, but that does not give sparse coordinate access.

For a right-hand side \(f\) supported on one basis coordinate, a standard variational lower certificate for \(f^{\mathsf T}Gf\) is
\[
       J(x)=2 f^{\mathsf T}x-x^{\mathsf T}A x,\qquad
       f^{\mathsf T}G f-J(x)=\|Gf-x\|_A^2.                       \tag{7}
\]
The lower bound is constructive: given polynomially many explicit entries of \(x\), \(J(x)\) is obtained from their own rows of (1) with no solve. If \(x\) is supported before clock \(T\), (3) gives, directly, a loss of at least \((T-1)^2/(2T)\) by testing its error against \(g\) in the \(A\) metric. For a stronger coordinate statement, minimize (6) over \(x_0\) at any fixed terminal value \(z\), obtaining \(\|z\|^2/(2T)+\mu\|Pz\|^2\). Hence
\[
       f^{\mathsf T}Gf-J(x)\ \ge\
                 \frac{\|(Gf)_T-x_T\|^2}{2T}.                  \tag{8}
\]

Now, for **every source circuit**, append one Hadamard on each of \(h\) fresh zero work wires, and keep the old flag. This explicit native and polynomial-overhead extension preserves \(p\) exactly. Each physical output coordinate of \(V e_b\) then has squared modulus at most \(2^{-h}\), regardless of \(p\) and of the work state. If \(x_T\) occupies at most \(s\) arbitrary coordinates, (2) and (8) imply
\[
       f^{\mathsf T}Gf-J(x)\ \ge\
             \frac{(T-1)^2}{2T}\,\bigl(1-s\,2^{-h}\bigr).       \tag{9}
\]
For example, to keep the one-sided loss below \(1/12\) requires
\(s\ge 2^h(1-T/[6(T-1)^2])\). This is exponential for a polynomial choice of \(h\) growing at least linearly in the source description length. The bound holds even with arbitrary, unsparsified upstream slices. It is about representing a *single actual source solve* by a coordinate-supported Ritz trial, not uniformly approximating the entire inverse. The same construction makes any coordinate-sparse approximation to \(-T\) times the root column of the cross block in (6) incur Euclidean error at least \(\sqrt{1-s2^{-h}}\).

There is no contradiction with compact tensor descriptions of the fresh \(|+\rangle\) factors, and no lower bound here for algorithms that cancel a known baseline without a certificate of form (7). Those are different access mechanisms. What (4) and (9) jointly rule out is a uniform strategy of reducing the conditioning with short clock range and then assuming cheap access from explicitly sparse boundary columns or trial states. Passing through the full matrix or merely storing its coefficient circuit is not a classical derandomization.

## 4. Magnitude-only preconditioning does not repair the range problem

Even allowing arbitrary clock width, a preconditioner constructed only from the support and entry magnitudes of (1) has no uniform conditioning gain. This uses two explicit signed presentations of **each** source computation, with the same \(p\): replace every link \(U_t\) by \(-U_t\). The two systems \(A_+,A_-\) are conjugate by clock signs \((-1)^t\), preserve (2)'s marked inverse diagonal, and have identical absolute entries. The sign-gate metadata is one bit per time; it changes only a global gate phase and does not alter row sparsity.

For a shared invertible \(S\), write \(R=S^{-\mathsf T}S^{-1}\); the condition of \(S^{\mathsf T}A_\pm S\) is the ratio of the extreme generalized Rayleigh quotients \(x^{\mathsf T}A_\pm x/(x^{\mathsf T} R x)\). Transport a scalar triangular time profile \(u_t=\min(t,T-t)\) along the original gates to get a history \(x\), and alternate its clock signs to obtain \(y\). The endpoint penalties vanish. In \(A_+\) their energies are \(E_{\rm slow}=\sum (u_t-u_{t-1})^2=O(T)\) and \(E_{\rm fast}=\sum (u_t+u_{t-1})^2=\Omega(T^3)\); in \(A_-\) they swap. For \(T\ge3\),
\[
 \kappa(S^{\mathsf T}A_+ S)
       \ge (E_{\rm fast}/E_{\rm slow})\,\frac{x^{\mathsf T}R x}{y^{\mathsf T}Ry},
 \quad
 \kappa(S^{\mathsf T}A_- S)
       \ge (E_{\rm fast}/E_{\rm slow})\,\frac{y^{\mathsf T}R y}{x^{\mathsf T}Rx}.
\]
At least one condition number is \(\Omega(T^2)\). This is not hardness of finding the clock sign gauge (which is easy here). It only excludes one common coefficient-independent preconditioner for both signed systems, even when the physical decision is the same.

## 5. Scope and reproduction

The key gap is a **uniform, non-coordinate-sparse access method for the long-range scalar response in (6)**. An arbitrary basis-change or compact symbolic formula for the entire block is not enough unless it comes with a classical evaluation algorithm on the marked source. These results do not rule out other graph constructions, augmented/coarse dimensions, non-congruence solvers, or direct scalar approximations that do not build a Ritz witness. No oracle separation is asserted.

[The dependency-free checker](./verify_clock_local_green_access.py) uses exact rationals. It independently solves representative marked matrices, checks endpoint Schur minimization and the actual correlation, verifies the approximate inverse polynomial's positivity, clock width and relative bounds, and checks both the variational missed-mass example and the sign-gauge pair. The uniform statements are analytic proofs, not extrapolations from these calculations.
