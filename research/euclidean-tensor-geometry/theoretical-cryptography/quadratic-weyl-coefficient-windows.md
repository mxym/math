# Almost output-linear end coefficients for quadratic Weyl spectra

Let \(N\ge3\) be odd, \(R=\mathbb Z/N\mathbb Z\), \(M\) be multiplication by \(X\) on \(R[X]/X^N\), and \(D=d/dX\). They satisfy \([D,M]=I\). For \(A,B,C\in R\) with \(A\) a unit, consider the homogeneous quadratic operator
\[
 T=A M^2+B(MD+DM)+C D^2,\qquad \Delta=B^2-AC.
\]
Write \(Q_N(y)=\det(yI-T)\) and \(L=\lceil\log_2(N+1)\rceil\). The coefficients \(A,B,C\) may be represented by \(L\)-bit residues.

**The result.** For any \(1\le K\le N\) given in binary, one can compute the two coefficient blocks
\[
 ([y^{N-k}]Q_N)_{0\le k\le K},\qquad
 ([y^j]Q_N)_{0\le j\le K}
\]
without a factorization of \(N\), in \(\widetilde O(KL)\) bit operations plus at most one \(L\)-bit deterministic primality test. The upper block alone uses no such large primality test. The main term is quasi-linear in the size of the explicit blocks (for fixed-width residues). In particular for \(K=\operatorname{poly}(L)\) these are true polynomial-bit algorithms. The bound is in the **numeric** precision \(K\), not in \(\log K\), and does not cover a binary-index query in the middle of the polynomial. No factorization-complexity improvement is claimed.

## 1. Local formula for every discriminant

Adjoin a formal \(\lambda\) with \(\lambda^2=\Delta\) in the free quadratic extension of \(R\). Set \(\mu=(B-\lambda)/A\) and \(W=M+\mu D\). Direct substitution, keeping both orders in the middle term, gives
\[
 T=A W^2+\lambda(WD+DW),\qquad [D,W]=I.
\]
The vectors \(W^j1\) for \(0\le j<N\) are unit triangular in the monomial basis. Also \(W^N=0\): the monic relation from the recurrence \(H_{j+1}=yH_j-\mu j H_{j-1}\) has coefficient at \(y^{N-2h}\) equal to \((-\mu)^h(N)_{\underline{2h}}/(2^h h!)\). For \(h>0\) the integer \((N-1)_{\underline{2h-1}}\) is divisible by \(h!\) and \(2\) is a unit. Thus all the nonleading coefficients vanish. The relation follows directly by applying \(H_j(W)\) to \(1\), which gives \(X^j\) below the truncation and zero at \(j=N\).

Since \(D W^j1=jW^{j-1}1\) and the upper two terms truncate, \(T\) is triangular with diagonal \(\lambda(2j+1)\). Hence \(Q_N(y)=\prod_{t=0}^{N-1}(y-\lambda t)\) over the extension, and actually over \(R\) after pairing opposite residues. No restriction on whether \(\Delta\) is a unit, square or nonsquare is needed.

For each odd \(p^e\Vert N\), put \(h=N/p\) and \(\epsilon=(\Delta\mid p)\), the Legendre symbol including zero. Then
\[
 Q_N(y)\equiv (y^p-\epsilon y)^h\bmod p^e
\]
coefficientwise. Indeed the product over a full block of \(p\) residues is \(y^p-\lambda^{p-1}y\bmod p\); this homogeneous identity also holds when \(\lambda\) is not a unit. For a \(p^s\)-block with \(s\ge2\), split \(t=r+kp^{s-1}\), \(0\le k<p\). Its product is the \(p\)-th power of the preceding block modulo \(p^s\): linear correction terms vanish by \(\sum k=0\bmod p\), and all higher corrections contain \(p^{2(s-1)}\). Induct, using the increase of precision by one power of \(p\) upon taking \(p\)-th powers of elements congruent modulo \(p^a\), \(a\ge1\). Finally \(\lambda^{p-1}=\Delta^{(p-1)/2}\equiv\epsilon\bmod p\), and \(p^{e-1}\mid h\) permits replacing it by \(\epsilon\) before taking the power. This is the same lifting principle as in the [fixed-discriminant note](./quadratic-weyl-mod4-split.md).

## 2. Make only the needed local coefficients

