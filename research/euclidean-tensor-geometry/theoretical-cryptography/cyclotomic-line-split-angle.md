# Sharp asymptotic line-splitting angles in cyclotomic modules

An integral additive direct summand need not be close to an orthogonal factor, even in an ambient module of arbitrary rank with a freely chosen invariant metric. For a one-dimensional source, the optimum is exactly a trace-one codifferent minimum. For conductors with a fixed number of sufficiently large odd prime divisors, the minimum is given by an alternating Fourier cube. In particular the best possible angle defect stays away from zero, and with many distinct odd primes it tends to one.

## 1. Model and theorem

Let \(K=\mathbb Q(\zeta_m)\), \(R=\mathcal O_K\), and let \(\mathfrak D_K^{-1}\) be the trace codifferent. Consider arbitrary finitely generated positive-rank torsion-free \(R\)-modules \(M\) carrying a positive definite Euclidean metric invariant under multiplication by \(\zeta_m\). We allow all module ranks and all such metrics. Consider an additive splitting \(M=\mathbb Z u\oplus C\) with \(u\) of a prescribed nonzero length. Define the angle defect as
\[
       \sup_{0\ne y\in C_{\mathbb R}}
            \frac{|\langle u,y\rangle|}{\|u\|\|y\|},
\]
with value zero for \(C_{\mathbb R}=0\). This also equals the least \(\epsilon\) for which the two-factor squared norm inequalities \(1\pm\epsilon\) hold, after allowing both vectors to range independently. Define
\[
       Q(K)=\min_{\substack{z\in\mathfrak D_K^{-1}\\
                           \operatorname{Tr}_{K/\mathbb Q} z=1}}
                        \sum_{\sigma:K\hookrightarrow\mathbb C}|\sigma(z)|.
\]
The infimum angle defect over the stated models is achieved, and is exactly
\[
                         \sqrt{1-Q(K)^{-2}}.                           \tag{1}
\]

Removing prime-power multiplicities and the dyadic part of the conductor leaves \(Q(K)\) unchanged. For every fixed \(s\ge1\) there is a bound \(P_s\) such that, if the \(s\) distinct odd prime divisors \(p_1,\ldots,p_s\) are all greater than \(P_s\), then
\[
             Q(K)=\prod_{i=1}^s \frac{2}{p_i}\cot\!\left(\frac{\pi}{2p_i}\right).
                                                                         \tag{2}
\]
On the squarefree odd part the only minimizing trace-one arrays are the signed alternating cubes with one corner at zero and value one there. The theorem does not require an explicit or economical \(P_s\). Independently, any conductor with an odd prime divisor has optimum defect at least \(1/\sqrt5\); a purely dyadic conductor has optimum zero. Thus as the least of \(s\) fixed-count distinct odd primes tends to infinity the optimum defect tends to \(\sqrt{1-(\pi/4)^{2s}}\). If the number of distinct odd prime divisors tends to infinity, the optimum defect tends to one, independently of their individual exponents and of the dyadic part.

These are statements about a geometric requirement on an additive direct factor. They do not assert an obstruction to arbitrary reductions or concern finding any unknown vector.

## 2. Exact reduction to the codifferent

A splitting gives \(w:M\to\mathbb Z\) with \(w(u)=1\), \(C=\ker w\), and conversely such \(w,u\) give the splitting. With the induced dual metric on \(w\), the defect is
\(\sqrt{1-(\|u\|\|w\|_*)^{-2}}\): the cosine of the angle to the normal vector \(w^\sharp\) is \(1/(\|u\|\|w\|_*)\). Thus it suffices to minimize that product.

