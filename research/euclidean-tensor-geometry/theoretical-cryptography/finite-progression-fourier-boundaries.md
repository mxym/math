# Two Fourier tractability boundaries for finite progression laws

The same succinct class of forward probability laws admits three rather different tasks. Over any finite abelian group, full-spectrum laws have a complete polynomial-bit identity signature. Without the full-spectrum premise, the zero pattern on a cyclic group is still easy to compare using only gcds. Counting its live frequencies, however, is \(\#\mathsf P\)-complete, even for squarefree cyclic groups and two-point factors.

## 1. Model and results

Let \(G\) be a given finite abelian group in invariant-factor coordinates with moduli in binary. A law is specified as
\[
 X=A+\sum_{i=1}^{m} c_i U_i,\qquad
 U_i\ \hbox{independent uniform on }\{0,\ldots,L_i-1\}.
 \tag{1}
\]
The group elements \(A,c_i\) and positive integer lengths \(L_i\) are given, with lengths in binary. An interval may wrap; the draw of its index is uniform and not necessarily uniform over distinct residues. Zero steps may be discarded. Write \(H(c)=\langle c\rangle\) and \(d(c)=|H(c)|\). A frequency is a character \(\chi\) of \(G\). The Fourier value is \(\mathbb E\chi(X)\).

**Theorem A (complete comparison with full spectrum).** The Fourier law has no zeros if and only if \(\gcd(L_i,d(c_i))=1\) at every step. For two such laws, exact equality holds if and only if the three sparse comparisons in (2) below pass. They are deterministic polynomial bit operations even when the group, lengths and orders are exponentially large as integers, with no factorization of the group moduli. This works for composite groups, noncyclic groups and unrestricted 2-primary components.

**Theorem B (zero patterns on a binary cyclic group).** For arbitrary (1) on \(\mathbb Z/N\mathbb Z\), containment and equality of Fourier supports, the least positive translation period, and the test for whether the Fourier support is itself a subgroup are deterministic polynomial bit operations, without factoring \(N\). If the common Fourier support of two laws is a subgroup, their full law identity is also decidable in this time by passing to the shorter period and using Theorem A. In contrast, the exact count of distinct live character orders is \(\#\mathsf P\)-complete under counting metric reductions even with squarefree \(N\) and all \(L_i=2\), and the exact count of live characters is \(\#\mathsf P\)-complete with the same restrictions under polynomial-time Turing reductions. A gcd-meet-size condition gives an exact counting algorithm on a tractable subclass.

These are comparisons and counts of fully supplied forward laws, without learning or recovering any hidden input or map. The previously established prime-power cyclic comparison allows zeros and compares the nonzero values by a different signature; neither result here subsumes that case when the support is not a subgroup. The spectral zero mask alone is not a comparison of nonzero values.

## 2. Complete signature

For a full-spectrum law, store the positive integer product \(W_H=\prod_{i:H(c_i)=H} L_i\) for each nontrivial cyclic subgroup \(H\) that occurs, and the sparse integer signed endpoint function
\[
 f_X(x)=\sum_i (1_{\{L_i c_i=x\}}-1_{\{c_i=x\}}),
 \qquad x\in G\setminus\{0\}.
\]
Use \(W_H=1\) for absent groups. For comparison of two laws write \(f=f_X-f_{X'}\) and \(a=A-A'\). Fix one representative \(x\) of every distinct pair \(\{x,-x\}\) with \(x\ne-x\); only finitely many with \(f\ne0\) need to be used. The three tests are
\[
 \boxed{\quad
 W_H=W'_H\ \text{for every }H;\qquad
 f(x)+f(-x)=0\ \text{for every }x\ne0;\qquad
 B:=a+\sum_{\{x,-x\},\,x\ne-x} f(x)x=0\ \text{in }G .
 \quad}
 \tag{2}
\]
The final sum is well defined after the second test, independently of the representatives. In particular points of order two have \(f(x)=0\) after that test.

For any step \(c\), a character with \(z=\chi(c)=1\) sees a factor equal to one; otherwise the factor is \((1-z^L)/(L(1-z))\). Every character of \(\langle c\rangle\) is a restriction of a character of \(G\). Therefore a factor is nonzero at all characters if and only if \(\gcd(L,d(c))=1\). There can be no cancellations of zeros among factors.

### Length products from norms

In the nonzero case, for every active factor (\(\chi(c_i)\ne1\)), \(\chi(L_i c_i)\) is a Galois conjugate of \(\chi(c_i)\) of the same order. In any ambient cyclotomic field containing the character values, their \(1-z\) factors have the same absolute field norm. The norm of the Fourier value differs from one only by the power of the positive rational denominator
\[
 D_X(\chi)=\prod_{i:\chi(c_i)\ne1} L_i
          =\prod_{H:\chi|_H\ne1}W_H .
 \tag{3}
\]
Thus equality implies \(D_X(\chi)=D_{X'}(\chi)\) at every \(\chi\).

Let \(K_H=\log(W_H/W'_H)\). The logarithm of the denominator ratio in (3) is a constant minus \(\sum_H K_H 1_{\{\chi|_H=1\}}\), as a function on the character group. Under its additive Fourier transform back to \(G\), the indicator term has support exactly \(H\), with each normalized coefficient \(1/|H|\). This follows from finite character orthogonality. If some \(K_H\ne0\), choose an inclusion-maximal such \(H\) and evaluate the transform at any generator of \(H\ne\{0\}\). No other nonzero term can contribute there, contradicting the zero ratio logarithm. This proves the first test. Logarithms and field norms are not computed by the algorithm.

### A two-stage Fourier argument for absolute endpoint counts

Define \(g_d(t)=\log|1-e^{2\pi i t/d}|\) for \(t\ne0\bmod d\), and \(g_d(0)=0\). Its unnormalized additive transform is
\[
 \widehat g_d(u)=\sum_{t\bmod d}g_d(t)e^{-2\pi iut/d}.
\]
For every even nonprincipal Dirichlet character \(\psi\) modulo \(d\), one has
\[
 \sum_{u\in(\mathbb Z/d)^\times}\psi(u)\widehat g_d(u)
   =-d\,L(1,\psi)\ne0 .
 \tag{4}
\]
Here the nonvanishing is the classical Dirichlet theorem for all nonprincipal characters, including imprimitive ones (reducing to the primitive character only introduces nonzero Euler factors at \(1\)). To get the identity, first replace \(g_d(t)\) by \(\log|1-\rho e^{2\pi i t/d}|-\log(1-\rho)1_{\{t=0\}}\), \(0<\rho<1\). The cosine series and additive orthogonality leave the congruence classes \(m\equiv\pm u\bmod d\) with coefficient \(-d\rho^m/(2m)\). The constant correction is canceled by the sum of \(\psi\); evenness combines the two classes. Passing to \(\rho\uparrow1\) proves (4) by Abel convergence of the nonprincipal Dirichlet series. This order of operations, additive transform before the unit-group sum, is why the composite-modulus imprimitive characters cause no missing eigenvalues here. Compare the classical [Franz independence lemma](https://doi.org/10.1515/crll.1935.173.245) for products at all roots of unity with generator exponents and zero total exponents. We use a local coefficient form of that argument.

Once denominators match, equality of laws implies that the logarithm of the absolute ratio
\[
 Q(\chi)=\sum_{x\ne0} f(x)\,\log|1-\chi(x)|_{\rm act}
\]
is identically zero. The subscript means zero when \(\chi(x)=1\), not an evaluation of \(\log0\). Let \(F(x)=(f(x)+f(-x))/2\); evenness of the log function allows replacing \(f\) by \(F\). Each factor's endpoint step and start step generate the same \(H\), so \(\sum_{x:H(x)=H}F(x)=0\) for each \(H\).

If \(F\ne0\), choose an inclusion-maximal cyclic \(H\) with some \(F(x)\ne0\) among its generators. Each summand in \(Q\) factors through \(\chi|_{H(x)}\), so its additive transform on the character group has support in \(H(x)\). A Fourier coefficient at a generator of \(H\) can therefore only use terms for \(H\) itself. Write \(h\) for a fixed generator and \(d=|H|\). The coefficients at \(a h\) for \(a\in(\mathbb Z/d)^\times\), after multiplying by the common nonzero normalization \(d\), are exactly
\[
 b(a)=\sum_{u\in(\mathbb Z/d)^\times}F(u h)\widehat g_d(a/u).
\]
Restriction from the character group to \(\widehat H\) has equal fibers, justifying the normalization. The matrix is a convolution on the multiplicative unit group. The vector \(F(uh)\) has zero sum and is even, so its only possible components are nonprincipal even characters. All their eigenvalues are nonzero by (4), whereas \(b=0\). This is a contradiction, proving the second test. For small \(d\) where no such character exists, the even zero-sum subspace is already zero.

### Phase survives only as a translation

After the first two tests the ratio of Fourier values is, by \((1-z)/(1-z^{-1})=-z\),
\[
 \chi(B)\prod_{\substack{H\ {\rm cyclic}\\\chi|_H\ne1}}(-1)^{\sigma_H},
 \qquad
 \sigma_H=\sum_{\substack{\{x,-x\},\,x\ne-x\\H(x)=H}} f(x).
 \tag{5}
\]
The factor \(\chi(f(x)x)\) also equals one for inactive pairs. The absence of all signs in (5) is important for even, noncyclic groups. Fix a generator \(h\) of \(H\) of order \(d>2\), and form the product in \((\mathbb Z/d)^\times\)
\[
 \prod_{u\in(\mathbb Z/d)^\times}u^{f(uh)}
 = W_H/W'_H\bmod d =1 .
 \tag{6}
\]
The first equality follows factor-by-factor from the endpoint multiplier \(u\mapsto L_i u\); all denominators here are units. Antisymmetry of \(f\) makes the left side \((-1)^{\sigma_H}\). Since \(d>2\), it follows that \(\sigma_H\) is even. For \(d=2\) there are no distinct opposite pairs. Consequently (5) is \(\chi(B)\) at all characters, equal to one identically exactly when \(B=0\). This proves necessity and sufficiency of (2).

For bit complexity, to test whether \(y\in H(x)\) solve the single-scalar congruences \(y_j=t x_j\bmod n_j\) in the given coordinates. Each becomes one residue class for \(t\) by a gcd and modular inverse, or it is impossible; combine the classes by generalized CRT. This or two membership tests for equality of subgroups suffices to form all keys for \(W_H\), without discrete logarithms, enumerating generators or factoring the moduli. Orders are lcms of the coordinate orders. Sparse dictionary operations, integer products of supplied lengths, and group additions complete (2). The analytic transform in the proof does not entail any numerical precision cost in the test.

## 3. Factorization-free closure of cyclic Fourier supports

Work in \(\mathbb Z/N\mathbb Z\), \(N\ge2\). For each factor set
\[
 C_i=\gcd(N,c_i),\qquad D_i=\gcd(N,L_i c_i),\qquad C_i\mid D_i .
\]
Treat gcds as positive even for zero or negative steps. A character of order \(d\mid N\) is live precisely when it satisfies every rule
\[
      d\mid D_i\quad\Longrightarrow\quad d\mid C_i .
 \tag{7}
\]
Indeed otherwise the factor has active denominator and zero numerator. The conclusion only concerns vanishing, so starts do not enter. Given any divisor cap \(m\mid N\), a greatest live divisor \(R(m)\) below it is obtained as follows. Start at \(g=m\); whenever \(g\mid D_i\) but \(g\nmid C_i\), replace \(g\) by \(\gcd(g,C_i)\). At any stage all live divisors of \(m\) still divide \(g\), by the implication just used. At termination \(g\) itself is live. This proves the rule and order independence; there are at most \(\min(m_{\rm rules},\lfloor\log_2 N\rfloor)\) strict updates since no rule can cause two strict updates. No list of the divisors is used.

The live orders of one law are contained in the other law's live orders exactly when \(R(D'_i)\mid C'_i\) for every rule of the other law. If this fails, \(R(D'_i)\) is already a witness conductor. Test both directions for equality. The greatest live order \(P=R(N)\) is the least positive period of the law: a shift \(x\) preserves all nonzero Fourier values if and only if every live order divides \(x\). Since \(P\) is itself live and all live orders divide it, this condition is \(P\mid x\). Equivalently the law is the reduction modulo \(P\) with uniform lifts within each residue class. It has subgroup Fourier support if and only if every divisor of \(P\) is live, tested by \(\gcd(P,D_i)\mid C_i\) for all \(i\). In that case its reduction to \(\mathbb Z/P\mathbb Z\) has full spectrum. If two subgroup supports agree, their reduction to the common period preserves equality and the length list; apply Theorem A there (with \(P=1\) trivial).

Set-theoretically, live order families are exactly the lcm-closed divisor families containing \(1\) if the number of factors is unrestricted. Every rule has this property. Conversely for each missing \(m\) forbid it by using \(D=m\), \(C=\operatorname{lcm}\{d\mid m:d\text{ in the family}\}\); the latter is in the family and is a proper divisor of \(m\). Such a rule is realized by stride \(C\) and length \(D/C\). This converse need not produce a short list. For squarefree \(N\), the compact rules (7) are dual-Horn clauses on included primes, with the empty set always live. For example each \(p\mid D_i/C_i\) gives the clause that including \(p\) forces inclusion of at least one prime outside \(D_i\). The gcd iteration is a divisor version of implication closure, related to [Dowling–Gallier's Horn satisfiability algorithms](https://doi.org/10.1016/0743-1066(84)90014-1) by complementing inclusion bits, but it needs no factorization and also works at repeated prime powers.

## 4. Counting frontier

The characteristic function of the live-order set has the exact expression
\[
   1_{\rm live}(d)=\prod_i
      \left(1-1_{\{d\mid D_i\}}+1_{\{d\mid C_i\}}\right).
 \tag{8}
\]
Represent its expansion as a dictionary of signed coefficients of \(1_{\{d\mid M\}}\). The initial entry is \(M=N\) with coefficient one. Multiplication by one more factor keeps the entry and adds two signed gcd entries; merge duplicates. Every key is in the meet-closure of the supplied divisor caps. For a cap \(K\mid N\), the exact number of live characters whose order divides \(K\) is obtained from the final dictionary \((w_M)_M\) as \(\sum_M w_M\gcd(K,M)\), using \(\sum_{d\mid B}\phi(d)=B\). If the meet-closure has size \(S\), the algorithm uses \(O(m_{\rm rules}S)\) gcd and coefficient updates with polynomial bit cost per update; \(\log|w_M|=O(m_{\rm rules})\) when nonzero. In particular this counts characters in bit polynomial time under a polynomial meet-size promise, without factoring, even if there are exponentially many individual orders. For nested caps, the meet-closure is just the set of supplied caps and \(N\).

To prove the hardness results, start with the number of vertex covers of a graph on \(n\) vertices, already \(\#\mathsf P\)-complete for bipartite input by [Provan–Ball](https://doi.org/10.1137/0212053). Take distinct odd primes \(p_i\), one per vertex, and set \(N=2\prod_i p_i\). For each edge \(\{i,j\}\) use length \(2\), stride \(C=N/(2p_i p_j)\), so its cap is \(D=2C\). All odd-order conductors are live. An even conductor is live if and only if its set of included vertex primes is a vertex cover: the rule on an edge forbids precisely a conductor divisible by \(2\) but missing both of that edge's primes. Thus the number of distinct live orders is \(2^n+\#\mathrm{VC}\). The number of live individual characters is
\[
 \prod_i p_i+\sum_{S\ {\rm vertex\ cover}}\prod_{i\in S}(p_i-1).
 \tag{9}
\]
The weight \(\phi(2)=1\) does not affect the active sum. Membership of each counting problem in \(\#\mathsf P\) follows by guessing the binary divisor \(d\) or character index \(k\), checking the range, and applying (7) to \(d\) or \(N/\gcd(N,k)\). Each accepted object has one bit-string representation of the chosen fixed length.

For character-count hardness with squarefree \(N\), use several polynomial-size auxiliary odd primes \(\ell\) with product greater than \(2^n\). For a call modulo one \(\ell\), require \(p_i\equiv 2\bmod\ell\). These distinct odd primes can be constructed in deterministic polynomial time in \(n\): use another prime \(r>\!n+2\) different from \(\ell\), assign distinct nonzero \(p_i\bmod r\) different from \(2\bmod r\), and combine by CRT. The resulting reduced classes modulo \(\ell r\) are distinct, and the prime \(2\) is excluded. By [Linnik's least-prime theorem, as in Xylouris's work](https://arxiv.org/abs/0906.2749), each has a prime of size at most a fixed power of the polynomial-size modulus times an absolute constant. Incremental search and trial division are therefore polynomial in \(n\). The needed polynomial-size collection of auxiliary primes, and \(r\), may also be found by sieving, using the usual prime-counting bound \(p_j=O(j\log(2j))\). For (9) every cover weight is now \(1\bmod\ell\). Subtract the known \(\prod_i p_i\) and reconstruct the unweighted cover count by CRT from enough such calls. This uses Linnik only for the stronger squarefree character-count reduction, not for the support decision algorithms or the count of distinct orders.

## 5. Comparison and boundaries

The geometric-series factor and cyclotomic roots are classical. For sparse explicit product-law comparison, the [older prime-power cyclic test](https://github.com/mxym/math/blob/6e95f4e20c978e2d3fc2eb1f647211b3124c169d/research/euclidean-tensor-geometry/theoretical-cryptography/prime-power-progression-law-identity.md) separates one conductor at a time using distribution relations; its direct Fourier conjugate-log inverse need not be invertible at a general composite conductor. Theorem A uses **all** nonzero Fourier values, not just primitive characters of the ambient exponent. It strips off one maximal cyclic subgroup at a time after the additive transform, then uses (4) on its unit group. The per-subgroup integer length product also enforces phase parity via (6); neither the transform itself nor Galois norms are numerically evaluated. This gives a sparse exact signature under the full-spectrum restriction on arbitrary finite abelian groups. Theorem B does not claim polynomial full identity with arbitrary zero patterns, nor a counting approximation hardness or constant-modulus hardness. The rank-count obstruction is for a deliberately succinct, growing cyclic modulus. All examples and comparisons concern known finite probability models, with no implication for secret recovery, a deployed system or standard Ring-LWE.
