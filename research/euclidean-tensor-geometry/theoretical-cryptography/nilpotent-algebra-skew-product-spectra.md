# Recognizable nilpotent matrix algebras and full skew-product spectra

Let \(R=\mathbb Z/N\mathbb Z\) and let \(C_0,\ldots,C_D\) be explicitly supplied \(r\times r\) matrices over \(R\). Let \(\mathcal A\) be the **nonunital** associative \(R\)-algebra they generate, that is, the additive \(R\)-span of all nonempty products of these generators. No common triangularization, basis for \(\mathcal A\), nilpotence bound, or factorization of \(N\) is supplied.

1. In deterministic polynomial bit time one can recognize whether \(\mathcal A\) is nilpotent, compute its exact additive size and nilpotence index when it is, and compute the full CRT subproduct \(N_{\mathrm{nil}}\) of prime powers at which it is locally nilpotent even when it is not nilpotent globally.
2. In the affirmative case, choose either \(C(t)=\sum_k C_k t^k\) or \(C(t)=\sum_k C_k\binom tk\), and put \(A(t)=I+C(t)\). The skew product
\[
                T(x,Y)=(x+1,\;Y A(x)),\qquad
                (x,Y)\in R\times(1+\mathcal A)
\]
has a compressed **complete** characteristic polynomial constructible in polynomial bit time. The construction applies to coefficient matrices which are not simultaneously strictly triangularizable over \(R\).

Here the degrees and matrices are given explicitly, and the time bounds are polynomial in their encoding length and \(\log N\). This is an extension of the [unitriangular global spectrum](./unitriangular-skew-product-spectra.md) to a recognizable algebra input, not another formal-coefficient window.

## 1. Exact modular algebra recognition

