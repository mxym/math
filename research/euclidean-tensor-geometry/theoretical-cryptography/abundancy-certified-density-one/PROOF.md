# Exact abundancy comparisons on a density-one set, and the thin support of the reduction queries

Write \(I(n)=\sigma(n)/n\), \(L(n)=\max(2,1+\lfloor\log_2 n\rfloor)\). The decision predicate of ordinary abundance is \(I(n)>2\). The input to the partial procedure below is just the binary integer \(n\) and a positive rational comparison threshold \(\tau\); the specialization \(\tau=2\) has only \(n\) as input.

**Theorem.** There is a deterministic bit-polynomial, no-error partial algorithm for \(I(n)>\tau\). It outputs yes, no, or abstains. For every sufficiently large integer \(X\),
\[
 \sup_{\tau\in\mathbb Q_{>0}} \frac{1}{X}
 \#\{X\le n<2X:\ \text{the algorithm abstains at threshold }\tau\}
       \ll \frac{1}{\log\log X}.
\]
The threshold in the supremum may depend on \(X\), but is common to the inputs in the block. There is no promise on the number of distinct primes, or on the numerator or numerical denominator of \(\tau\). The exponent of the bit-polynomial running time is absolute. For this particular interval certificate, the order \(1/\log\log X\) is sharp uniformly over thresholds (not asserted at threshold \(2\)).

**Scope.** This is an actual algorithm on natural-density input, not a worst-case algorithm for abundance or a complete factorization algorithm. Shunia's deterministic reduction [S] uses abundance queries on a polynomial-time recognizable set of natural density zero. At dyadic magnitude \(X\) that ambient set can be chosen to have at most \(X^{1-1/A+o(1)}\) elements for any fixed rational \(A>8\); the actual fixed construction uses at most \(\exp(O(\sqrt{\log X}))\) distinct nontrivial query integers in the block. Consequently, even a guaranteed correct density-one partial abundance procedure cannot be substituted blindly for the decision oracle in that reduction.

## 1. The exact rational envelope

Set \(Y=L(n)^2\). Strip all prime powers with prime base at most \(Y\), writing \(n=sr\), \((s,r)=1\). Let \(a=I(s)\), computed exactly. Use \(b=a\) if \(r=1\) and otherwise use
\[
 b=a(1+1/Y)^{L(n)}.
\]
Then \(a\le I(n)\le b\). The lower inequality is strict if \(r>1\). Indeed, each distinct prime in \(r\) contributes a factor at most \((1-1/p)^{-1}\le 1+1/Y\), and there are at most \(L(n)\) such primes. If \(a>\tau\), or \(a=\tau\) and \(r>1\), answer yes. If \(b\le\tau\), answer no. Otherwise abstain. In the last case
\[
   |\log I(n)-\log\tau|\le L(n)\log(1+1/Y)\le 1/L(n).       \tag{1}
\]
The procedure need not evaluate logarithms. It uses at most \(Y+L(n)\) integer trial divisions (try integers in increasing order, exhausting each one that divides; any divisor so found is prime). Exact powers and coefficient products have at most \(O(L(n)\log L(n))\) bits. Rational comparisons by cross multiplication have polynomial cost in these lengths and the threshold bit length. With schoolbook arithmetic, one explicit bound is \(O(L^4+(L\log L+H_\tau)^2)\) bit operations, where \(H_\tau\) is the total bit length of the threshold numerator and denominator. No factor of \(r\) or oracle is used.

## 2. An elementary empirical concentration estimate

We will prove
\[
  \sup_{t\in\mathbb R}\frac{1}{X}
  \#\{X\le n<2X:\ \log I(n)\in[t,t+H]\}
       \ll \frac1{\log B},
 \qquad B=\lfloor\log_2 X\rfloor,\qquad H=B^{-1/4}.        \tag{2}
\]
This suffices because the width in (1), doubled, is at most \(H\) for large \(X\).

For a prime \(p\) put \(f_p(e)=\log I(p^e)\) for \(e\ge0\); in particular \(f_p(0)=0\) and \(f_p(1)=\log(1+1/p)\). All \(f_p(e)\) are between \(0\) and \(2/p\). Let \(U=\lfloor B^{1/2}\rfloor\) and \(W=\lfloor B^{1/9}\rfloor\). For uniform \(n\) in this block the tail from primes \(p>U\) is nonnegative with expectation at most
\[
  \sum_{p>U}\frac2p\,\frac{\lfloor 2X/p\rfloor}{X}
    \le 4\sum_{k>U}k^{-2}=O(B^{-1/2}).
\]
Hence the tail exceeds \(H\) with probability \(O(B^{-1/4})\). We may estimate the concentration of the remaining sum in intervals of length \(2H\), adding that error.

