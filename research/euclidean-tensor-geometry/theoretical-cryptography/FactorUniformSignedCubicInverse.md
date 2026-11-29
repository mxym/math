# Positive inverse hardness on uniformly signed cubic adjacency matrices

Let \(H\) be the signed adjacency of a finite simple connected exactly cubic graph: zero diagonal and every nonzero off-diagonal entry \(+1\) or \(-1\). The graph is supplied by a classical polynomial-size neighbor-and-sign circuit on \(O(\log N)\)-bit vertex labels. Consider the positive matrix \(zI-H\), where \(z\) is a scalar, the same at every vertex, and a specified marked index and known rational comparison threshold for its inverse diagonal.

**Result.** There is a uniform deterministic reduction from bounded-error quantum circuit acceptance to a threshold comparison of that marked inverse diagonal, with a **constant additive gap**, a rational \(z\) near \(1+\sqrt2\), and
\[
   \|zI-H\|\le6,\qquad
   \|(zI-H)^{-1}\|\le C(\log N)^3
\]
for an absolute constant \(C\). In particular a sufficiently small fixed absolute error is enough. If the scalar shift is required to be the exact constant \(1+\sqrt2\), the same construction gives an inverse-polynomial additive gap with inverse norm \(O((\log N)^2)\). Both promise problems are PromiseBQP-complete under the corresponding spectral promises. Unlike [the bounded-weight cubic inverse result](FactorHighGirthBoundedInverse.md), all physical edge magnitudes here are exactly one, and there are no vertex-dependent diagonals. In exchange, the graphs here are **neither bipartite nor high global girth**: their caps contain triangles. A deterministic classical polynomial-time algorithm for the indicated promise case would imply \(\mathsf P=\mathsf{BQP}\) for total languages; that implication is not asserted to hold conversely for promise problems.

## 1. A uniformly weighted clock from real circuit acceptance