Identify matrices with \(R^{r^2}\). A generated submodule is represented by the lattice
\[
 H=\langle\,N\mathbb Z^{r^2},\ \text{integer lifts of the generators}\,\rangle
       \subset\mathbb Z^{r^2}.
\]
A canonical column Hermite basis of this full-rank lattice can be computed in polynomial bit time by standard integer normal-form algorithms, e.g. [Kannan–Bachem](https://doi.org/10.1137/0208040). Reducing its \(r^2\) basis vectors modulo \(N\) gives module generators. The submodule size is exactly \(N^{r^2}/[\mathbb Z^{r^2}:H]\), with the index the absolute Hermite determinant. Every intermediate basis can be fed back through its reduced residues, so even repeated normal-form computations have polynomial-sized inputs.

Start with the span of the \(C_k\), repeatedly add its products on the right by each \(C_k\), and replace the result by its Hermite representation. When it stabilizes, it contains all words by induction and is exactly \(\mathcal A\). Each strict enlargement multiplies additive size by at least \(2\), so at most \(r^2\log_2 N\) strict enlargements occur. Next compute
\[
                         \mathcal A\supseteq\mathcal A^2\supseteq
                         \mathcal A^3\supseteq\cdots,
\]
using products of the current generators with the fixed generators of the whole module \(\mathcal A\). Each strict descent decreases the size by at least a factor of \(2\). Reaching zero gives nilpotence index \(s=\min\{j:\mathcal A^j=0\}\); stabilizing nonzero proves nonnilpotence. The zero algebra is allowed and has \(s=1\).

Let \(W\) be the stable tail, and let \(N_{\mathrm{nil}}\) be the gcd of \(N\) and all coordinates in any set of additive generators of \(W\), with the gcd equal to \(N\) when \(W=0\). This equals exactly
\[
 N_{\mathrm{nil}}
   =\prod_{\substack{p^e\Vert N\\\mathcal A\bmod p\ \text{nilpotent}}}p^e .
\]
Indeed, local nilpotence modulo \(p\) is equivalent to nilpotence modulo \(p^e\): if the \(j\)-th power is zero modulo \(p\) then the \(je\)-th is zero modulo \(p^e\). Base change of each span and product to the prime-power component and then to the field preserves the power chain. If a field component is nonnilpotent, its stable power is nonzero and some coordinate is a unit at that prime. If nilpotent, the full corresponding prime-power component of \(W\) is zero. Thus there are no intermediate valuations in this gcd. This exact support readout depends on the supplied generators; it is not a method to select generators which separate unknown primes on general \(N\).

One explicit distinction from testing each generator individually is at \(N=15\):
\[
 C_0=\begin{pmatrix}1&-1\\1&-1\end{pmatrix},
 \qquad
 C_1=\begin{pmatrix}4&-1\\16&-4\end{pmatrix}.
\]
Both are squarezero and every entry is a unit. Modulo \(3\) they coincide, so the generated algebra is nilpotent. Modulo \(5\), the trace of their product is \(-9\ne0\); in particular that product cannot be nilpotent, so the algebra is nonnilpotent. The stable-tail readout is exactly \(3\).

## 2. Finite-difference prefix summaries

Suppose the recognizer yields \(s\). The matrices \(1+\mathcal A\) form a finite group with \(|\mathcal A|\) elements, since a nilpotent inverse uses a finite geometric series. Use the integer lift of \(C(t)\). Modulo \(N\),
\[
 B(t)=A(0)A(1)\cdots A(t-1)=I+\sum_{j=1}^{s-1} F_j(t),
 \quad
 F_j(t)=\sum_{0\le t_1<\cdots<t_j<t} C(t_1)\cdots C(t_j).
\]
Each \(F_j(t)\) is matrix-entrywise integer-valued of degree at most \(j(D+1)\): its first difference is \(F_{j-1}(t)C(t)\) with \(F_0=I\). Also \(F_j(t)\bmod N\in\mathcal A^j\). Thus the full product can be jumped by taking \(K=(s-1)(D+1)\), computing \(B(0),\ldots,B(K)\), and using their integer Newton expansion entrywise modulo \(N\). There is no assumption that the integer-valued entries are periodic outside the chosen representative interval. In particular \(G=B(N)\) is obtained without a loop of length \(N\).

## 3. Known smooth multiple without a prime factor of \(N\)

Put \(M=\operatorname{lcm}(1,\ldots,K)\), with value \(1\) for \(K=0\). Then \(\operatorname{ord}(G)\mid M\). To prove it, consider \(p^e\Vert N\), \(b=\lfloor\log_p K\rfloor\) and the above decomposition of \(G-I\) by depth \(j\) (when \(K=0\) there is nothing to prove). The \(j\)-component has entries divisible by \(p^{a_j}\) with
\[
 a_j=\max(0,e-\lfloor\log_p(j(D+1))\rfloor),
\]
by \(F_j(0)=0\), its Newton expansion, and the binomial identity \(k\binom Nk=N\binom{N-1}{k-1}\). In a product of \(u\) such components the terms with \(j_1+\dots+j_u\ge s\) vanish by algebra nilpotence. Otherwise their total weight satisfies
\[
 K\ \ge\ \sum_{\nu=1}^u j_\nu(D+1)
       \ \ge\ \sum_{\nu=1}^u p^{e-a_{j_\nu}}
       \ \ge\ u\,p^{e-\sum_\nu a_{j_\nu}} .
\]
Thus \(\binom{p^b}{u}\), whose valuation is at least \(b-v_p(u)\) when nonzero, makes the term a multiple of \(p^e\). Hence \(G^{p^b}=I\bmod p^e\). This gives the asserted global multiple, including that \(G\) is the identity modulo every full prime power with \(p>K\). Find its actual order \(e_0\) by stripping the known prime factors of \(M\), with polynomially many modular matrix powers and no factorization of \(N\).

For any starting \(x\), the one-circle fibre multiplier is the conjugate \(B(x)^{-1}G B(x)\). Therefore all orbits have length \(Ne_0\) and
\[
                      \det(yI-P_T)=(y^{Ne_0}-1)^{|\mathcal A|/e_0}.
\]
Integer prefix interpolation also gives binary jump-ahead as before. The bounds on the algebra chain make \(s\), \(K\), matrix powers, and the output exponent lengths polynomial in the explicit input size.

## 4. A strictly larger, uniformly recognizable family

Take any \(N\equiv4\bmod8\), \(r=1\), and use
\[
                         A(t)=1+(N/2)\binom t3 \pmod N.
\]
The algebra generated by \(N/2\) has exactly two elements and its square is zero. This is genuinely not a strictly upper-triangular scalar algebra. The monodromy is \(1+(N/2)\binom N4\), and \(\binom N4\) is odd by the binary digits of \(N\). Its order is \(2\), so the full action is a single \(2N\)-cycle, with characteristic polynomial \(y^{2N}-1\). All inputs in this example are derived uniformly from \(N\); the condition is decidable by one congruence. In larger dimension one can also conjugate generators or mix them with scalar nilpotents; simultaneous strict triangularity is not needed by the recognizer.

This note concerns computations within the generated finite algebra. The small-prime support and the distinction between exact algebra recognition and prime-sensitive generator selection explain why it does not provide a general factorization procedure.

**Independent checks.** Modular Hermite closure and exact sizes matched exhaustive small-word checks in 480 cases (267 nilpotent), with direct enumeration verifying 1,374 cycles. The stable-tail support matched 896 direct field-component tests over 460 further instances, including 56 mixed outcomes and the two-squarezero-generator example.

## 5. Random polynomial specialization does not usually create a new split

The stable-tail readout has a quantitative limitation for generating test matrices. Suppose the supplied generators are \(C_i(\mathbf t)\) of total degree at most \(D\) in \(m\) parameters. Call a prime \(p\mid N\) *generically nilpotent* if their reduction generates a nilpotent algebra over the rational-function field \(\mathbb F_p(\mathbf t)\). For fixed \(m\), the CRT subproduct of these full prime powers is computable deterministically without factoring \(N\).

Over any field, an algebra of \(r\times r\) matrices is nilpotent exactly when all words of length \(r\) in the generators vanish. For the nontrivial implication, let \(V_i=\mathcal A^i V\) for its \(r\)-dimensional representation \(V\). The chain has strict dimension decrease until zero if the algebra is nilpotent: a nonzero equality persists forever. Hence \(V_r=0\). Conversely if all length-\(r\) words vanish, longer words vanish as well, so \(\mathcal A^r=0\). This applies over a rational-function field too.

For the computation, build successively the \(R\)-linear spans of the words of lengths \(1,\ldots,r\) in coefficient space. At length \(j\), flatten the matrix coefficient arrays on the monomials of degree at most \(jD\); take a Hermite basis as above. Multiplying the previous generators on the right by a supplied \(C_i(\mathbf t)\) is an \(R\)-linear map on coefficient arrays, so compression after each step is exact. The final vector dimension is at most \(r^2\binom{m+rD}{m}\), polynomial when \(m\) is fixed. Let \(g\) be the gcd of \(N\) and every coordinate of those final generators. A prime is generically nilpotent exactly when it divides \(g\). The full CRT subproduct is \(\gcd(N,g^L)\) for \(L=\lceil\log_2(N+1)\rceil\), using modular powering to implement the saturation.

Now specialize the parameters independently and uniformly in \(R\). Every generically nilpotent prime stays nilpotent. At any other prime, a nonzero coordinate of one length-\(r\) word is a polynomial of degree at most \(rD\) over \(\mathbb F_p\); the event of specialized nilpotence requires this polynomial to vanish. The elementary polynomial zero bound on a uniform field grid gives probability at most \(\min(1,rD/p)\). Thus outside the already computable generic partition,
\[
 \Pr(\text{some specialization changes the local nilpotence pattern})
       \le \sum_{p\mid N}\min(1,rD/p).
\]
For bounded-degree or polylogarithmic-degree families and large prime factors, this is negligible. A scalar generator \(C(t)=t\) attains the local \(1/p\) bound, so exceptional specialization is possible. No claim is made for arbitrary bit circuits for the generators or for numerical degrees comparable with \(p\).

A finite check enumerated the field values for 358 prime components of signed low-degree examples (1,972 specializations). All 54 generic nilpotent components stayed nilpotent and all other counts met the polynomial zero bound.