For a nonreal cyclotomic field write one \(\sigma_j\) from each conjugate pair. In real place coordinates an invariant metric is of the form \(\|x\|^2=2\sum_j x_j^*H_jx_j\), with positive Hermitian \(H_j\). Indeed distinct conjugate-pair eigenspaces of the invariant rotation are orthogonal and each nonreal rotation restricts the inner product to be Hermitian. Extend \(w\) rationally to \(M\otimes\mathbb Q\). Nondegeneracy of the trace pairing expresses \(w\) uniquely as \(\operatorname{Tr}_{K/\mathbb Q}\circ v\) where \(v\) is a \(K\)-linear covector. In fact \(v(M)\subseteq\mathfrak D_K^{-1}\), since \(\operatorname{Tr}(a v(x))=w(ax)\in\mathbb Z\) for every \(a\in R\). Thus \(z=v(u)\) has trace one. The dual norm in the same convention is \(2\sum_j v_j H_j^{-1}v_j^*\) in square, viewing \(v_j\) as a row. Placewise Cauchy–Schwarz, followed by Cauchy–Schwarz across places, gives
\[
   \sum_\sigma|\sigma(z)|=2\sum_j|v_ju_j|
          \le (2\sum_j u_j^*H_j u_j)^{1/2}
              (2\sum_j v_j H_j^{-1}v_j^*)^{1/2}
          =\|u\|\|w\|_*.
\]
Conversely use the rank-one host \(M=R\), \(u=1\), \(v(x)=zx\), and the metric weights \(H_j=|\sigma_j(z)|\). All are positive since \(z\ne0\), and equality holds in the displayed estimate. The metric can be scaled to the prescribed source length without changing the product. Trace-one elements exist because \(1\) is primitive in the ring of integers, and the norm on the trace codifferent is proper on its discrete lattice, so the minimum exists. The rational field has the immediate corresponding value \(Q=1\). This proves (1) in all cases.

If \(L\) is a subfield of \(K\), relative trace sends the trace codifferent of \(K\) to that of \(L\), preserving absolute trace one. The triangle inequality over embeddings yields \(Q(K)\ge Q(L)\). Take \(L\) to be the squarefree odd subfield. For \(p^a\), \(p\) odd, the trace codifferent ideal is \((1-\zeta_p)p^{-a}R_{p^a}\), from the derivative of the cyclotomic polynomial; compared to the \(p\)-field this is the same ideal extended and scaled by \(1/p^{a-1}\). The dyadic factor \(2^a\), \(a\ge2\), has trace codifferent \(2^{1-a}R_{2^a}\). The coprime factors tensorize their integral bases and trace-dual bases, so altogether
\(\mathfrak D_K^{-1}=[K:L]^{-1}\mathfrak D_L^{-1}R\).
This also includes the case of no odd primes with \(L=\mathbb Q\). Thus \(z/[K:L]\) for a trace-one \(z\) of \(L\) has precisely the same absolute conjugate sum in \(K\), proving equality. Equivalently the identical cyclotomic field may first be written with its conductor divisible by four or odd so the power of two is unambiguous.

## 3. Finite Fourier formulation and bounded support

For \(L=\mathbb Q(\zeta_{p_1\cdots p_s})\) with distinct odd primes, write \(G=\prod_i\mathbb Z/p_i\mathbb Z\). On one prime factor the trace codifferent is identified with
\[
   c\ \longmapsto\ p_i^{-1}\sum_{a\in\mathbb Z/p_i\mathbb Z}c(a)\zeta_{p_i}^{a},
   \qquad c(a)\in\mathbb Z,\quad \sum_a c(a)=0.
\]
The ordinary power relation has only the multiple of the all-one vector in its kernel, hence gives injectivity on zero-sum vectors. Multiplication by \(1-\zeta_{p_i}\) has exactly this integral image before scaling by \(p_i^{-1}\), as cyclic successive differences span all zero-sum vectors. The trace in this normalization is \(c(0)\) since all nontrivial powers have trace \(-1\). Tensorizing the representation gives integer arrays \(c\) on \(G\) whose every coordinate line sums to zero, with trace-one condition \(c(0,\ldots,0)=1\). The line-zero tensor description follows either from the tensor basis \(e_j-e_{p_i-1}\), or by reconstructing terminal-coordinate values from the other values and the line equations.

Summing absolute conjugates gives precisely \(\|c\|_{A(G)}=\sum_{\chi}|\widehat c(\chi)|\) with normalized Fourier transform. Indeed the \(1/\prod_i p_i\) in the field expression is the Fourier normalization, embeddings give all tuples of nonzero frequency coordinates, and a zero frequency in any coordinate gives zero by the line equations.

