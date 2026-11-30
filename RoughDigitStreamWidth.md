# Digit-stream width of dense rough sets and balanced semiprimes

This is a lower bound for **exact deterministic one-pass digit recognition**. It extends the sieve-and-residual-language argument for primes in Dubbe's automaticity paper to a class specified only by density and the absence of small prime factors. Balanced products of two distinct primes are one example.

## The model and result

Fix an integer base \(b\ge2\). An input is the \(n\)-digit base-\(b\) word of an integer in \([X/b,X)\), where \(X=b^n\); leading zero is not allowed. At each layer a deterministic program reads one digit and updates its state. The permutation of digit positions is fixed for the whole layer sequence, independent of the input; transitions may depend on the layer and on \(n\). A program recognizes a set \(S_X\) if its final decision is correct for every such input. At a specified cut, its width is the number of states reachable there from some valid input.

**Theorem.** Fix \(\eta,A,c>0\). Suppose
\[
 S_X\subset[X/b,X)\cap\mathbb Z,\qquad
 |S_X|\ge c X(\log X)^{-A},
 \qquad
 P^-(u)>X^\eta\ \text{ for every }u\in S_X,
 \tag{1}
\]
where \(P^-(u)\) is the least prime factor. There exists a constant \(D>0\), depending at most on the fixed parameters, with the following property for sufficiently large \(n\). Put
\[
 K=\lceil\log\log X\rceil,\qquad
 m=\left\lceil \frac{D K^2\log(K+2)}{\log b}\right\rceil.
 \tag{2}
\]
If the final \(m\) queried digit positions form a contiguous block in the positional expansion, the width after the first \(n-m\) reads is at least
\[
 X\exp\!\bigl(-O_{A,c,b,\eta}((\log\log X)^2\log\log\log X)\bigr).
 \tag{3}
\]
The order within the block and within its complement can be arbitrary and fixed. In particular (3) holds in both most-significant-first and least-significant-first order, even when the transitions are nonuniform in the length. In those orders it also lower-bounds the total number of states of an ordinary deterministic finite automaton that is correct at length \(n\).

**Corollary.** For each fixed \(R>1\), (3) applies to recognizing the set of integers \(pq\) of length \(n\) with distinct primes \(p<q\le Rp\). In bit terms the width bound is \(n\log_2 b-O_{b,R}((\log n)^2\log\log n)\) bits of deterministic state at the cut.

## 1. Residual sets at the cut

Index digit positions by \(0,\ldots,n-1\) from the least significant side. Suppose the unread block is \(j,\ldots,j+m-1\), and put \(Y=b^m\). A complement assignment has value \(w\), obtained by setting the block digits to zero. The completed integer is
\[
 w+b^j a,\qquad 0\le a<Y .
\]
The possible \(a\) are the same for all valid complement assignments: if the block includes the leading position, take \(Y/b\le a<Y\); otherwise allow all \(0\le a<Y\), and require the leading digit in the complement assignment to be nonzero. Distinct assignments have distinct \(w\), and there are at most \(X/Y\) of them.

For such a \(w\), let \(A_w\) denote the set of legal \(a\) for which \(w+b^j a\in S_X\). Whatever the order within the final block, reading the same legal completion from the same state must give the same decision, so different \(A_w\) require different states at the cut. Also \(\sum_w |A_w|=|S_X|\). We upper-bound the contribution of any equivalence class of equal residual sets containing at least \(K\) rows.

## 2. Sieve bound for a repeated nonempty row

Choose \(K\) distinct offsets \(w_1,\ldots,w_K\) from a class with a common nonempty residual set \(A\). Each \(a\in A\) yields \(K\) members of \(S_X\) and hence avoids, for every prime up to the roughness cutoff, all roots of the forms \(w_i+b^j a\). Let \(\omega(p)\) be the number of distinct forbidden residues at the prime \(p\), and set
\[
 \Delta=b\prod_{i<h}|w_i-w_h|,\qquad Z=K^2\log X.
\]
For \(p\nmid b\), each form has one root, so \(1\le\omega(p)\le K\), and roots collide only if \(p\mid w_i-w_h\). At a prime \(p\mid b\), if \(j=0\) the slope is a unit and the offsets are all multiples of \(b^m\), so there is one forbidden residue. If \(j>0\) the forms are constant modulo \(p\). Nonemptiness of \(A\) then forces every \(w_i\) to be nonzero modulo \(p\) (as \(p\le X^\eta\) for large \(X\)); here \(\omega(p)=0\). Consequently \(\omega(p)=K\) except possibly at prime divisors of \(\Delta\), and always \(\omega(p)\le K\). At \(p\le K\) nonemptiness forces \(\omega(p)<p\) because these primes are among those excluded by (1); at \(p>K\) it is automatic.

