# A uniform small circuit for the spectrum of a truncated Appell operator

**Result.** Given a binary integer \(N\ge2\) and an explicitly sparse integer polynomial \(g\) (binary exponents), one can construct, in deterministic polynomial bit time and without a factorization of \(N\), a division-free arithmetic circuit over \(R=\mathbb Z/N\mathbb Z\) for the entire characteristic polynomial of \(M+g(D)\) on \(R[X]/X^N\). Here \(M\) is multiplication by \(X\) and \(D\) is ordinary differentiation; \(D\) descends because \(N=0\) in \(R\). This is a compact polynomial identity, not a procedure for printing a potentially exponential list of coefficients. In particular it gives a bit-polynomial algorithm for evaluation at a specified scalar.

This is an application of existing **coefficientwise** congruences for weighted permutation cycle indicators, not a new prime-power congruence or a factoring algorithm. The important input distinction is that the support of \(g\) is explicitly listed; no support-enumeration oracle is assumed.

## 1. The polynomial and its local formulas

Put \(y=z-b_0\), where \(g(T)=b_0+\sum_{j=2}^N b_{j-1}T^{j-1}\). Missing coefficients are zero; terms of exponent at least \(N\) act as zero. Write \(P_N(y)\) for the characteristic polynomial of the centered operator \(M+g(D)-b_0 I\), in the variable \(y\). Then the characteristic polynomial of the original operator is \(P_N(z-b_0)\).

For every prime power \(p^e\Vert N\), the following are identities in \((\mathbb Z/p^e\mathbb Z)[y]\), **not just equalities of polynomial functions**:

| Local factor | Reduction of \(P_N(y)\) |
| --- | --- |
| \(p\) odd | \((y^p+b_{p-1})^{N/p}\) |
| \(p=2,\ e=1\) | \((y^2-b_1)^{N/2}\) |
| \(p=2,\ e\ge2\) | \(H(y)^{N/4}\), where \(H=y^4-6b_1 y^2-8b_2 y+3b_1^2-6b_3\) |

In the last row, \(H\) may be replaced by any polynomial congruent to it modulo \(4\). In particular the length-3 term \(b_2\) may be omitted.

**Identification with the cycle indicator.** Over \(\mathbb Z\), on a finite free module with basis \(1,X,\ldots,X^{n-1}\), take the usual lowering matrix for \(D\) and the raising matrix truncated at the top for \(M\). For fixed weights use the monic polynomials \(P_h(y)\) with \(P_0=1\) and
\[
 P_{h+1}=yP_h-\sum_{2\le j\le h+1}b_{j-1}(h)_{\underline{j-1}} P_{h-j+1}.
\]
Applied to the centered matrix and the vector \(1\), \(P_h\) gives \(X^h\) for \(h<n\), while \(P_n\) gives zero. This follows by induction from the action on \(X^h\), including its truncated raising term at \(h=n-1\). The vector is cyclic over \(\mathbb Z\) since the change between powers of the matrix on \(1\) and monomials is unit triangular. In that basis the matrix is companion to \(P_n\), hence its characteristic polynomial is \(P_n\). This argument does not require differentiation to descend to an integer polynomial quotient. The recurrence gives the formal exponential generating function
\[
 \sum_{n\ge0}P_n(y)\frac{u^n}{n!}
 =\exp\!\left(yu-\sum_{j\ge2} b_{j-1}\frac{u^j}{j}\right).
\]
Thus \(P_n=C_n(w_1,w_2,\ldots)\), where \(C_n\) is the unnormalized cycle indicator of \(S_n\) (sum over permutations, not average), with \(w_1=y,\;w_j=-b_{j-1}\).