By [Shi](https://arxiv.org/abs/quant-ph/0205115) and [Aharonov](https://arxiv.org/abs/quant-ph/0301040), circuit acceptance over real Hadamard and Toffoli gates is a valid BQP-complete source. Let \(U\) be such a circuit with acceptance probability \(p\) under a specified computational output bit. Use an extra ancilla and the unitary
\[
 V=(H_a\otimes I)(I\otimes U^*)\,\mathrm{CZ}_{a,\mathrm{out}}\,
                           (I\otimes U)(H_a\otimes I).
\]
Its all-zero return amplitude is \(\mathcal A=1-p\), in \([0,1]\), with the usual \(1/3\) versus \(2/3\) promise. This calls \(U,U^*\) unconditionally; only \(Z_{\mathrm{out}}\) is controlled.

Rewrite every Toffoli as \(H\) on its target, a diagonal sign CCZ, and another \(H\). Absorb consecutive diagonal signs into neighboring Hadamard slots (ensure a Hadamard slot exists by padding). Thus \(V=U_T\cdots U_1\), with every \(U_t\) one Hadamard and possibly diagonal signs on either side. Each row and column of every \(U_t\) has exactly two nonzero entries of magnitude \(1/\sqrt2\), one at the same label and one at the flipped Hadamard bit. Pad the number of physical bits \(n\) to at least the original slot count and append \(H_jH_j\) on each bit. This preserves \(\mathcal A\), puts \(T=\Theta(n)\) (up to fixed minimum padding), and makes the resulting support connected.

For \(0\le t\le T\) and each work label \(x\in\{0,1\}^n\), give clock slot \(t\) two ports \(\ell_t(x),r_t(x)\). Connect them by a positive unit bond. From \(r_t(x)\) to \(\ell_{t+1}(y)\) use the two edges with signs \(\sqrt2\,(U_{t+1})_{yx}\). All ports are cubic except the degree-one extreme ports \(\ell_0(x),r_T(x)\). The support is connected: at every transition one can preserve a work label, and at a transition scheduled on a bit one can traverse an edge that flips it. Padding ensures every bit is scheduled.

The orthogonal clock gauge on both ports of slot \(t\) is \(V_t=U_t\cdots U_1\), \(V_0=I\). In this gauge the clock is the identity on the work register times a scalar alternating chain \(J\) of length \(2(T+1)\), with bonds \(1,\sqrt2,1,\sqrt2,\ldots,1\). Its interior row sum is \(z_0=1+\sqrt2\), and its two extreme nodes have row sum \(1\). For an inverse with identical diagonal changes on all ports of each extreme, the marked extreme two-by-two block after undoing the gauge is
\[
             G_{\rm mark}=
        \begin{pmatrix}d&f\mathcal A\\ f\mathcal A&d\end{pmatrix},
\tag{1}
\]
where \(d\) is the scalar chain's extreme inverse diagonal and \(f\) its endpoint-to-endpoint inverse. The marks before the final completion are \(a_0=\ell_0(0)\) and \(a_T=r_T(0)\).

## 2. Two finite cubic completion gadgets

All gadgets below use simple edges of signs \(\pm1\), and all their vertices are cubic except their stated degree-two attachment ports.

**One-port cap.** Start with \(K_{3,3}\) on left vertices \(0,1,2\) and right vertices \(3,4,5\). Subdivide \(03\) by vertex \(6\). Give edges \(25\) and \(63\) sign \(-1\) and all others sign \(+1\). At \(z=z_0\) the leading determinants of \(zI-H\) in order \(0,\ldots,6\) are
\[
 1+\sqrt2,\ 3+2\sqrt2,\ 7+5\sqrt2,\ 11+8\sqrt2,\
 8+6\sqrt2,\ 7+6\sqrt2,\ 9+7\sqrt2 .
\]
These follow by finite elimination and certify positive definiteness. The inverse at the port \(6\) is
\(c_B=(7+6\sqrt2)/(9+7\sqrt2)=(21-5\sqrt2)/17<1\).

Now add a new port \(u\) and triangle vertices \(s,t\), with \(us,ut\) positive and \(st\) negative. Add \(w\) joined to \(s,t\) with respective signs \(+1,-1\), and join \(w\) positively to \(6\) of the base gadget. Thus only \(u\) has degree two. The symmetric \(s,t\) mode has diagonal \(-1\), bond \(\sqrt2\) to \(u\), and no coupling to \(w\). Hence the one-port resolvent is exactly
\[
                  c(z)=\frac{1}{z-2/(z+1)}.
\tag{2}
\]
The antisymmetric \(s,t\) mode has diagonal \(+1\) and bond \(\sqrt2\) to \(w\). After eliminating the base at \(z_0\), its \(2\times2\) Schur matrix on that mode and \(w\) is positive: the product of its diagonal entries is \((z_0-1)(z_0-c_B)>2\). The \(u\) block is also positive at \(z_0\). This makes the entire cap strictly below \(z_0\) at its upper edge. In particular \(c(z_0)=(1+2\sqrt2)/7\), and
\(\ell_0=\sqrt2-2c(z_0)=(3\sqrt2-2)/7>0\), with \(1/\ell_0<3.2\).

**Two-port cable.** Take seven pairs of rail vertices in a line. Join corresponding rails in consecutive pairs positively, and add the bond within each pair with alternating signs \(-,+,-,+,-,+,-\). At each of the two ends add a vertex joined positively to both rails there. These terminal adapter vertices are the two degree-two ports; the other vertices are cubic. In the symmetric rail sector the unit path has alternating diagonal \(-,+,\ldots,-\) (entries \(\pm1\)); in the antisymmetric rail sector the signs of that diagonal are reversed and the adapters decouple. The path adjacency anticommutes with its alternating sign diagonal, so both rail blocks have norm at most \(\sqrt5<z_0\).

Eliminate the symmetric rails from \(zI-H_{\rm cable}\). At \(z_0\) their determinant is \(D=24+24\sqrt2\) and the one-end cofactor is \(D_1=7+12\sqrt2\), by the alternating continuant recurrence. The rail inverse diagonal and endpoint cross entry are respectively \(D_1/D\) and \(1/D\). The adapter Schur matrix has diagonal \(z_0-2D_1/D\) and off-diagonal \(-2/D\); both eigenvalues are positive. Consequently the whole cable is strictly below \(z_0\), and its two-port inverse is
\[
   \begin{pmatrix} a(z)&b(z)\\ b(z)&a(z)\end{pmatrix},\qquad
   a(z_0)=\frac{113+390\sqrt2}{1054},\quad
   b(z_0)=\frac{-11+18\sqrt2}{1054}.
\tag{3}
\]
Fix a sufficiently small absolute neighborhood around \(z_0\) that both types of gadget interior remain a fixed positive distance below \(z\), and throughout which
\[
 .54<c(z)<.56,\qquad .62<a(z)<.64,\qquad .01<b(z)<.02 .
\tag{4}
\]
These loose rational boundaries hold strictly at \(z_0\) and then by continuity. In particular \(a-c-b>0\), \(a-c+b<.12\), and both \(2c\) and \(a+c+b\) are \(<\sqrt2\).

## 3. Completing the graph and reading the inverse

For the conceptual baseline attach two copies of the one-port cap to every extreme port using positive unit-strength bridges. In the **actual** graph, at the marked two ports \(a_0,a_T\) attach only one cap each, and join their other available slots to the two ports of a **single** copy of the cable instead, again by positive bonds. Every vertex is now cubic, the support is connected and simple, and all actual bonds have magnitude one. Caps contain triangles; the proof makes no assertion of bipartiteness or global high girth. All gadgets have constant size.

At a shift in the fixed neighborhood, eliminate all internal cap and cable vertices. The baseline clock Schur complement has the uniform end diagonal correction \(2c(z)\). Its known compact scalar version is
\[
        S(z)= zI-J-2c(z)(E_0+E_{2T+1}),
\tag{5}
\]
where \(E_j\) projects onto site \(j\). One can view (5) as the Schur complement of a **compact fixed linear matrix** \(zI-Q_T\), where \(Q_T\) is the alternating path plus two caps at each endpoint. In the clock gauge the baseline is \(S(z)\) on each work coordinate. Cable substitution changes its Schur complement by subtracting the rank-two operator with matrix \(Z\) on \(a_0,a_T\),
\[
           Z=(a(z)-c(z))I+b(z)X
\]
with \(X\) exchanging the two endpoints. The inverse block after substitution is \((G_{\rm mark}^{-1}-Z)^{-1}\) whenever the baseline and perturbed Schur matrices are positive. This follows by block elimination at the other clock ports; the physical marked diagonal is exactly that of this block.

In the notation \(r_\pm=a-c\pm b\), \(y=f\mathcal A\), equations (1)–(3) give the reported inverse value
\[
           F(y)=\frac12\left\{
                  \frac{d+y}{1-r_+(d+y)}
                         +\frac{d-y}{1-r_-(d-y)}
                                      \right\}.
\tag{6}
\]
They use the **positive** cable transmission, not an absolute-value-squared observation. In the ranges used below \(0<r_-<r_+<.12\), \(0\le y\le f\), and \(d+f\le4.01\). Thus all denominators in (6) lie between \(1/2\) and \(1\). Their difference in the order minus minus plus is \(2bd+2(a-c)y\ge 2bd\). Differentiating (6) gives \(F'(y)\ge bd\). In particular \(d\) bounded below and \(b>.01\) give a positive absolute slope uniformly on the source's entire amplitude range. The use of \(1-p\), not a signed amplitude of arbitrary sign, is what permits this uncomplicated monotonic bound.

## 4. A fixed shift gives the inverse-polynomial gap

At \(z=z_0\), the compact baseline \(S(z_0)\) is the weighted path Laplacian with a pin \(\ell_0>0\) at each end. In the actual graph the two port corrections are still bounded above by \(\max(2c,a+c+b) I<\sqrt2 I\) on the complete endpoint subspace, by (4). The circuit gauge leaves the norm of that subspace invariant. Therefore the actual clock Schur matrix is bounded below by the weighted path Laplacian with a uniform positive constant pin at both ends. The path Poincaré bound from the first pin and successive differences makes its least eigenvalue \(\Omega((T+1)^{-2})\); indeed \(\sum_i\|x_i\|^2\le O((T+1)^2)(\|x_0\|^2+\sum_i\|x_{i+1}-x_i\|^2)\). Since all removed gadget matrices have a fixed gap and the bridge block has bounded norm, the full matrix has the same gap order as a lower bound by block triangular factorization.

Eliminating the interior of the scalar baseline path leaves endpoint matrix \(\ell_0 I+\kappa(I-X)\), where \(\kappa=(\sum_i w_i^{-1})^{-1}=\Theta(1/T)\) is its series conductance. This follows by minimizing the weighted squared differences at fixed endpoints. Therefore \(d+f=1/\ell_0\), \(d-f=1/(\ell_0+2\kappa)\), and \(f=\Theta(1/T)\). Apply (6) and its slope at threshold \(y=f/2\), using \(\mathcal A\le1/3\) on yes instances and \(\mathcal A\ge2/3\) on no instances. This is the first promise gap with the fixed scalar shift.

## 5. A succinctly calculable scalar shift yields a constant gap

Let \(\rho_T\) be the largest eigenvalue of the compact \(Q_T\) above. It is strictly below \(z_0\) by the positivity of the baseline in Section 4, and is at least \(z_0-O(T^{-2})\): the core path alone has a Rayleigh test with a slowly varying discrete sine vanishing at both endpoints, of energy \(O(T^{-2})\) in \(z_0I-J\), and is a principal submatrix. For sufficiently large \(T\), this top is strictly above the entire constant cap blocks. Eliminating those blocks leaves the irreducible path eigen-equation with strictly positive off-diagonals and a uniform endpoint correction \(\tau(\rho)=2c(\rho)\). Since its top is \(\rho_T\), the Perron vector on the core is strictly positive and even under path reflection; the kernel dimension is one. The unique cap extensions preserve reflection and have norms bounded by a constant times the corresponding core endpoint values.

Let \(g_+(z)=d(z)+f(z)\) and \(g_-(z)=d(z)-f(z)\), the compact resolvent at the normalized even and odd combinations of the endpoints. At \(z_0\), \(g_+(z_0)=1/\ell_0<3.2\). It increases strictly to infinity as \(z\) decreases towards \(\rho_T\), since the even combination has nonzero weight in the top eigenvector. Choose \(z_T\in(\rho_T,z_0)\) uniquely by \(g_+(z_T)=4\). This does **not** require simulating the unknown circuit, and none of the defining scalar data depends on \(\mathcal A\).

We first verify that the odd Green function at \(z_T\) stays close to its ordinary endpoint scale. Cut the alternating scalar path across the central bond \(w_c\) and fold by reflection. On one half, in the even sector at \(z_0\), the terminal \(+w_c\) recovers the missing row sum at the cut, giving the weighted half-path Laplacian with pin \(\ell_0\) at the original outer endpoint. The odd half differs by adding a pin \(2w_c\) at the cut. At any nearby shift the change in these compact Schur matrices is the **same** subtraction \(\Delta I\) with \(\Delta=z_0-z\), plus the outer endpoint pin change \(\ell(z)-\ell_0=O(\Delta)\) from (2). Delete the outer endpoint, leaving \(s=T\) sites. At \(z_0\) call the resulting even matrix \(A_{\rm DN}\), with left Dirichlet and right free boundary. The odd \(A_{\rm DD}=A_{\rm DN}+2w_c E_s\) has an added right pin. Since every conductance is in \([1,\sqrt2]\), their least eigenvalues are at most \(\sqrt2\) times the unweighted Dirichlet–Neumann value and at least the unweighted Dirichlet–Dirichlet value, respectively. The corresponding explicit eigenvalues are \(2-2\cos(\pi/(2s+1))\) and \(2-2\cos(\pi/(s+1))\), so for large \(s\) the first upper bound is less than half of the second lower bound.

At \(z=z_T\), the even Schur block is positive and therefore \(\Delta<\lambda_{\min}(A_{\rm DN})\). In particular \(\Delta=O(T^{-2})\) and \(\Delta<\lambda_{\min}(A_{\rm DD})/2\). The increase of the first diagonal inverse of \(A_{\rm DD}-\Delta I\) over \(A_{\rm DD}\) is nonnegative and bounded by
\[
       2\Delta\,\|A_{\rm DD}^{-1}e_1\|^2=O(1/T).
\]
For this inequality use the resolvent identity and the common eigenbasis of \(A_{\rm DD}\) and \(A_{\rm DD}-\Delta I\); the maximum principle, or direct voltage calculation, bounds every coordinate of \(A_{\rm DD}^{-1}e_1\) by \(1/w_0\le1\), since unit current at the first vertex has the left Dirichlet edge available and potential decreases along the path to the right boundary. The outer endpoint Schur denominator of the odd path thus changes by \(O(1/T)\) from its value at \(z_0\). At \(z_0\) that denominator is at least \(\ell_0\). This proves \(g_-(z_T)\le 1/\ell_0+O(1/T)<3.3\) for large \(T\), so \(f(z_T)=(4-g_-(z_T))/2\ge1/3\).

For a spectral promise, the normalized top eigenvector of \(Q_T\) has outer endpoint squared mass at least \(\Omega(T^{-3})\). To see this, write \(x_i>0\) for its path coordinates and \(j_i=w_i(x_{i+1}-x_i)\) for discrete flux. Interior row sums are \(z_0\), so \(j_i=j_{i-1}-(z_0-\rho_T)x_i\), a nonincreasing sequence. Its initial \(j_0=(\rho_T-\tau(\rho_T)-w_0)x_0\) is bounded above by a constant times \(x_0\). Since \(w_i\ge1\), all path coordinates are at most \(O(T)x_0\) and their squared sum is at most \(O(T^3)x_0^2\). The cap extensions have bounded relative norms. Normalization gives the claim. Its even endpoint mass is twice that at one endpoint, so the pole in \(g_+\) and the choice \(g_+(z_T)=4\) imply
\[
                          z_T-\rho_T\ge c_1/T^3 .
\tag{7}
\]

At this shift the baseline Schur gap is at least the full compact gap, by minimizing the quadratic form over cap coordinates. With the work gauge the same lower bound holds for the baseline clock matrix. The actual rank-two substitution is also safe: \(\|Z\|<.12\), and by (1) the norm of the baseline inverse compressed to the two modified sites is at most \(d+f=4\). Thus subtracting \(Z\) changes the positive form by at most \(.48\) times it, as seen by conjugating by its inverse square root. The actual clock Schur gap is \(\Omega(T^{-3})\), and so is that of the complete graph up to a fixed factor by the constant-gap gadget block and bounded bridge norm.

If the scalar must be rational, compute a dyadic upper approximation to \(z_T\) within \(T^{-10}\). The value \(z_T\) is the top eigenvalue of the compact **even** matrix (with caps) plus \(\frac14 E_{\mathrm{out}}\), by the rank-one determinant identity for \(g_+(z_T)=4\). This is a matrix of order \(O(T)\) over \(\mathbb Q(\sqrt2)\), with polynomial-size coefficients. Exact inertia tests or polynomial root isolation can locate its top to the stated precision in polynomial bit time. The inverse derivative from (7) is \(O(T^6)\) throughout \([z_T,z_0]\); as \(g_+(z_T)-g_+(z_0)\) is a positive constant, the distance \(z_0-z_T\) is at least a constant times \(T^{-6}\). Hence for all sufficiently large padded inputs the dyadic is still below \(z_0\), and \(g_+\) is within \(.01\) of four while \(g_-\) stays below \(3.3\). All gap and perturbation bounds persist at this rational \(z\), by (7) and the same rank-two estimate. This also keeps \(f\ge1/3\), \(d\ge1.99\), and the conditions checked for (6). With \(F'(y)\ge bd>1/100\), a threshold \(F(f/2)\) has an absolute separation of at least \(1/1800\) from the two promised cases, before any small rounding of the threshold. The threshold can be computed from the compact path and finite gadgets, using ordinary polynomial-length exact field arithmetic or accurate interval arithmetic, and returned as a rational. For example an inverse estimate accurate to \(10^{-4}\), with a comparably smaller threshold rounding error, suffices.

## 6. Uniformity, membership, and distinction from previous restrictions

All row operations in the **graph construction** just address a clock slot, a work bit string, or a constant-size cap/cable index, and implement the local gate sign by the explicit source circuit. They do not evaluate acceptance or any large matrix function. Size is \(\Theta((T+1)2^n)\), so \(\log N=\Theta(n+\log T)=\Theta(T)\) after padding. Simplicity and cubic degree hold for every graph in the reduction, and \(\|zI-H\|\le |z|+3<6\). The spectral promises in the theorem follow from the displayed Schur bounds. The resolvent values \(\rho_T,d,f\) used only for selecting shift and threshold always refer to the **compact scalar** clock, not the exponentially large circuit graph.

For quantum membership, a classical row circuit of fixed sparsity gives the usual sparse Hamiltonian simulation input (or sparse block encoding), without an external oracle. Simulate the bounded-norm shifted Hermitian matrix and use phase estimation on the marked basis state. The inverse diagonal is the expectation of \(1/x\) over that state's spectral measure. With the promised inverse-polynomial lower bound on \(x\), a polynomial-precision eigenvalue estimate and polynomially many repetitions suffice, by the Lipschitz bound for \(1/x\) on the positive promised interval and its polynomial magnitude. This applies at either precision in the theorem.

The general inverse-diagonal completeness result is [Cifuentes–Wang–Silva–Berta–Aolita, Theorem 36](https://arxiv.org/html/2410.13937v2). Our earlier [weighted high-girth construction](FactorHighGirthBoundedInverse.md) could not use this uniform scalar diagonal or eliminate variable edge magnitudes. Here the graph uses an equal-magnitude sign-only gate clock, a cancellative one-port cap, a weak but fixed two-port cable and an even-sector threshold tuning of the compact clock. These give the uniform signed cubic model, not the older theorem's global girth or bipartiteness. No relation such as \(\mathsf P\ne\mathsf{BQP}\), a lower bound against all classical algorithms, or hardness for unsigned edges is claimed.


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_uniform_signed_cubic_inverse.py
~~~

The standard-library checker verifies the leading cap minors and cable constants exactly in \(\mathbb Q(\sqrt2)\). It builds six physical signed cubic circuit graphs with 908 total vertices and independently eliminates their matrices to confirm the readout identity. It also uses rational scaled continuants to verify five compact shift calibrations and three constant-gap readout examples. The general PromiseBQP reduction and conditioning bounds follow from the analytic estimates above, not from these examples.