Consider the singular product
\[
 \mathfrak S=\prod_p(1-\omega(p)/p)(1-1/p)^{-K}.
\]
Its factors at \(p\le Z\) are at most \((1-1/p)^{1-K}\) except at primes dividing \(b\), for which a factor of at most \((1-1/p)^{-1}\) is additional. Mertens' prime product bound gives \(O_b((C_1\log Z)^{K-1})\) for this part with an absolute \(C_1\). For \(p>Z\) not dividing \(\Delta\) the factor is at most \(1\), by \(1-K/p\le (1-1/p)^K\). For the other primes \(p>Z\) it is at most \(\exp(2K/p)\). Since \(\log|\Delta|\le \log b+\binom K2\log X\le Z\) for large \(X\),
\[
 \sum_{\substack{p>Z\\p\mid \Delta}}\frac1p
 \le \frac{\log|\Delta|}{Z\log Z}
 \le\frac1{\log Z}.
\]
Since \(K=\lceil\log\log X\rceil\), their combined factor is bounded. This proves
\[
 \mathfrak S\ll_b (C_1\log Z)^{K-1}.
 \tag{4}
\]

Now apply [Dubbe, *Explicit bounds for prime \(k\)-tuplets*, Theorem 2](https://arxiv.org/html/2409.04261v1). It is an upper bound for a set sifted by arbitrary forbidden residue sets, under \(\omega(p)<p\) for all primes and \(\omega(p)=K\) except at finitely many primes, not a claim that the forms here are prime. With \(z=\sqrt{2Y/3}\), the counting range \([1,Y]\) and \(\log Y\ge 2r_K\), it gives
\[
 |A|\le 2^{K+1}K!\,\mathfrak S\,\frac{Y}{(\log Y)^K},
 \qquad r_K=5.961\cdot 10^{14} K^2\log K .
 \tag{5}
\]
For the input range \(0\le a<Y\), translate to \(1\le a+1\le Y\); this does not change any \(\omega(p)\). A restriction of that interval due to the leading digit only reduces the count. The prime range through \(z\) is permitted by (1): \(\log Y=O(K^2\log(K+2))=o(\log X)\), so \(z<X^\eta\). The logarithm threshold in (5) holds by taking \(D\) fixed and sufficiently large in (2).

In detail, \(\log Z=\log\log X+2\log K=O(K)\). Equations (4)–(5) and \(K!\le K^K\) give
\[
 |A|\ \ll_b\ Y\left(\frac{C_2K^2}{\log Y}\right)^K
\]
for an absolute \(C_2\) (with constants adjusted to cover small \(K\)). Taking \(D\) larger again, uniformly in the offsets the right side is \(O_b(Y e^{-(A+4)K})\), which is at most \(Y(\log X)^{-A-3}\) for all sufficiently large \(X\).

## 3. Counting the distinct rows and the semiprime example

The total contribution to \(\sum_w |A_w|\) from classes of size at least \(K\), including any empty class, is at most
\[
 (X/Y)Y(\log X)^{-A-3}=X(\log X)^{-A-3}.
\]
By (1), the other classes account for at least \(\tfrac12 cX(\log X)^{-A}\) for large \(X\). Each of those classes contributes at most \(KY\) because it has fewer than \(K\) rows, each of size at most \(Y\). Thus the number of distinct residual sets is at least \(cX/(2KY(\log X)^A)\). The exponent \(\log Y+O(\log K+A\log\log X)\) lost from \(\log X\) is \(O((\log\log X)^2\log\log\log X)\) by (2). This proves the claimed lower bound at the cut.

For balanced semiprimes, \(pq\ge X/b\) and \(q\le Rp\) imply \(p\ge\sqrt{X/(bR)}\), so (1)'s roughness holds for any fixed \(\eta<1/2\) once \(X\) is large. To prove the lower bound on cardinality, pick \(t\) with \(1/b<t^2<1\) and fixed, disjoint real subintervals of a sufficiently small neighborhood of \(t\), the lower one below the upper one. Every product of a number in the lower scaled interval and a number in the upper scaled interval then lies in \([X/b,X)\), and every factor ratio is \(<R\). By the prime number theorem each scaled interval, of length a positive constant times \(\sqrt X\), contributes \(\gg_{b,R}\sqrt X/\log X\) primes. Distinct pairs give distinct products by the fundamental theorem of arithmetic and the two disjoint intervals. Thus \(|S_X|\gg_{b,R}X/(\log X)^2\).

## Scope and attribution

[Shallit](https://www.numdam.org/article/JTNB_1996__8_2_347_0.pdf) established a quantitative digit-automaton lower bound for primes. [Dubbe's prime automaticity result](https://doi.org/10.1016/j.tcs.2025.115480), with its [author version](https://arxiv.org/html/2409.04314v1), achieves the lower-bound scale of (3) for primes using repeated suffix languages and the growing-dimension large sieve. This note uses that method and the same sieve estimate. Its extension is the density-plus-roughness formulation, application to balanced squarefree semiprimes, and the direct width statement for fixed orders whose final set of positions is a contiguous block, including internal blocks. The sieve rejects only small prime divisors; no statement about new prime-tuple existence is needed. The directly compared results did not state this extension.

The theorem does not cover arbitrary scattered final positions, adaptive digit order, randomization, multiple passes, circuits, or unrestricted models of computation. It is only a lower bound for the stated exact recognition problem.
