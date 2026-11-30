# Orthogonality and the exact dyadic index of relative cyclotomic trace coordinates

Consider one **given forward** isotropic Gaussian in the canonical space of a cyclotomic field. Several relative traces of this same draw need not give independent Gaussians, even if every trace has the advertised one-dimensional marginal. There is an exact arithmetic classification of when a complete system of orthogonal relative trace coordinates can also be a basis modulo a prescribed finite set of arithmetic primes. In the only obstructed case we compute the minimum local index exactly.

## 1. Statement

Let \(f\mid M\), \(F=\mathbb Q(\zeta_f)\subset K=\mathbb Q(\zeta_M)\), \(d=[K:F]\), \(R=\mathcal O_F\) and \(T=\mathcal O_K\); conductors \(1,2\) are allowed and define \(\mathbb Q\). Complex conjugation is denoted with a bar, including the identity if the field is \(\mathbb Q\). Put
\[
 h(u,v)=\operatorname{Tr}_{K/F}(\bar u v).
\]
Take any relative \(R\)-basis of \(T\); one will be exhibited below. An integral orthogonal frame is an \(F\)-basis \(u_1,\ldots,u_d\) with \(u_i\in T\), \(h(u_i,u_j)=0\) for \(i\ne j\). If \(U\) is its square matrix in the relative basis, its local index exponent at \(\mathfrak p\) is \(v_{\mathfrak p}(\det U)\), normalized to have value \(1\) on a local uniformizer. It is a basis modulo \(\mathfrak p\) exactly when this exponent vanishes. This exponent does not depend on the choice of the starting integral basis.

Say an odd prime is **new** if it divides \(M\) but not \(f\). The least local index exponents of an integral orthogonal frame are:
\[
\begin{array}{c|c}
\text{condition}& \min v_{\mathfrak p}(\det U)\\
\hline
\mathfrak p\nmid 2\text{, or there is no new odd prime, or }f\text{ has an odd prime factor}&0\\
\mathfrak p\mid 2,\ f\in\{1,2\},\ \text{and there is a new odd prime}&d/2\\
\mathfrak p\mid 2,\ f=2^c,\ c\ge2,\ \text{and there is a new odd prime}&d .
\end{array}
\tag{1}
\]
One global frame attains the listed minimum at every prime of any specified finite set, simultaneously. In the last two cases \(d\) is even and the prime over \(2\) is unique. In particular, for a supplied positive integer \(q\), a frame which is a relative basis of \(T/qT\) over \(R/qR\) exists if and only if at least one of the following holds: \(q\) is odd, the lower conductor has an odd prime factor, or no odd prime is new. This is an existence and index theorem, not a uniform bit-complexity statement about finding a minimum-index global frame.

There is an important distinction between arbitrary finite prime sets and an integral basis over all of \(R\). An orthogonal integral \(R\)-basis of \(T\) exists **if and only if** no odd prime is new. For this case one can take the relative Gram matrix to be exactly \(d I\).

## 2. Why this is a joint forward-noise condition

Write \(K_{\mathbb R}\) and \(F_{\mathbb R}\) for the canonical real spaces, with the metric \(\langle x,y\rangle=\operatorname{Tr}(x\bar y)\) counting both complex conjugates. The adjoint of \(L_i:x\mapsto\operatorname{Tr}_{K/F}(\bar u_i x)\) is \(L_i^*:y\mapsto u_i y\), by trace transitivity. Therefore \(L_iL_j^*\) is multiplication by \(h(u_i,u_j)\) on \(F_{\mathbb R}\). If \(E\) is a supplied centered real Gaussian of covariance \(\sigma^2 I\) on \(K_{\mathbb R}\), the \((i,j)\) block of the covariance of \((L_1E,\ldots,L_dE)\) is
\[
 \sigma^2\,\operatorname{Mult}_{F_{\mathbb R}}\!\big(h(u_i,u_j)\big).
\tag{2}
\]
The blocks are independent exactly when \(h(u_i,u_j)=0\) for \(i\ne j\). A diagonal block is multiplication by the positive, totally real \(h(u_i,u_i)\), so its archimedean width can depend on the place. The frame condition alone does not give a common width. Formula (2) describes the law conditional on a fixed known \(\sigma\), not unconditional independence if a random width is shared.

