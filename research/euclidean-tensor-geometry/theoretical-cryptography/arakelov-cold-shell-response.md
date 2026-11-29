# The cold Arakelov maximum and its first unbalanced trace shell

A degree-zero Arakelov theta function always has a unique maximizer at sufficiently low temperature, for every fixed number field. It lies in the principal component, but need not be the trivial class. A first unbalanced archimedean moment of a lattice shell determines its displacement and the leading change in the maximum. In the totally real and CM cases a finite, exact trace-form check decides whether the eventual maximum is precisely trivial.

## 1. Statement

Let \(F\) be any fixed number field of degree \(d\). Index its archimedean places by \(i\), write \(m_i=1\) at real places and \(2\) at complex places, and use weights \(\omega_i=m_i/d\). Define \(\langle u,v\rangle_\omega=\sum_i\omega_i u_i v_i\), \(\mathcal H=\{h:\langle h,\mathbf1\rangle_\omega=0\}\), and let \(P\) be the orthogonal projection onto \(\mathcal H\). In a neighborhood of the trivial degree-zero Arakelov class use the principal-ideal coordinate \(h\in\mathcal H\), normalized so that the squared energy of \(x\in\mathcal O_F\) is
$$
a_x(h)=\sum_i\omega_i e^{h_i}|\sigma_i x|^2 .
$$
Here the theta is \(\Theta_t(h)=\sum_{x\in\mathcal O_F} e^{-t a_x(h)}\). The traditional Arakelov theta uses \(t=\pi d\) with this normalization. More generally represent a degree-zero class by a fractional ideal \(I\) and positive weights \(\alpha_i\) satisfying \(\prod_i\alpha_i^{m_i}=N(I)^{-2}\), and put \(a_{I,\alpha}(x)=\sum_i\omega_i\alpha_i|\sigma_i x|^2\) for its theta. Multiplication by a field element gives the usual equivalent coordinates, without altering any energy.

For an unweighted shell \(a_x(0)=s>0\), let
$$
B_s=\sum_{\substack{x\in\mathcal O_F\\a_x(0)=s}}
              P\big((|\sigma_i x|^2)_i\big)\in\mathcal H .
$$
Let \(w=|\mu(F)|\) be the number of roots of unity.

**Theorem.** There is a field-dependent \(t_0<\infty\) such that for \(t\ge t_0\) there is a unique global maximizer, in the principal component. If all \(B_s=0\), the maximizer is the trivial class for every \(t\ge t_0\). Otherwise, let \(s_*\) be the first shell with \(B_{s_*}\ne0\). Then \(s_*>1\), and the unique maximizer has the following asymptotics in the principal coordinate:
$$
\begin{split}
h_t&=-\frac{B_{s_*}}{w}\,e^{-t(s_*-1)}
                  +o_F(e^{-t(s_*-1)}),\\
\Theta_t(h_t)-\Theta_t(0)
  &=\frac{t}{2w}\|B_{s_*}\|_\omega^2
                e^{-t(2s_*-1)}(1+o_F(1)).
\end{split}
\tag{1}
$$
The second formula also holds with \(\log\Theta_t\) in place of \(\Theta_t\). In particular, trivial maximality along an unbounded sequence of \(t\)'s is already equivalent to balance of every shell, and to eventual trivial maximality. No hypothesis on Galois or on the signature is needed. No assertion about the value \(t=\pi d\) for an arbitrary field is implied by this asymptotic theorem.