For \(p\le U\), cap \(v_p(n)\) at the smallest \(e_p\) with \(p^{e_p}\ge B^4\). The caps change the sum on probability at most \(2U/B^4\), and the product \(D=\prod_{p\le U}p^{e_p}\) has \(\log D=O(U\log B)=o(B)\). The distribution of \(n\bmod D\) differs in total variation from uniform by at most \(D/X\), by counting full periods. For a uniform residue, the Chinese remainder theorem gives independently capped geometric valuations: an uncapped \(V_p\) has \(\Pr(V_p\ge j)=p^{-j}\). Lifting from these caps to the independent uncapped variables costs at most \(U/B^4\) by the same union bound.

It remains to bound the concentration of \(\sum_{p\le U} f_p(V_p)\) in an interval of length \(2H\). Condition first on all \(V_p\) for \(W<p\le U\). Among \(p\le W\), let \(E=\{p:V_p\ge2\}\), and condition on \(E\) and its exact valuations. Outside \(E\), the variables are independent with values zero and one in the odds ratio \(1:1/p\). Thus a subset \(S\subseteq\{p\le W:p\notin E\}\) has conditional probability
\[
 \left(\prod_{p\le W,\ p\notin E}(1+1/p)^{-1}\right)
       \prod_{p\in S}\frac1p.                             \tag{3}
\]
The common conditional shift does not affect interval lengths.

For \(p<q\le W\), \(f_p(1)-f_q(1)\ge 1/[W(W+1)]\), by integrating \(1/(t(t+1))\) between \(p\) and \(q\). This exceeds \(2H\) for all sufficiently large \(B\). Among nonempty subsets accepted by the interval, delete the largest prime. This map is injective: given the same remainder, different deleted primes would give a difference exceeding the interval length. For largest prime in \([2^j,2^{j+1})\), the sum of the weights \(\prod_{p\in S}1/p\) is thus at most
\[
     2^{-j}\prod_{p<2^{j+1}}(1+1/p).
\]
By Mertens' product estimate this is \(O((j+1)2^{-j})\). Summing over \(j\) and including the empty subset gives an absolute bound. Finally the expected prefactor in (3) is
\[
  \left(\prod_{p\le W}(1+1/p)^{-1}\right)
          \prod_{p\le W}(1+p^{-3})\ll \frac1{\log W}.
\]
The second product comes from \(\Pr(p\in E)=p^{-2}\) independently by prime. Putting back the three errors proves (2). This is a finite-block variant of the prime-deletion concentration method; it treats the genuine prime-power terms, not a replacement by the strongly additive function.

## 3. Sharpness for the envelope, not an algorithmic lower bound

Work on \(X=2^k\) and take \(\tau=1+1/(2Y)\), where \(Y=(k+1)^2\) is common to this whole block. On every \(Y\)-rough integer, \(r=n>1\), \(a=1<\tau\) and \(b\ge1+1/Y>\tau\). The certificate abstains. The proportion of such integers in this block is \((e^{-\gamma}+o(1))/\log Y\). Here an elementary sieve suffices: truncate inclusion-exclusion in adjacent odd and even degrees of order \(32\log\log Y\). In either the independent model or the main terms of the integer counts the difference between consecutive truncations in degree \(j\) is at most
\[
 \frac{(\sum_{p\le Y}1/p)^j}{j!}\ll(\log Y)^{-2}
\]
by Mertens and \(j!\ge (j/e)^j\). Each divisibility count in the block differs from \(X/d\) by at most one, and the number of included terms is \(\exp(O(\log Y\log\log Y))=X^{o(1)}\). Mertens then evaluates the product. This gives the claimed sharp order for this certificate under a varying rational threshold. It gives no lower bound for other exact algorithms, nor for the fixed abundance threshold.

## 4. A recognizable sparse set containing the nontrivial oracle inputs

We use the specified construction of Shunia [S], not any statement about all possible factorizations-to-abundance reductions. For a nontrivial comparison at arithmetic input \(x\), [S, §2.4 and end of §5.3] produces \(z=mx_0\) with \(x_0\le x\), \(\log z=\Theta_c((\log x)^2)\), and every prime in the explicit multiplier \(m\) at most \(O((\log x)^{16})\). The parameter \(c\) can be fixed once and for all, and finitely many small cases handled directly. Trivial comparisons do not need oracle calls. Binary searches in [S, Algorithm 4 and §5.3] use thresholds at most \(x^2\), with \(x\) the relevant power of the original integer in Algorithm 4.

