# The top Smith layer of power maps on group-scheme jets

Let \(G/\mathbb Z_p\) be a smooth affine group scheme of finite type and positive relative dimension \(d\). The group need not be commutative. Let \(A\) be its coordinate algebra and \(I\) the ideal of the identity section. For \(D\ge1\), let \(L_D=I/I^{D+1}\), the augmentation module of the order-\(D\) neighborhood of the identity. Smoothness gives \(\operatorname{gr}_I A\simeq\operatorname{Sym}_{\mathbb Z_p}(I/I^2)\) and \(L_D\) is finite free. The map \(P_N:g\mapsto g^N\), for \(N\) a positive integer, induces a linear map \(P_N^*:L_D\to L_D\). On \(I^j/I^{j+1}\) it acts by \(N^j\), so its Smith valuations are finite.

Write \(e=v_p(N)>0\) and \(\mathfrak g=\operatorname{Lie}(G_{\mathbb F_p})\), with its restricted \(p\)-operation. For a basis \(Y_1,\ldots,Y_d\) of \(\mathfrak g\), let
\[
\xi=\sum_i X_iY_i\in\mathfrak g\otimes_{\mathbb F_p}\mathbb F_p(X_1,\ldots,X_d),\qquad
h=\inf\{j\ge1:\xi^{[p^j]}=0\},
\]
with \(h=\infty\) if that set is empty. This condition on the generic Lie element is independent of the basis.

**Theorem.** The largest Smith valuation of \(P_N^*\) is at most \(M=eD+v_p(D!)\). It equals \(M\) precisely when \(D<p^h\), with \(p^\infty=\infty\). The multiplicity at \(M\) (zero if the bound is strict) is the dimension of the span of the coefficients of the degree-\(D\) polynomial
\[
\left(\sum_i X_iY_i\right)^D\in
\mathbb F_p[X_1,\ldots,X_d]\otimes u(\mathfrak g),
\]
where \(u(\mathfrak g)\) is the restricted enveloping algebra. If \(v_p(N)=0\), all Smith valuations are zero.

## 1. Denominators of the inverse

