# Canonical equivalence for generic known negacyclic forward designs

A supplied ring design may define the same spherical forward law as another design after signed coefficient relabelings. We show that the resulting equivalence problem, despite allowing all signed permutations in each response row, has a deterministic polynomial-time exact canonical form on a generic class. The invariant is the real cyclotomic Gram spectrum of one normalized public row. The row scope is essential; we do not assert full equivalence under maps mixing scalar coordinates from different rows at equal heat times.

## 1. Statement

Fix odd \(q\ge3\), possibly composite, \(n\ge4\) dyadic, and \(R_q=(\mathbb Z/q)[X]/(X^n+1)\). The two **supplied** tuples
\(a=(a_1,\ldots,a_m)\), \(b=(b_1,\ldots,b_m)\) are normalized so their specified first public rows are the identity. In particular, if a supplied first row is a unit, the tuple is obtained by dividing the other supplied rows by this unit. Let \(F_a,F_b\) be the known uniform-input forward densities on \(\mathbb T^{(m+1)n}\), obtained by independent wrapped Gaussian coefficients in each response row added to the uniform \(q\)-grid image
\[
                   C_a=\{(x,a_1x,\ldots,a_mx):x\in R_q\}.      \tag{1}
\]
Each row is spherical; different fixed positive heat times in different rows are allowed, with the same ordered times for the two tuples. An equivalence is a coordinate-signed permutation in each of the named rows, optionally followed by a torus translation. It must carry \(F_a\) to \(F_b\) exactly.

Use the centered integer representative of every coefficient of \(a_i\), and let \(\widetilde a_i\) be its image in \(K=\mathbb Q[X]/(X^n+1)\). The tilde always means coefficient lift, not a field homomorphism from \(R_q\). Let \(\overline X=X^{-1}\). Call the row **regular for this test** when \(\widetilde a_i\overline{\widetilde a_i}\) generates the maximal real field \(K^+\). This condition is exact and easily checked: in the coefficient polynomial of \(\widetilde a_i\overline{\widetilde a_i}\), some odd-degree coefficient must be nonzero (proved in §3).

**Theorem.** Assume at least one \(a_i\) is regular for the test. Then \(F_a,F_b\) are equivalent in the stated sense if and only if a **single** \(u\in(\mathbb Z/2n)^\times\) and exponents \(r_i\in\mathbb Z/2n\) satisfy
\[
                         b_i=X^{r_i}\sigma_u(a_i)\quad(1\le i\le m),
                         \qquad \sigma_u(X)=X^u.                \tag{2}
\]
This is an exact criterion in \(R_q\). It yields a canonical representative with \(O(m n^3)\) coefficient operations and polynomial bit complexity: for each \(u\), minimize each row over its \(2n\) signed rotations, then lexicographically minimize the ordered tuple over the \(n\) odd exponents \(u\). No numerical eigensolver or polynomial factoring is needed to test regularity. An optional translation is possible exactly when the signed-permutation image of \(C_a\) is \(C_b\) and the translation lies in \(C_b/q\).

For a uniform row in \(R_q\), the probability that it fails the regularity condition is at most \(q^{-n/4}+q^{-n/2}\), uniformly over odd \(q\). With independent uniform normalized nonidentity rows, except with probability at most
\[
          q^{-n/4}+q^{-n/2}+2n q^{-n/2+1}+(m-1)q^{-n},           \tag{3}
\]
the signed linear stabilizer of the density, within the row-preserving group, consists **exactly** of simultaneous signed negacyclic rotations by \(X^k\) in every row. If all row heat times are pairwise distinct, the same conclusion and the same equivalence test apply without imposing row preservation separately (within signed monomial maps of the whole coefficient torus). These assertions concern given designs and equalities of given probability densities, not an unknown-input problem.

## 2. From the forward law to a real matrix constraint

Let \(P\) be the signed permutation in the identity row and \(Q_i\) in row \(i\). Each preserves independent spherical noise in its own row. Since the noise has strictly positive Fourier coefficients at every integer frequency, convolution by it is injective on torus measures. Thus the two lifted uniform grid laws must be translates of one another. They are subgroup laws, so a translate is a subgroup if and only if the translation belongs to the resulting subgroup. This proves the translation clause and reduces the linear equivalence to
\[
                      Q_i M(a_i)=M(b_i)P\pmod q,                \tag{4}
\]
where \(M\) denotes coefficient multiplication. Alternatively, the translation clause follows directly from Fourier support: the support of a grid subgroup law includes \(q\mathbb Z^{(m+1)n}\), forcing translations preserving it to lie on the grid, where finite duality identifies exactly the subgroup.