Taking the product of the two-point differences \(c_i={\bf1}_{0}-{\bf1}_{a_i}\) for arbitrary \(a_i\ne0\) gives the upper bound in (2); in one axis its norm is
\[
       \frac{2}{p_i}\sum_{k=1}^{p_i-1}\sin(\pi k/p_i)
                        =\frac{2}{p_i}\cot(\pi/(2p_i))<4/\pi .
\]
The sine identity follows by summing the geometric progression. Thus in seeking to exclude competing minimizers one may restrict to \(\|c\|_{A(G)}\le (4/\pi)^s\). In particular pointwise \(|c|\le(4/\pi)^s\) by inversion.

Use [Sanders, *Bounds in Cohen's Idempotent Theorem*, Theorem 1.1](https://link.springer.com/article/10.1007/s00041-020-09732-y), in its exact finite integer-valued form: a Fourier algebra norm bounded by a fixed \(M_0\) bounds the number of coset indicators in an integral decomposition, uniformly over finite Abelian \(G\). For this \(G\), because the primes are distinct, each subgroup is a product of whole axes or zero subgroups, and its cosets are coordinate boxes with each axis either free or fixed. Let \(S_i\) be the set of values that occur as a fixed coordinate \(i\) in any coset of the decomposition. The sizes \(|S_i|\) are bounded by a constant depending only on \(s\). Along any line in coordinate \(i\), all values outside \(S_i\) are a common integer \(b\). Zero line sum yields
\[
      p_i b+\sum_{a\in S_i}(c(a)-b)=0,
      \qquad |p_i b|\le2(4/\pi)^s |S_i|
\]
once \(p_i>|S_i|\), where the other coordinates are held fixed. Hence \(b=0\) for sufficiently large \(p_i\), uniformly over the line. It follows that the whole support lies inside the bounded box \(\prod_i S_i\). This use of the integer theorem is what handles all supports, not just sparse polynomials assumed a priori.

For use also at small primes, there is an elementary uniform lower bound \(Q(\mathbb Q(\zeta_p))\ge \sqrt5/2\) for odd \(p\). Suppose a trace-one zero-sum vector had norm \(M<\sqrt5/2\). Integer-valuedness and inversion give \(c_j\in\{-1,0,1\}\), and \(c_b=-1\) for some nonzero \(b\) because \(c_0=1\). Write \(T_k=\widehat c(k)\) and \(z_k=e^{2\pi i kb/p}\). Then
\[
 4=|c_0-c_b|^2\le M\sum_k |T_k|\,|1-z_k|^2.
\]
Because \(|1-z|^2+|1+z|^2=4\) for unit \(z\), another Cauchy–Schwarz gives
\(\lvert c_j+c_{j+b}\rvert^2\le M\sum_k|T_k|\,|1+z_k|^2\le4M^2-4<1\)
for every \(j\). Thus \(c_{j+b}=-c_j\) by integrality, which is impossible along a cycle of odd length. Relative trace to any odd prime subfield now gives the claimed \(1/\sqrt5\) defect bound by (1); the dyadic case follows from \(Q(\mathbb Q)=1\) and the exact reduction.

## 4. Limit torus and its strict endpoint extremum

Suppose there were a sequence of non-cube competitors whose norms were at most the cube bound, with the least prime tending to infinity. By bounded support and bounded integer values, pass to a subsequence where the lists of used labels have fixed lengths, with zero first, and the array on these labeled lists is one fixed integer pattern. All line cancellations and the value one at zero persist. For each axis \(i\) write the used labels as \(a_{i,j}\bmod p_i\) and consider the law of
\((e^{2\pi i k a_{i,j}/p_i})_j\) for uniform \(k\bmod p_i\). Its Fourier coefficient at an integer vector \(d\) is the indicator that \(\sum_jd_ja_{i,j}=0\bmod p_i\). A diagonal subsequence makes these indicators eventually constant for every integer vector. The eventual relation group is **saturated**: if an integer multiple \(t d\), \(t\ne0\), is an eventual relation then so is \(d\), since \(t\) is invertible modulo every sufficiently large prime in the sequence. Hence its quotient has no torsion and is a free Abelian group, and Fourier convergence gives Haar measure on a connected torus annihilating the relation group. Distinct used labels remain distinct characters there because their difference was never a relation. These tori are independent across axes. Thus the norms converge to the \(L^1\) norm of the fixed signed pattern of product characters on the product torus.

The following endpoint test is the precise continuous input. If \(P(t)=\sum_{j=m}^n b_j e^{ijt}\) with \(m<n\) and both endpoint coefficients nonzero, then with normalized circle measure
\[
                   \|P\|_1\ \ge\ \frac{2}{\pi}(|b_m|+|b_n|).            \tag{3}
\]
This inequality is strict if any interior coefficient is nonzero. Set \(U(t)\) equal to the phase of the two-term polynomial
\(e^{i\arg b_m}e^{imt}+e^{i\arg b_n}e^{int}\) (its value at zeros is immaterial). Its Fourier modes are all in \(m+(n-m)\mathbb Z\), and its endpoint coefficients are \(2/\pi\) times the indicated phases, from the average of the phase of \(1+e^{it}\) and its first coefficient. Taking \(\operatorname{Re}\int P\overline U\) gives (3). If equality held, \(P\) would align with this phase and have a nonnegative real multiplier almost everywhere. At each zero of the two-term polynomial the phase has opposite one-sided limits, so continuity forces \(P\) to vanish there as well. Then \(e^{-imt}P(t)\), a polynomial of degree \(n-m\) on the circle, shares those \(n-m\) distinct roots, so is a scalar multiple of the endpoint binomial. This proves the strictness.

Apply (3) on a one-parameter direction in the first axis torus whose integer slopes separate its finitely many distinct used characters. Such a direction exists because the character group is free and only finitely many nonzero differences need separation. Average the test over base points of this torus and over the other tori. The right side is \(2/\pi\) times the sum of the \(L^1\) norms of the two endpoint slice polynomials in the remaining axes: the base-point phase factors have modulus one. Both slices are nonzero integer arrays with all remaining line sums zero. Induction on the number of axes, starting with a nonzero integer of magnitude at least one, proves
\[
     \|\text{fixed pattern on the product torus}\|_1\ \ge\ (4/\pi)^s .
\]
One needs at least two used labels on each axis because its lines sum to zero. If there are three or more on any axis, start with that axis: its slice polynomials are distinct-character nonzero Laurent polynomials, so each has zero set of Haar measure zero on the other tori. For almost every slice-test the endpoint inequality is then strict, giving a strict overall lower bound. The measure-zero assertion follows, for example, by inducting on torus dimension and applying the finite-root statement in one variable. If every axis has exactly two used labels, the zero-line equations and value one at the origin force precisely the alternating cube. Thus any fixed pattern other than the cube has limiting norm strictly greater than \((4/\pi)^s\).

This contradicts the proposed non-cube competitors, whose upper bounds tend to \((4/\pi)^s\). Therefore all minimizers are cubes once the least prime is large enough in terms of \(s\), and (2) follows. If the total number of distinct odd primes tends to infinity, for each fixed \(s\) we may choose \(s\) of them arbitrarily large, and relative trace to that subfield gives the lower bound approaching \((4/\pi)^s\). Letting \(s\) increase proves \(Q(K)\to\infty\).

## Scope and replay

The earlier [rank-independent angle gap](cyclotomic-rank-independent-angle-gap.md) gives a separation for a fixed conductor and a general source; the present theorem gives the exact variational mechanism and sharp eventual formula for a line even as the conductor grows. The codifferent's [one-sided distortion problem](cyclotomic-codifferent-distortion.md) optimizes the largest embedding over **generators** of an ideal, whereas here the constraint is trace one on arbitrary codifferent elements and the objective is the sum of embedding magnitudes. The equality classification is not asserted for all small prime tuples or for mixed families with only some of the primes diverging. Neither the Fourier norm identity nor the angle result studies short-vector search, ciphertexts, or any protocol.

Run `python3 verify_cyclotomic_line_split_angle.py` for finite replay of the trace, Fourier, line cancellation and endpoint-test formulas. Computations do not give the eventual-prime statement; the proof uses the published integer Fourier algebra theorem and the connected torus limit.