Fix a rational \(A>8\). A cutoff \(L^A\) in a comparison with integers means its exact floor; for \(A=a/b\) this requires only the integer \(b\)-th root of \(L^a\), with \(a,b\) fixed. For \(n\ge2\) let \(s_A(n)\) be the product of the full prime powers of \(n\) with prime base at most \(L(n)^A\). Choose a fixed integer \(K\) large enough. Every sufficiently large nontrivial \(z\) in the specified construction belongs to
\[
 \mathcal R_{A,K}=\{n\ge2:\ L(n/s_A(n))^2\le K^2 L(n)\}.    \tag{4}
\]
Indeed, the support of \(m\) is below \(L(z)^A\) and \(z/s_A(z)\le x_0\), whose bit length is \(O(\sqrt{L(z)})\). The set is recognizable in time polynomial in \(L(n)\), by exact small-prime stripping and a comparison of integers.

Here is its count, for any fixed rational \(A>1\), and fixed \(K\ge2\):
\[
             \#(\mathcal R_{A,K}\cap [X,2X))=X^{1-1/A+o(1)}.              \tag{5}
\]
For the upper bound use \(Y_X=(\lfloor\log_2(2X)\rfloor+1)^A\), and for any \(n\) counted take \(s=s_A(n)\ge X\exp(-O_K(\sqrt{\log X}))=:J_X\). Counting all multiples of each eligible \(s\) costs at most \(2X/s\). For \(0<\alpha<1/A\),
\[
 \sum_{\substack{s\ge J_X\\ p\mid s\Rightarrow p\le Y_X}}\frac1s
 \le J_X^{-\alpha}\prod_{p\le Y_X}(1-p^{\alpha-1})^{-1}.
\]
The logarithm of this product is \(O_\alpha(\sum_{k\le Y_X} k^{\alpha-1})
=O_\alpha(Y_X^\alpha)=o(\log X)\). Taking the upper growth exponent and letting \(\alpha\) increase to \(1/A\) proves the bound. The lower bound concerns only the ambient set, not the actual queries. Put \(Y'=\lfloor(\lfloor\log_2 X\rfloor)^A\rfloor\) and \(k=\lfloor\log X/\log Y'\rfloor\). Choose \(k\) distinct primes in \([Y'/2,Y']\), all odd for large \(X\); their product is at most \(X\). Multiply by the least power of \(2\) placing the product in \([X,2X)\); this is injective by the odd part and stays within the cutoff \(L(n)^A\). Each resulting integer has \(n/s_A(n)=1\), so is in (4). The prime number theorem gives \(M\gg Y'/\log Y'\) available primes and \(\binom{M}{k}\ge(M/k)^k=X^{1-1/A-o(1)}\). This proves (5).

For the cardinality of the actual query image, fix the deterministic choices in the construction. When \(X\le z<2X\), the bound on \(\log z\) implies \(x\le\exp(O_c(\sqrt{\log X}))\). Counting all pairs \((x,h)\) with \(h\le x^2\) in this range already gives at most \(\exp(O_c(\sqrt{\log X}))\) queries. This is only an upper bound, and does not assert that the query image itself is recognizable efficiently. The somewhat larger set (4) is recognizable. One can explicitly modify the density-one algorithm to always abstain there (and on finitely many exceptional query integers); (5) leaves its \(O(1/\log\log X)\) failure estimate unchanged. Thus the density guarantee alone does not justify any of the nontrivial oracle answers in the specified reduction. It remains open here to resolve those inputs in worst-case polynomial time.

## Primary sources and distinction

* [S] J. M. Shunia, [Deterministic integer factorization from abundance decisions](https://arxiv.org/html/2611.34242v1), version 1 (2026), Theorems 1.1 and 1.2, §2.4, Algorithm 4 and the end of §5.3. We use its declared query construction and scope, not a new proof of the reduction.
* P. Erdős and I. Kátai, [On the concentration of distribution of additive functions](https://acta.bibl.u-szeged.hu/14725/1/math_041_fasc_003_004_295-305.pdf), Acta Sci. Math. 41 (1979), Lemma 1 and §5, explicitly noting the older result for \(\log(\sigma(n)/n)\). The weighted prime-deletion idea is established. The direct empirical bound here keeps the full geometric valuation law.
* R. de la Bretèche and G. Tenenbaum, [Sur la concentration de certaines fonctions additives](https://tenenb.perso.math.cnrs.fr/PPP/conc-fas.pdf), Corollary 1.5 and the discussion after Corollary 1.4, give effective analytic estimates for these distributions. The logarithmic concentration order is not itself a new analytic number theory result.
* The repository's earlier [bounded-support threshold comparison](https://api.github.com/repos/mxym/math/git/blobs/dce734940f89188e46276a597ae0ab483a236046) is for a bounded number of distinct primes and a bounded numerical threshold denominator with a coprimality condition. Our comparison can abstain; its guarantee is distributional without those promises. The separate squarefree critical-roughness theorem is about existence, not certification or the reduction's query distribution.

The finite replay checks the rational envelope, capped valuation independence, and the deletion assertion on small explicit sets. The limiting count estimates above are proved analytically, not inferred from the replay.