Set the known leading monic entry independently and consider only \(j<N\), or \(k>0\). Ignore all \(p\) with \(\epsilon=0\), which contribute only \(y^N\). For a remaining \(p\):
- From the top use exponents \(N-(p-1)r\) with weights \(\binom{h}{r}(-\epsilon)^r\).
- From the bottom use exponents \(h+(p-1)r\) with weights \(\binom{h}{r}(-\epsilon)^{h-r}\).

In both cases only \(0\le r\le h\) satisfying the requested cutoff are included. In particular the top requires only primes \(p\le K+1\); the bottom requires \(N/p\le K\).

Generate all primes \(\le K+1\) and strip their exact prime powers from \(N\), keeping the list and the remaining cofactor \(U\). It is not necessary to factor or test \(U\) for the upper block. For the lower block there can be **at most one additional prime** that matters. If \(p>K+1\) divides \(N\) and \(N/p\le K\), then \(p\) occurs to exponent one and no other prime \(>K+1\) divides \(N\), since it would divide \(N/p\). Thus \(U=p\). Conversely if \(U>1,\ N/U\le K\), and \(U\) is prime, it contributes to the lower block. Test \(U\) once only in that case. This argument does not infer that an untested cofactor is prime.

For each included exact prime power \(q=p^e\), lift each generated coefficient modulo \(q\) by the CRT idempotent \(E_q=(N/q)(N/q)^{-1}\bmod q\), where the inverse factor is represented as an integer and the product is taken modulo \(N\). Add the contributions at their specified indices. The grouped, unexamined part of \(N\) has zero residues at every requested nonmonic coefficient, so there is no need to decompose it or to enumerate CRT residues of its separate primes.

## 3. Bit cost and limitations

Small primes can be generated in quasi-linear time in \(K\) up to logarithms. To phrase this in a sequential bit model without assuming constant-cost random access, generate the multiples from \(a^2\) onward for \(2\le a\le\sqrt{K+1}\), sort their binary indices, and complement; there are \(O(K\log(K+1))\) records. Exact prime-power removal uses binary lifting on \(p^{2^b}\) and \(O(\log L)\) divisions per prime, with intermediates of \(O(L)\) bits. Standard fast integer multiplication, division and extended gcd each cost \(\widetilde O(L)\) at that size. The symbols may likewise be computed in quasi-linear bit time by [Brent and Zimmermann](https://arxiv.org/abs/1004.2091). An unconditional polynomial-time primality test is available for the one optional extra cofactor.

Generate each binomial stream cumulatively using \(\binom{h}{r+1}/\binom{h}{r}=(h-r)/(r+1)\), stopping before a zero numerator. Store the valuation as an integer and the unit part modulo \(q\); strip all powers of \(p\) before inverting the new unit denominator. Even if the output coefficient is currently zero modulo \(q\), retain the unit part and valuation, because later coefficients may be nonzero. Each update and each CRT lift costs \(\widetilde O(L)\) bits. Summing the number of terms over \(p\le K+1\) gives \(O(K\log(K+1))\) by the harmonic sum; any extra \(p\) contributes at most one nonmonic term. Contributions may be sorted by index and accumulated sequentially in the same soft bit bound. Explicitly writing the \(O(K)\) fixed-width residues costs \(O(KL)\).

For \(\Delta\) a unit, the first nonzero distance from the top is \(p_{\min}-1\) and the first nonzero degree from the bottom is \(N/p_{\max}\): at its own prime the former coefficient is \(-\epsilon N/p\) with valuation exactly \(e-1\), and the latter is \((-\epsilon)^{N/p}\), a unit. No CRT cancellation can erase a nonzero local coefficient. With nonunit \(\Delta\) the same reasoning uses the extrema only over primes not dividing \(\Delta\), if there are any. In particular for the fixed choice \(A=C=1,\ B=0\), the coefficient of \(y\) is nonzero exactly when the odd input \(N\) is prime. This explains why the bottom-window construction includes a primality test that the top-window construction does not require. It does not imply a computational lower bound.

**Independent finite check.** For 616 choices of odd dimension \(3\le N\le155\) and signed quadratic coefficients with \(A\) a unit, the parity blocks of the original monomial-basis matrix were evaluated by a tridiagonal continuant. The independent window construction matched all 306,080 explicit coefficient entries in 7,392 windows spanning both ends, including full-width windows, repeated prime powers and nonunit discriminants. These checks are not a proof of the asymptotic bound.