The same conclusion holds if a whole-torus signed permutation is allowed but the row heat times are pairwise distinct. For the Fourier character at \(q e_j\), the uniform shift factor is always 1 and the modulus is \(e^{-t_{\mathrm{row}(j)}q^2}\). Distinct times force every coordinate to stay within its own named row; a translation changes only its phase.

A key simplification is that (4) is also an equality of **real integer matrices** formed from the centered coefficient lifts. Each entry of a negacyclic multiplication matrix is one coefficient with a possible sign. Row and column signed permutations keep all entries centered. Two such entries congruent mod odd \(q\) are literally equal. This inference does not apply to arbitrary linear transformations with sums of entries, or to a noncentered lifting at even modulus.

Write \(D\) for multiplication by \(X\) in the real coefficient space. It is orthogonal and \(D^n=-I\). Then \(M(\widetilde a)^{\mathsf T}=M(\overline{\widetilde a})\) and
\[
 M(\widetilde a)M(\widetilde a)^{\mathsf T}
 =M(\widetilde a)^{\mathsf T}M(\widetilde a)
 =M(\widetilde a\overline{\widetilde a}).                         \tag{5}
\]
Nonzero \(\widetilde a\) is invertible in the field \(K\), so the real matrix is invertible regardless of invertibility over the finite residue ring.

## 3. Real spectral simplicity and one primitive plane

Put \(\zeta=e^{\pi i/n}\). The complex eigenvalues of \(D\) are \(\zeta^j\) for odd \(j\) modulo \(2n\), with conjugate pair \(j,-j\). For the real symmetric matrix in (5), each such pair gives one 2-dimensional real plane \(E_j=E_{-j}\). Its eigenvalue is the real embedding of \(\widetilde a\overline{\widetilde a}\) indexed by \(j\) modulo sign. All these plane eigenvalues are different exactly when the Gram element generates \(K^+\). Indeed \(K^+/\mathbb Q\) is Galois, with group \((\mathbb Z/2n)^\times/\{\pm1\}\) cyclic of order \(n/2\) (the subgroup \(1\bmod4\) is generated by 5). If it is not generated, the stabilizer of the Gram element is nontrivial and contains the unique involution in this quotient. That involution is \(j=1+n\), i.e. it acts by \(X\mapsto-X\). Thus the Gram element fails the test exactly if it has no odd terms.

We use a simple signed geometric rigidity. If a signed permutation \(U\) sends one primitive real plane \(E_j\) to another \(E_k\), then
\[
                         U=D^s T_u,\qquad T_u(f)=f(X^u),        \tag{6}
\]
for an odd \(u\) and an exponent \(s\), both modulo \(2n\). To see this, orthogonally project the signed coordinate vectors \(D^d e_0\), \(0\le d<2n\), into each plane. In orthonormal coordinates they form a regular \(2n\)-gon, with angle \(\pi j d/n\) in the first plane and \(\pi k d/n\) in the second, up to the choice of plane orientation. These are all vertices, since \(j,k\) are odd. The restriction of \(U\) is an isometry taking the first polygon to the second: orthogonal projection intertwines with \(U\). Every polygon isometry acts on the vertex index by \(d\mapsto s+u d\) with \(u=\pm j/k\bmod 2n\). This determines \(U\) on the signed coordinate vectors themselves, since projection on each polygon is injective on those \(2n\) vectors. Equation (6) is exactly that action. The normalized plane coordinates come directly from the unnormalized sine and cosine vectors, each with squared length \(n/2\).

Apply (4) over the reals at a regular \(a_i\). By (5), \(P\) conjugates the input Gram matrix at \(a_i\) into the one at \(b_i\); their eigenvalue multiplicities agree. Thus \(P\) maps one of these 2-dimensional primitive planes to another, and (6) gives \(P=D^s T_u\). At any other nonzero \(a_i\), (4) then gives
\[
           Q_i=M\!\left(X^s\widetilde b_i/
                       \sigma_u(\widetilde a_i)\right)T_u
\]
in the field chart. But \(Q_iT_u^{-1}\) is itself a signed permutation; if a multiplication operator is a signed permutation, its first column forces its multiplier to be \(X^k\) for one of the \(2n\) signed powers. Consequently \(\widetilde b_i=X^{k-s}\sigma_u(\widetilde a_i)\). For a zero row the equation just forces the corresponding row to be zero, and its output signed permutation is free. Reduction mod \(q\) proves necessity of (2). Conversely (2) gives (4) with \(P=T_u\) and \(Q_i=D^{r_i}T_u\). This proves the theorem. The canonicalization enumerates only the orbit (2); the polynomial exact test for its scope is a single negacyclic product over the integers and comparison of its odd entries.