In the convolution algebra of linear endomorphisms of \(A\), write \(\epsilon:A\to\mathbb Z_p\) for the counit, \(\eta:\mathbb Z_p\to A\) for the unit, and \(J=\mathrm{id}-\eta\epsilon\). The pullback \(P_n^*\) equals \(\mathrm{id}^{*n}\), so on \(L_D\),
\[
P_n^*=\sum_{k=0}^D\binom nk J^{*k}.
\]
This is the standard [Adams-operator binomial formula](https://doi.org/10.2140/ant.2015.9.547). Every summand is well defined here: \(J^{*k}\) maps \(A\) to \(I^k\), since its formula is a product of \(k\) factors from \(I\). It also preserves the \(I\)-adic powers, for example because it is an integer finite difference of the maps \(P_j^*\), which preserve those powers. The \(k=0\) summand is zero on \(L_D\).

Over \(\mathbb Q_p\), replace \(n\) by a variable \(z\) in the displayed polynomial, giving \(B_z\). Since \(P_m\circ P_n=P_{mn}\) for nonnegative integers \(m,n\), polynomial identity gives \(B_zB_w=B_{zw}\). Thus \(B_{1/N}\) is the inverse of \(P_N^*\). For \(e>0\) each \(1/N-i\), \(i\ge0\) an integer, has valuation \(-e\). Consequently
\[
v_p\!\binom{1/N}{k}=-ek-v_p(k!),
\]
strictly decreasing with \(k\). Multiplying the inverse by \(p^M\) makes it integral and its reduction modulo \(p\) is a nonzero scalar times \(J^{*D}\) on the reduced jet. If the Smith valuations are \(m_i\), the scaled inverse has valuations \(M-m_i\); its rank modulo \(p\) counts precisely the \(m_i=M\).

## 2. The last term as a Lie-algebra power

Let \(\bar I\) be the augmentation ideal in \(\bar A=A/pA\), and choose cotangent coordinates \(X_i\) modulo \(\bar I^2\) dual to \(Y_i\). The first layer of \(J\) is the linear map \(f\mapsto \sum_i X_iY_i(f)\), with \(Y_i\) viewed as distributions at the identity. In the \(D\)-fold convolution product, replacing any of these linear outputs by a term of order at least two has order at least \(D+1\). Hence the entire reduction of \(J^{*D}\) on the order-\(D\) jet is given by the distribution-valued polynomial \(\xi^D\): it sends \(f\) to \(\xi^D(f)\in \bar I^D/\bar I^{D+1}\). The standard identification of the distributions of the first Frobenius kernel with \(u(\mathfrak g)\) embeds this restricted enveloping algebra in the distribution algebra of \(G_{\mathbb F_p}\) ([Jantzen, I.9.6](https://doi.org/10.1090/surv/107)). The coefficient distributions of \(\xi^D\) annihilate constants and \(\bar I^{D+1}\), so their span has the same dimension after restriction to the reduced augmentation jet.

It remains to identify when the generic algebra power is nonzero. If \(h=\infty\), a zero power would force all sufficiently high \(p\)-powers to be zero. If \(h<\infty\), put \(Z_j=\xi^{[p^j]}\) for \(0\le j<h\), over the rational function field. These elements commute, since they are associative powers of \(\xi\) in the restricted enveloping algebra. They are linearly independent: in a relation, apply the iterated restricted power that takes the lowest index with nonzero coefficient to \(h-1\). Every higher index vanishes and the remaining coefficient is a nonzero \(p\)-power. For \(D=\sum_j D_jp^j<p^h\) with \(0\le D_j<p\), the product \(\prod_j Z_j^{D_j}\) is a nonzero restricted PBW monomial in a basis extending the family. It equals \(\xi^D\). For \(D\ge p^h\), it is already known that \(\xi^{p^h}=0\). This proves the valuation and multiplicity assertions.

For example, the additive group has \(h=1\); the multiplicative group has \(h=\infty\). For the unitriangular \(n\times n\) group, \(n\ge2\), the restricted powers of the strictly upper-triangular generic Lie matrix are its ordinary matrix \(p\)-powers. They vanish exactly when \(p^j\ge n\), so \(h=\lceil\log_p n\rceil\). This uses matrix powers to find \(h\); the intermediate powers in the PBW argument are in the distribution algebra.

## 3. Exact multiplicity for a split torus times an additive group

For a split torus of dimension \(t\ge1\), put \(m=s_p(D)=\sum_jD_j\). The multiplicity at \(M\) is
\[
\#\left\{b\in\{0,\ldots,p-1\}^{t}\setminus\{0\}:
             \ \sum_i b_i\le m,\quad \sum_i b_i\equiv m\bmod (p-1)\right\}. \tag{*}
\]
Indeed the commuting restricted generators satisfy \(Y_i^p=Y_i\). In \((\sum X_iY_i)^D\), the surviving multinomial coefficients modulo \(p\) are exactly the allocations of each digit \(D_j\) without carrying. Column sums of the digit allocations range over all nonnegative \(t\)-tuples with sum \(m\), since one can distribute \(m\) labeled units with the prescribed row and column sums. For each generator, a positive exponent reduces to the unique number in \(\{1,\ldots,p-1\}\) in its congruence class modulo \(p-1\), while zero remains zero. This gives the conditions in (*), which conversely allow the remaining multiple of \(p-1\) to be allocated to any positive column. Distinct reduced monomials are independent by restricted PBW.

For \(\mathbb G_m^t\times\mathbb G_a^a\) with \(t+a>0\), sum (*) over the possible additive exponents \(u\in\{0,\ldots,p-1\}^a\) with \(\sum_i u_i\le D_0\), replacing \(m\) by \(m-\sum_i u_i\). If this remainder is zero, take just the zero torus exponent; if \(t=0\) and the remainder is positive, there is no contribution. The reason is that each additive generator satisfies \(Y_i^p=0\), so it can receive digits only in the lowest position, after which the same torus argument applies.

The relation of power maps on the multiplicative formal group to the usual Adams operations is classical; see [Adams and Atiyah](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/adamatiy.pdf) for the integral denominator setting and [Clarke's account of p-adic operations](https://www.numdam.org/article/GAU_1986-1987__14__A7_0.pdf) for the multiplicative coordinate. The claim here is the explicit top Smith layer and its equality condition, not a classification of the entire Smith form.