[Peikert–Pepin, Theorem 6.1 and Corollary 6.2](https://eprint.iacr.org/2019/878.pdf) use a **single** field trace in a reduction between Module-LWE instantiations, using a coordinate basis for the algebraic part. Their trace of a spherical error is spherical after the stated scaling. They do not require the complete joint experiment in (2) or claim all such traces of one draw are independent. Our finite basis condition isolates whether a proposed stronger *forward* coordinate experiment can have both joint independence and a full finite chart. Neither (1) nor (2) constructs a new LWE reduction, simulates any decisional oracle, or applies to samples with unknown labels. No assertion about discrete Gaussian traces is inferred from the continuous Gaussian covariance test.

## 3. Normalize the relative Gram matrix

Write \(M=\prod_p p^{a_p}\) and \(f=\prod_p p^{b_p}\). For \(b_p\ge1\), the powers \(1,\zeta_{p^{a_p}},\ldots,\zeta_{p^{a_p}}^{p^{a_p-b_p}-1}\) are a relative integer basis of \(\mathbb Q(\zeta_{p^{a_p}})\) over \(\mathbb Q(\zeta_{p^{b_p}})\). Their relative Gram is \(p^{a_p-b_p}I\): the relative automorphisms sum the geometric progression over units congruent to \(1\bmod p^{b_p}\). For \(p=2,\ b_p=1\) this still holds. If \(b_2=0<a_2\), the ordinary dyadic basis is orthogonal with squared length \(2^{a_2-1}\).

If \(p\) is odd and new, use the usual absolute power basis of \(\mathbb Q(\zeta_{p^{a_p}})\). Group the exponents according to their residue modulo \(p^{a_p-1}\). Ramanujan sums give \(p^{a_p-1}\) identical Gram blocks, each
\[
 p^{a_p-1}(pI_{p-1}-J_{p-1}),
\]
where \(J\) has every entry equal to one. Different blocks are orthogonal. Indeed the absolute trace of a power is zero off those exponent residue classes, equals \(-p^{a_p-1}\) for a nonzero difference inside one class, and equals \(p^{a_p-1}(p-1)\) for zero difference.

Tensor the prime-power bases. They are integral relative bases: over \(R\) their products span the subring generated by the prime-power roots, which generates \(T\), and their number is the relative degree. Coprime conductors give the product of the relative automorphism groups, so the relative Gram in this basis is a positive integer scalar times a rational-integer symmetric matrix \(H\), a tensor product of identity factors and copies of the blocks \(pI_{p-1}-J_{p-1}\) in a direct sum for each new odd \(p\). The common scalar is irrelevant to orthogonality and to the determinant cost of changing the basis. The new-prime blocks have odd determinant \(p^{p-2}\) and even diagonal. Thus \(H\) is invertible over \(\mathbb Z_2\); if at least one odd prime is new, its diagonal is even. If none is new, the original (unnormalized) Gram is exactly \(dI\).

## 4. Local exact frames

At any rational odd prime \(\ell\), a nonsingular rational symmetric integral Gram is diagonalizable over \(\mathbb Z_\ell\) by a change of basis whose determinant is a unit. To see this, let \(\ell^j\) be the least valuation among its nonzero entries. If no diagonal has that valuation, adding the corresponding two coordinate vectors gives a primitive vector with diagonal of that valuation since \(2\) is a unit. Insert it into a basis and orthogonalize against it: all inner products are divisible by the pivot, so the divisions are integral. Continue inductively on the nonsingular complement. The resulting change of basis over \(\mathbb Z_\ell\) has trivial conjugation, and works over \(R_{\mathfrak p}\) completed at any \(\mathfrak p\mid \ell\).

Now fix \(\mathfrak p\mid2\) and assume an odd prime is new. We use integers in the completion \(F_{\mathfrak p}\). Since the normalized \(H\) is invertible at \(2\), two cases permit a diagonal frame of unit determinant:

* If conjugation exchanges \(\mathfrak p\) and \(\bar{\mathfrak p}\), take the matrices \(I\) and \(H^{-1}\) at the two primes. In the conjugate-paired Gram the matrices on opposite sides are paired, so the new Gram is \(I\) in both completions.
* If conjugation fixes \(\mathfrak p\) but acts nontrivially on the residue field, the finite Hermitian form given by \(H\) has a nonisotropic vector. Otherwise a nonzero pairing \(h(x,y)\) together with scalar choices in \(x+t y\) would force the trace of every residue scalar down to the fixed field to vanish, which is impossible (for a scalar \(a\) not fixed, \(a+\bar a\ne0\)). The usual split-off induction gives an orthogonal basis with nonzero diagonal over the residue field. Lift that basis arbitrarily, then Gram–Schmidt over the local integers is exact: the pivots are units and all projection coefficients initially and successively reduce to zero. It gives a diagonal Gram and unit determinant.

If \(f=2^c f_{\rm odd}\) with \(f_{\rm odd}>1\), a primitive \(f_{\rm odd}\)-th root remains primitive in every residue field at \(2\). One proof is that \(X^{f_{\rm odd}}-1\) has no repeated roots in characteristic \(2\); the reductions of its integral cyclotomic factors are then pairwise coprime, so a primitive root cannot reduce to a root of a proper divisor factor. Inversion of that root is nontrivial. Hence if the prime is fixed, conjugation on its residue is nontrivial, and one of the preceding cases always applies.

It remains to compute the defect for \(F\) pure dyadic. If \(F=\mathbb Q\), every integral diagonal value of \(H\) is in \(2\mathbb Z_2\). If \(F=\mathbb Q(\zeta_{2^c})\), \(c\ge2\), the unique prime \(\mathfrak p\mid2\) has residue field \(\mathbb F_2\), and conjugation is trivial on this residue. The diagonal of \(H\) is even and \(x^{\mathsf T}Hx=0\) over \(\mathbb F_2\); thus every self-pairing \(x^*Hx\) is zero modulo \(\mathfrak p\). Its value lies in the local fixed field of conjugation, and valuations of that field in \(F_{\mathfrak p}\) are even: the pure dyadic extension is totally ramified at \(2\), and its nontrivial conjugation has fixed field of index two. Total ramification also follows from the Eisenstein polynomial of \(\zeta_{2^c}-1\). Consequently every nonzero diagonal value has valuation at least \(2\). Taking determinants in \(U^* H U=\operatorname{diag}(g_i)\) and using \(H\) of unit determinant at \(\mathfrak p\) gives
\[
 2v_{\mathfrak p}(\det U)=\sum_i v_{\mathfrak p}(g_i).
\tag{3}
\]
This proves the lower bounds of \(d/2\) and \(d\).

They are both sharp locally. A symmetric even unimodular form over \(\mathbb Z_2\) splits into binary blocks
\[
 H_{\rm bin}=\begin{pmatrix}2a&b\\b&2e\end{pmatrix},\qquad b\in\mathbb Z_2^\times .
\]
Indeed choose two coordinate vectors with odd pairing (nondegeneracy and the even diagonal ensure they exist); their block determinant is odd, so its orthogonal complement is split off integrally and again symmetric even unimodular. For \(F=\mathbb Q\) or \(F=\mathbb Q(i)\), among \((1,0),(0,1),(1,1)\) one has self-pairing exactly \(2\) times a \(2\)-adic unit, since \(b\) is odd. That value has valuation \(1\) over \(\mathbb Q\), \(2\) over \(\mathbb Q(i)\). For \(F=\mathbb Q(\zeta_{2^c})\) with \(c\ge3\), take \(x=(1,\zeta_{2^c})\). Its self-pairing is
\[
 2(a+e)+b(\zeta_{2^c}+\zeta_{2^c}^{-1}),
\]
of valuation \(2\): \(v_{\mathfrak p}(2)=2^{c-1}\) and \(v_{\mathfrak p}(\zeta+\zeta^{-1})=v_{\mathfrak p}(1+\zeta^2)=2\), by the Eisenstein uniformizer in the previous dyadic subfield. Given this \(x\), set \((r_1,r_2)=x^*H_{\rm bin}\) and \(y=(-r_2,r_1)\). Then \(h(x,y)=0\) and \(\det(x,y)=x^*H_{\rm bin}x\), attaining the lower determinant exponent specified for one block. The sum over blocks is the bound in (3).

## 5. One global frame at all the prescribed primes

Enlarge the given finite set to be closed under conjugation. Regard the local matrices just constructed as a point of the product of completions; the conjugation on this product is either a local involution or an exchange of the paired factors. The normalized Gram at that point is diagonal and each diagonal entry is nonzero. Exact Hermitian Gram–Schmidt (without dividing the resulting columns by their lengths) is continuous in a neighborhood of the point: its formulas are rational in the matrix entries and their conjugates with nonzero diagonal divisors. At the point it leaves the matrices unchanged. Local integrality and the valuation of a specified nonzero determinant persist in a sufficiently small neighborhood. Choose a global matrix in \(M_d(R)\) sufficiently close to all the prescribed local matrices by CRT modulo high prime powers, and apply Gram–Schmidt over \(F\). The result is exactly orthogonal and has the prescribed local exponents there. For an empty prime set ordinary exact Gram–Schmidt suffices. If necessary clear denominators by one algebraic scalar which is a unit at all the specified primes: the ideal of common denominators is coprime to those primes, so CRT chooses an element of this ideal congruent to \(1\) at each. This preserves orthogonality and all the specified exponents. Finally, a relative coordinate matrix is invertible over \(R/qR\) if and only if the determinant is a unit at every prime over \(q\); the statement for that finite ring follows from (1) without assuming the ring is reduced.

## 6. Why arbitrary finite prime avoidance is not index one

Set \(n=[K:\mathbb Q]\), and let \(\rho\) be the ratio of the root discriminants of \(K\) and \(F\). For any nonzero integral \(u\) and any embedding \(\tau:F\hookrightarrow\mathbb C\),
\[
 \tau(h(u,u))
 =\sum_{\sigma\mid\tau}|\sigma(u)|^2
 \ \ge\ d\left|\prod_{\sigma\mid\tau}\sigma(u)\right|^{2/d}.
\]
Multiplying over \(\tau\) gives \(N_{F/\mathbb Q}(h(u,u))\ge d^{[F:\mathbb Q]}\) since \(u\) is integral. In an integral relative basis the determinant of the conjugate trace Gram generates the relative discriminant ideal: it differs from the ordinary trace determinant only by the unit determinant of the basis change to the conjugated relative basis. Thus taking absolute norms of the general frame's Gram determinant gives
\[
 |N_{F/\mathbb Q}(\det U)|\ \ge\ (d/\rho)^{n/2}.
\tag{4}
\]
By the cyclotomic discriminant formula, a thickening of an existing prime conductor factor contributes \(p^{a_p-b_p}\) both to \(\rho\) and to \(d\). A new prime contributes \(p^{a_p-1/(p-1)}\) to \(\rho\) and \(p^{a_p-1}(p-1)\) to \(d\). These are equal at \(2\); the former is strictly smaller for \(p\ge3\) because \((1+1/(p-1))^{p-1}<e<p\). This includes a trivial lower dyadic factor. With a new odd prime, (4) is strictly above one, forbidding a global orthogonal integral basis even when the exact frame can avoid all primes in an arbitrary finite list. When none is new, the basis in §3 already works.

**Comparisons.** [Jacobowitz's local Hermitian classifications](https://www.jstor.org/stable/2372982) are general precedents for the local cases. The elementary argument here identifies which cases the *nested full cyclotomic* Gram has and computes the minimum determinant exponent for an orthogonal subframe; it does not give a general local classification. [Otake's decomposition of the absolute symmetric trace form](https://www.sciencedirect.com/science/article/pii/S0022314X13001935) is a different form: the absolute symmetric trace has no complex conjugation, whereas §2 needs the relative conjugate trace. The repository's [absolute canonical rectangularity classification](https://github.com/mxym/math/blob/cbb91969404c1123f7afbcaaec6b8ad74d894a1c/research/euclidean-tensor-geometry/theoretical-cryptography/abelian-canonical-orthogonal.md) treats integral bases with no index and base \(\mathbb Q\); the [locally free scalar trace interface](https://github.com/mxym/math/blob/cbb91969404c1123f7afbcaaec6b8ad74d894a1c/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-local-free-relative-trace.md) does not impose covariance orthogonality. The result here is the simultaneous independence/finite-basis criterion and exact local determinant profile, not the underlying scalar trace, the tensor basis identity, or the standard Gram–Schmidt and weak approximation arguments. The proof and checker analyze only known, supplied forward Gaussians and finite algebraic test cases, with no scheme parameters or cryptographic observations.