## 4. Probability and stabilizer

For a uniform row there are \(q\) allowed centered coefficients in each independent coordinate. Let \(z=X^2\), let \(L=\mathbb Q(z)\), and write \(\widetilde a=U(z)+X V(z)\) in the even and odd coefficient blocks. The blocks are independent and each has \(n/2\) coordinates. The Gram element is invariant under \(X\mapsto-X\) exactly when
\[
                     X V\overline U+X^{-1}U\overline V=0 .
\]
If \(V\ne0\), write \(w=U/V\in L\). The equation is \(\overline w+z^{-1}w=0\), or \(w/(1-z)\in L^+\), since \(\overline{1-z}=-z^{-1}(1-z)\). This is a rational subspace in \(U\) of dimension \(n/4\) for every fixed nonzero \(V\). On a rational subspace of dimension \(d\) in coefficient coordinates some \(d\) coordinate projections are jointly injective; consequently it contains at most \(q^d\) points of the coordinate alphabet product. The conditional exceptional probability is at most \(q^{-n/4}\). The branch \(V=0\) has probability \(q^{-n/2}\). This proves the quoted bound. In particular this proof does not require an asymptotic random graph automorphism theorem or eigenvalue gap estimates.

For the stabilizer of a single regular anchor row, (2) with \(a_i=b_i\) implies \(\sigma_u(\widetilde a_i\overline{\widetilde a_i})=\widetilde a_i\overline{\widetilde a_i}\), so \(u=\pm1\). A choice \(u=-1\) can occur only if \(\widetilde a_i=X^r\overline{\widetilde a_i}\) for some \(r\). For each \(r\), this signed reflection acts on coefficient positions by \(j\mapsto r-j\bmod n\); it has at most two fixed positions, so it imposes at least \(n/2-1\) independent pair equalities, each of probability \(1/q\), possibly with additional zero constraints at fixed positions. A union bound over \(2n\) values gives \(2n q^{-n/2+1}\). Without reflection, \(u=1\), and real invertibility forces all row shifts to equal the first-row shift. At every other nonzero row the same real constraint forces its signed rotation to agree with that common shift. Apply these bounds to a specified first nonidentity row and exclude zero in the other \(m-1\) rows. This gives (3). For independently drawn uniform raw rows, conditioning the normalized identity row to be a supplied unit does leave the remaining normalized rows independent and uniform; the theorem does not assume an unconditional probability of that unit event.

## 5. Comparisons and scope

The dyadic spherical forward model is the wrapped form of the coefficient-coordinate setting in [Lyubashevsky–Peikert–Regev, *On Ideal Lattices and Learning with Errors over Rings*](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf). [Verbitsky–Zhukovskii, *Canonization of a random circulant graph by counting walks*](https://arxiv.org/abs/2310.05788) canonize unweighted random circulant graphs. [Gan–Spiga–Xia, *Asymptotic enumeration of Haar graphical representations*](https://arxiv.org/abs/2405.09192) study random unweighted bipartite Cayley graphs. These settings do not give the separate signed left/right equivalence for field-valued negacyclic matrices, or the explicit arithmetic failure bound above. Spectral diagonalization of negacyclic matrices and the multipliers \(X\mapsto X^u\) themselves are classical; the use of one conjugate plane via the centered **real** Gram lift supplies the necessity direction here.

The [random-coefficient family relabeling theorem](ring-lwe-joint-sample-symmetries.md) lets a kernel change both coefficient and response while preserving a whole label-indexed family. It is not equivalence of two fixed known forward designs. The [spherical quotient product theorem](ring-lwe-spherical-quotient-product.md) concerns decomposition into independent factors, rather than exact equivalence under row-preserving signed permutations. No claim is made here for equal-noise maps mixing rows, arbitrary Markov transports, recovery of an unknown design or input from observations, complexity of arbitrary density evaluation, or a Ring-LWE search or decision algorithm. The checker tests finite eigenspace, coefficient, and signed-orbit identities on generated small examples.