If \(F\) is totally real or CM, put \(x^\#=x\) in the totally real case and \(x^\#=\bar x\) in the CM case. Let \(G\) be the Euclidean Gram matrix of any integral basis in the canonical embedding, as in §3, and choose any \(N\) with \(N(2G)^{-1}\) even integral. For example \(N=4|\Delta_F|\) suffices. Set
$$
M=\left\lfloor\frac{d+2}{12}\,N\prod_{p\mid N}(1+1/p)\right\rfloor .
\tag{2}
$$
Then eventual trivial maximality is equivalent to each of the exact tests
$$
\sum_{\operatorname{Tr}_{F/\mathbb Q}(xx^\#)=j} xx^\#\ \in\ \mathbb Q
                     \qquad (1\le j\le M).
\tag{3}
$$
When a test fails, the first failed \(j\) gives \(s_*=j/d\) and its embeddings give \(B_{s_*}\). This is a finite certificate, not a claim of polynomial-time complexity in the field discriminant.

## 2. Unique cold maximizer and moment response

Write \(\lambda^2(D)\) for the least nonzero energy in the class. If \(x\in I\setminus\{0\}\), then \(J=(x)I^{-1}\) is an integral ideal and hence \(|N_{F/\mathbb Q}(x)|/N(I)=N(J)\) is a positive integer. Weighted AM–GM gives
$$
a_{I,\alpha}(x)\ge (N(J))^{2/d}\ge1 .
\tag{4}
$$
Equality is possible exactly when \(J=\mathcal O_F\) and \(\alpha_i|\sigma_i x|^2=1\) for every \(i\), which means the Arakelov class is trivial. At the trivial class, equality holds precisely for the roots of unity: equality in (4) requires an algebraic integer which is a unit and has all conjugate absolute values one, and Kronecker's theorem applies.

The degree-zero class group is a finite union of compact unit tori. On each component one may use finitely many compact archimedean coordinate patches with fixed fractional ideals. There the energies are uniformly comparable to a fixed positive definite Euclidean form, which gives uniform convergence of each theta and continuity of the first nonzero energy (on a compact patch only finitely many vectors can compete under any fixed upper bound). The same domination gives continuity globally. Away from any fixed open neighborhood of the trivial class, compactness and (4) give \(\lambda^2(D)\ge1+\eta\) for some \(\eta>0\). Uniformly on that complement, for \(t\ge1\),
$$
\Theta_t(D)-1\le e^{-(t-1)(1+\eta)}(\Theta_1(D)-1)
                =O_F(e^{-t(1+\eta)}).
$$
At the trivial class \(\Theta_t(0)\ge1+w e^{-t}\). Thus every global maximum is in any sufficiently small principal neighborhood for large \(t\).

In such a fixed principal neighborhood, nonroot energies are uniformly bounded below by \(1+2\delta\) for some \(\delta>0\): at the origin there is a positive spectral gap, and shrinking the neighborhood changes all energies by at most a fixed common multiplicative factor. On a compact subpatch, nonroot terms (and their first two derivatives, respectively) are \(O_F(e^{-t(1+\delta)})\), \(O_F(t e^{-t(1+\delta)})\), and \(O_F(t^2e^{-t(1+\delta)})\). This follows by absorbing fixed linear or quadratic energy factors and a fixed part of the exponential in a uniformly summable Gaussian. The root part is just \(w e^{-t A(h)}\), where \(A(h)=\sum_i\omega_i e^{h_i}=1+\|h\|_\omega^2/2+O_F(\|h\|_\omega^3)\) on \(\mathcal H\). Comparison of a maximum with the value \(1+w e^{-t}\) gives
$$
1-e^{-t(A(h_t)-1)}=O_F(e^{-t\delta}),\qquad
\|h_t\|_\omega=O_F(t^{-1/2}e^{-t\delta/2}).
\tag{5}
$$
Indeed the first left side is nonnegative, and its smallness gives \(t(A(h_t)-1)=O_F(e^{-t\delta})\).

On a ball of the stated radius containing every maximum, the Hessian of the root part, as an operator on \(\mathcal H\), is \(-w t e^{-t}(I+o_F(1))\) uniformly. To see this, its first component from differentiating the exponential twice is \(w t^2 e^{-tA(h)}\,\nabla A(h)\otimes\nabla A(h)\), which is negligible relative to \(t e^{-t}\) by (5); its other component uses \(\nabla^2 A(h)=I+O_F(\|h\|_\omega)\) and \(t(A(h)-1)=o_F(1)\). The nonroot Hessian just estimated is also negligible. Strict concavity on this small convex ball establishes uniqueness. If \(\mathcal H=0\), the ball is the single trivial point and uniqueness has already been proved by localization.

Differentiating at \(h=0\) gives \(-t\sum_s B_s e^{-ts}\); the root shell is balanced. If all projected sums vanish, the origin is stationary and is the unique cold maximum. If \(s_*\) exists, discreteness of the shell energies and the same Gaussian tail bound after the first nonzero shell give
$$
\nabla\Theta_t(0)=-t e^{-ts_*}(B_{s_*}+o_F(1)).
$$
Use the integral Hessian from the origin to \(h_t\), with uniform estimate above, in \(\nabla\Theta_t(h_t)=0\). This gives the first formula in (1). Taylor integration gives
\(\Theta_t(h_t)-\Theta_t(0)=\langle\nabla\Theta_t(0),h_t\rangle_\omega
 -w t e^{-t}\|h_t\|_\omega^2(1+o_F(1))/2\), hence the second. Since both theta values tend to one, taking logarithms changes this positive difference by a factor tending to one. An unbalanced first shell forces the maximizer off the origin for every sufficiently large \(t\), proving the equivalences.

## 3. A finite arithmetic criterion in integral signature

For a totally real or CM field the standard real Euclidean canonical embedding \(\Phi\), with a factor \(\sqrt2\) on each of the two real coordinates of a complex place, has
$$
\langle\Phi(x),\Phi(y)\rangle=\operatorname{Tr}_{F/\mathbb Q}(x y^\#).
$$
For the basis Gram \(G\) this implies integrality and \(\det G=|\Delta_F|\); complex conjugation in the CM case changes the trace Gram by an integral invertible basis operation. Put \(\Lambda=\sqrt2\,\Phi(\mathcal O_F)\); it is even integral with Gram \(2G\), and \(4|\Delta_F|(2G)^{-1}\) is even integral by the adjugate identity. For \(h\in\mathcal H\), the homogeneous polynomial
$$
Q_h(v)=\frac1{2d}\sum_{\text{real canonical coordinates }a} h_{i(a)}v_a^2
$$
is harmonic: the sum of its diagonal weights is zero. On \(v=\sqrt2\,\Phi(x)\), its value is \(\langle h,(|\sigma_i x|^2)_i\rangle_\omega\). Consequently the order at infinity of the weighted theta
$$
F_h(\tau)=\sum_{v\in\Lambda} Q_h(v)e^{\pi i\tau\|v\|^2}
$$
is the index of the first nonzero corresponding projected shell sum, with integer index \(j=\operatorname{Tr}(xx^\#)\).

To avoid half-integral weights even when \(d\) is odd, work with the even lattice \(\Lambda\oplus\Lambda\) and the polynomial \(Q_h\) on its first factor only. This is still harmonic of degree two, and has the same level (or the same permissible level multiple \(N\)). Its weighted theta is \(F_h(\tau)\Theta_\Lambda(\tau)\), with the latter unweighted factor of constant term one. By the classical harmonic-theta transformation law in even rank this is a holomorphic modular form of integral weight \(d+2\) on \(\Gamma_0(N)\) with finite-order character. If it is nonzero, its order at infinity is at most the weight times the group index divided by twelve. For example take the product of its weight-\((d+2)\) slash transforms over the cosets of \(\Gamma_0(N)\) in \(\mathrm{SL}_2(\mathbb Z)\), kill the resulting finite-order character by a positive power, and apply the full-group valence bound. All cusp orders of the factors are nonnegative and the identity factor contributes the stated original order. Thus if its coefficients through \(M\) vanish, \(F_h\) vanishes identically.

For a trace shell the vector \((\sum_x|\sigma_i x|^2)_i\) is the list of archimedean values of \(\sum_x xx^\#\). Its projection is zero if and only if these values are all equal. In these signatures the value is real at every embedding, including both members of each complex pair in the CM case. An element whose values at all embeddings agree is rational, by separability. Thus (3) is exactly the finite list cutting out all the harmonic theta series just described, and their vanishing is equivalent to balance of every shell. This proves the finite criterion. In particular Galois fields amongst these signatures have balanced shells by their transitive action on the places of the same type; here all places have the same type.

## 4. A totally real non-Galois cubic with an explicit displacement

Let \(F=\mathbb Q(\alpha)\), where \(\alpha^3-\alpha^2-3\alpha+1=0\). The polynomial has no rational root, and its three roots lie respectively in \((-2,-1)\), \((0,1)\), \((2,3)\). Its discriminant is \(148\), nonsquare, so the real cubic is not Galois. An integral basis is \(1,\alpha,\alpha^2-2\). Indeed any index prime for \(\mathbb Z[\alpha]\subseteq\mathcal O_F\) must be 2 by the discriminant. The polynomial of \(\beta=\alpha-1\) is \(X^3+2X^2-2X-2\), Eisenstein at 2. The 2-adic valuation extends with normalized values \(v(2)=3,v(\beta)=1\); in a sum \(\sum_{i=0}^2 a_i\beta^i\) the valuations of nonzero terms are distinct modulo 3. An element with a denominator 2 and a numerator not all even has a negative minimal valuation and so is not integral. This excludes index 2.

The trace Gram in the displayed integral basis is
$$
G=\begin{pmatrix}3&1&1\\1&7&5\\1&5&11\end{pmatrix},\qquad
\det G=148,\qquad
(G^{-1})_{ii}\in\{52/148,32/148,20/148\}
$$
in that order. For trace energy at most seven, \(|a_i|^2\le7(G^{-1})_{ii}\) by Cauchy–Schwarz in this Gram metric, so the first two coefficients of an integer vector are in \(\{-1,0,1\}\), and the last is zero. Enumeration gives the nonzero shells \(3\) with \(\pm1\) and \(7\) with \(\pm\alpha\), and no others through seven. Thus \(s_*=7/3\) because \(\alpha^2\notin\mathbb Q\). The Newton trace \(\operatorname{Tr}(\alpha^4)=27\) gives \(\|B_{s_*}\|_\omega^2=128/9\), and \(w=2\). The example therefore has
$$
(h_t)_i=-(\sigma_i(\alpha)^2-7/3)e^{-4t/3}+o_F(e^{-4t/3}),
\qquad
\Theta_t(h_t)-\Theta_t(0)\sim (32/9)t e^{-11t/3}.
$$

## Attribution and replay

* [van der Geer and Schoof, *Effectivity of Arakelov divisors and the theta divisor of a number field*](https://arxiv.org/abs/math/9802121) supplies the Arakelov degree-zero framework, traditional normalization and conjecture. The cold uniqueness and displacement statements above do not extend their fixed-parameter conjecture to a new field.
* [Francini, *The size function \(h^0\) for a pure cubic field*](https://www.impan.pl/shop/en/publication/transaction/download/product/82904), §2, already shows a nontrivial maximizer for a mixed-signature pure cubic at the traditional value; nontriviality outside a Galois hypothesis is not claimed as a new phenomenon. The result here is the all-signature cold criterion plus exact leading response, with a totally real example.
* The weighted-theta modularity of harmonic polynomials on an even lattice and the ordinary valence bound are classical; see the [harmonic-shell formulation, §3.1](https://arxiv.org/html/2308.14309v1#S3.SS1) and the [valence discussion of maximal cusp order](https://users.wfu.edu/rouseja/cv/sturmfinal.pdf). We use an even-rank doubled lattice so that no half-integral multiplier is needed.
* Compare the [uniform norm-profile theorem](arakelov-norm-profile-maximum.md): it gives an explicit \(t\ge3d\) range under its totally real/CM degree assumptions, not an all-signature cold criterion or a displacement formula. The proof here does not depend on that note.

Run the accompanying `python3 verify_arakelov_cold_shell_response.py` for the exact cubic arithmetic. It is only a finite example check; the general analysis does not use numerical shell or optimizer tests.