**Odd primes.** Apply Proposition 1.1(3) of [Bellagh and Oulebsir, *Congruences for the cycle indicator of the symmetric group*](https://doi.org/10.46298/cm.10391), at remainder zero. For odd \(p\) its modulus has \(p\)-valuation \(v_p(N)\); its local binomial is \(w_1^p-w_p\). This gives the first row, including the plus sign in our convention.

**The prime 2.** Let \(q=2^e\). Modulo \(q\) the submodules spanned by monomials of degrees at least \(iq\) give an invariant filtration. Indeed \(D X^{iq}=0\) modulo \(q\), and \(M\) only raises degree. The successive quotients carry identical size-\(q\) matrices: raising is truncated at their top and the lowering coefficient \(iq+h\) reduces to \(h\). Thus \(P_N\equiv P_q^{N/q}\pmod q\).

For \(q=2\) use \(P_2=y^2-b_1\). For \(q=4\) the recurrence gives \(P_4=H\). For \(r\ge2\), Theorem 39 of [Kallat, *Universal Shift Congruences for Weighted Permutation Sequences*](https://arxiv.org/html/2610.15849v1) gives coefficientwise \(C_{2^{r+1}}\equiv C_{2^r}^2\bmod 2^{2r-1}\). Since \(2r-1\ge r+1\) and squaring polynomials congruent modulo \(2^r\) preserves congruence modulo \(2^{r+1}\), induction gives \(P_{2^e}\equiv H^{2^{e-2}}\bmod 2^e\) for \(e\ge2\). This proves the third row. The same squaring argument gives the asserted freedom in \(H\bmod4\). A stronger statement about integer pointwise evaluations in that preprint must not be substituted for this polynomial identity.

## 2. Circuit construction, without factoring the unlisted cofactor

Combine entries having the same exponent, discard zero entries and exponents at least \(N\), and reduce weights modulo \(N\). Remove the exact power of \(2\) from \(N\) if it is even. For every explicitly present length \(j=(\text{exponent})+1\), test whether \(j\) is an odd prime, \(j\mid N\), and \(b_{j-1}\not\equiv0\bmod j\). Deterministic polynomial-time primality testing suffices (e.g. [Agrawal, Kayal and Saxena](https://doi.org/10.4007/annals.2004.160.781)). For each such \(j\) strip and record \(j^{v_j(N)}\) by repeated division. No primality testing or trial division over an interval is involved.

Let \(U\) be the remaining odd cofactor, possibly \(1\). For each \(p^e\Vert U\), either the length \(p\) is absent, or \(p\mid b_{p-1}\). In the latter case, raising congruent polynomials modulo \(p\) to the power \(p^{e-1}\) gives a congruence modulo \(p^e\) (binomial theorem, iterated); \(p^{e-1}\mid N/p\). The first row therefore gives \(P_N=y^N\bmod U\), even though the factorization of \(U\) is never computed.

Use the appropriate row on the recorded prime powers and \(y^N\) on \(U\), omitting moduli \(1\). Combine the outputs with constant CRT idempotents computed by the extended Euclidean algorithm. The result is a single circuit over \(R\): powers are binary repeated squaring, all constants can be reduced modulo \(N\), and the CRT combination is a sum of products. If \(s\) is the number of listed lengths, the circuit has \(O((s+1)\log N)\) gates. Reading the sparse input, deterministic primality tests, arithmetic and construction take polynomial time in the total bit length. Reduction of every gate modulo \(N\) gives polynomial bit cost for a scalar evaluation. No claim is made about extracting a specified coefficient of an arbitrary compressed circuit in bit-polynomial time.

## 3. Exact content of the difference from the shift

Let \(I=\gcd(N,\text{all coefficients of }P_N(y)-y^N)\), with \(I=N\) if the polynomial difference is zero modulo \(N\). For \(p^e\Vert N\):
- If \(p\nmid b_{p-1}\), then \(v_p(I)=0\): the constant term of \(P_N\) modulo \(p\) is a unit in each applicable row.
- If \(p\mid b_{p-1}\), then \(v_p(I)=e\), except when \(p=2,\ e\ge2\), and \(b_3\) is odd. In that case \(v_2(I)=e-1\).

Indeed the inactive odd case was proved above, and the \(e=1\) binary case follows from the second row. If \(e\ge2\) and \(b_1\) is even, \(H\equiv y^4+2b_3\bmod4\). For \(b_3\) even this yields the baseline; for \(b_3\) odd, raising to \(N/4\), an odd multiple of \(2^{e-2}\), makes all differences divisible by \(2^{e-1}\). The coefficient of \(y^{N-4}\) is \(2b_3(N/4)\bmod 2^e\), which has valuation exactly \(e-1\). This also handles \(N=4\).

Consequently, when all listed nontrivial lengths are coprime to \(N\), the entire spectrum polynomial is the baseline \(y^N\); indeed the centered operator is similar to \(M\) over \(R\), by cyclicity. A composite length other than \(4\) need not be screened for common factors: it never changes the local table in the presence or absence of other lengths. For odd \(N\) a nonbaseline spectrum requires an **explicit length already equal to a prime divisor** with nonzero weight modulo it. A succinct but implicit set of exponentially many lengths is a different input model. This explains what the constructed circuit does and does not buy: it evaluates these structured probes in polynomial time; it does not select an informative length from \(N\) alone or imply any general lower bound for factoring.

**Finite checks (not part of the proof).** In 204 small sparse cases with \(2\le N\le18\), traces of successive powers of the directly constructed integer matrix and Newton identities recovered the same entire polynomial as the Appell recurrence. In a second sample with \(2\le N\le96\), all 1,312 local prime-power comparisons for 760 sparse cases matched every coefficient of the table, including composite and nonsquarefree dimensions, signed weights, and the binary row. The content formula was also compared with the actual coefficient gcd.
