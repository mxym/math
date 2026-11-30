# The cutoff and the output size in Hittmeir's rounded block lemma

Source: Markus Hittmeir, [*A time-space tradeoff for Lehman’s deterministic integer factorization method*](https://doi.org/10.1090/mcom/3623), Math. Comp. 90 (2021), 1999–2010. I checked the [publisher offprint](https://publications.sba-research.org/publications/042021_Hittmeir_A%20time-space%20tradeoff%20for%20Lehman%27s%20deterministic%20integer%20factorization%20method.pdf), pp. 2002–2003 and 2008–2009, against [arXiv:2006.16729v2](https://arxiv.org/pdf/2006.16729v2), §§3 and 6. Corollary 3.4 is true by a prior published lemma, but there are two separate issues with inferring its exact output guarantee from the displayed sets and Algorithm 3.2. One affects which primes the sets meet. The other affects the magnitude of a proper gcd, even when all its prime divisors are within the cutoff. This note determines both ranges and checks the claimed cost implication. It is an audit of fixed arithmetic expressions, not a factorization procedure or a new factorization bound.

## 1. The exact collision interval

Use the source's parameters \(1\le\Delta\le\sqrt N\) and \(d=\lceil\sqrt{\Delta}\rceil\). Take the displayed representatives \(B=\{-i:0\le i<d\}\) and \(S=\{jd:1\le j\le d\}\). Their positive representative differences \(jd+i\), each once, form
\[
I_d=[d,d^2+d-1]\cap\mathbb Z.
\]
Put \(U_d=d^2+d-1\), and consider sufficiently large \(N\) so that \(U_d<N\). This guarantees disjointness modulo \(N\). For a composite \(N\), the existence of a collision modulo a proper divisor is **equivalent to** its least prime divisor being at most \(U_d\). Indeed, there is such a collision if and only if \(I_d\) contains a multiple of a prime dividing \(N\). For \(p\le d^2\), the interval has \(d^2\) consecutive integers, so it contains a multiple of \(p\). For \(d^2<p\le U_d\), the interval contains \(p\) itself. For \(p>U_d\), it has no positive multiple of \(p\). The case \(d=1\) has no prime in the cutoff. We state this for composite \(N\) because the second condition of Definition 3.1 is conditional on compositeness.

Thus the cutoff does not become exact even when \(\Delta=d^2\). A fixed example is \(N=143=11\cdot13\), \(\Delta=9\), \(d=3\): the difference \(11\) lies in \(I_3\), with both prime divisors strictly larger than \(9\). Failures also occur on arbitrarily large composite inputs: for an odd prime \(p\), let \(\Delta=p-1\) and \(N=pq\) for a prime \(q>p\). If \(d^2\ge p\), the inclusion is immediate; if \(d^2=p-1\), then \(U_d\ge p\) for \(d\ge2\). In either case \(\Delta\le\sqrt N\), and for large \(p\), \(U_d<N\). Every permitted cutoff \(\Delta\) is covered in the forward direction, but a hit only certifies a prime within the *larger* interval. An absence of all collisions still certifies the requested smaller absence.

There is also a type mismatch: \(0\in B\), whereas Definition 3.1 and Lemma 3.3 are stated for subsets of the units. The source's gcd semantics for disjoint subsets is valid without the unit condition: divisibility of a product by a prime is equivalent to divisibility of at least one term, regardless of whether the terms are units, and the polynomial involved is monic. This typing point does not fix the numerical window.

## 2. A sharp output-size law for the raw block gcd

For a block of length \(d\) let
\[
G_j(N,d)=\gcd\!\left(N,\ \prod_{i=0}^{d-1}(jd+i)\right),\qquad j\ge1.
\]
This is the value in the source's first gcd test for that block. A proper \(G_j\) can be larger than even \(U_d\). For a fixed toy at the exact scale in §6, take \(N=65^6\). The source's two ceilings give \(d=65\) and \(\Delta=4225\). The first block \(65,\ldots,129\) includes exactly five multiples of \(13\), none of \(13^2\), and enough multiples of \(5\) for the full exponent \(6\). Thus
\[
1<G_1=5^6\,13^5=5\,801\,453\,125<N.
\]
Here \(U_d=4289\). The distinction matters in §6 because the text uses the stronger bound \(O(N^{1/3})\) for proper pieces on its raw preparation branch. The raw gcd actually has a different sharp scale.

**Proposition.** Fix an integer \(k\ge2\) and put \(d=\lceil N^{1/k}\rceil\). For all sufficiently large \(N\), every proper \(G_j<N\) satisfies \(G_j< kN/d\), uniformly in \(j\ge1\). The exact first-block asymptotic is
\[
\limsup_{\substack{N\to\infty\\1<G_1(N,d)<N}}
             \frac{dG_1(N,d)}{N}
       =\left\lfloor\left(k-\tfrac12\right)^k\right\rfloor^{1/k}.
\tag{1}
\]
All quantities here are prescribed integers or their gcds, with no input distribution.

*Proof.* If a prime \(p\) divides \(N/G_j\), some of its exponent in \(N\) is missing from the block product. Each block contains at least \(\lfloor d/p\rfloor\) multiples of \(p\). Hence
\[
d/p<v_p(N)\le\log_2 N .
\]
For fixed \(k\), \(p>d/\log_2 N\) implies \(p^{k+1}>N\) for all large enough \(N\), so \(v_p(N)\le k\). It follows that every prime in \(N/G_j\) exceeds \(d/k\). This gives \(G_j<kN/d\) and, if \(N/G_j\) is composite, gives \(dG_j/N<k^2/d\).

For a first block with \(N/G_1=p\) prime, let \(e=v_p(N)\). If \(e\le k-1\), then \(dG_1/N=d/p<k-1\). The remaining case has \(N=b p^k\) with \(b\) a positive integer, \(b<k^k\), and \(x=d/p=b^{1/k}+O(1/p)\). Since \(p>d/k\), we have \(p^2>2d\) eventually. The number of \(p\)-multiples in the first block is then its exact \(p\)-valuation, \(\lceil2x\rceil-\lceil x\rceil\). On \(k-\tfrac12<x<k\) that count is \(k\), impossible for a missing exponent. Thus \(b\le B_k:=\lfloor(k-\tfrac12)^k\rfloor\), proving the upper bound in (1).

For equality in the limit take integers of the form \(N=B_k p^k\) along primes \(p\to\infty\) larger than \(B_k\). Since
\((k-1)^k<B_k<(k-\tfrac12)^k\) for \(k\ge2\), eventually \(k-1<x<k-\tfrac12\), and the first-block valuation is \(k-1\). The block length eventually exceeds the fixed integer \(B_k\), so a multiple of \(B_k\) occurs in the block. This gives \(G_1=B_k p^{k-1}\), and the normalized limit is \(B_k^{1/k}\). The strict inequalities on \(B_k\) use that the increase in the \(k\)-th power between \(k-1\) and \(k-\tfrac12\) is more than \(1\), and that the latter power is a noninteger with denominator \(2^k\). □

In §6, \(d=\lceil\sqrt{\lceil N^{1/3}\rceil}\rceil=\lceil N^{1/6}\rceil\): for an integer \(d\), the inner ceiling is at most \(d^2\) exactly when \(N\le d^6\). Formula (1) therefore applies with \(k=6\), \(B_6=27680\). The scale \(\Theta(N^{5/6})\) is attained by the first proper gcd on this symbolic family, not merely by an arbitrary divisor of a block product.

## 3. What this changes in the reading of the paper

- **Exact interface.** Corollary 3.4 asks for a proper divisor at most \(\Delta\), or a correct negative answer. That exact specification is independently supplied, with even a prime output, by [Bostan–Gaudry–Schost (2007), Lemma 13, p. 1791](https://mathexp.eu/bostan/publications/BoGaSc07.pdf). It covers \(2\le\Delta<N\) and states a bit cost \(O(M_{\rm int}(\sqrt\Delta\log N)+\log\Delta\,M_{\rm int}(\log N)\log\log N)\). Under the source's monotonic cost-per-bit convention this is within the cost allowed by Corollary 3.4. The case \(\Delta=1\) is vacuous. The older lemma has its own proof controlling the actual cutoff and the output.
- **Raw interpretation.** If one interprets the displayed blocks themselves as giving the preparation branch, the two distinct statements still separate: a negative output cannot miss a prime at most \(\Delta\), but a raw proper block gcd need not be \(O(N^{1/3})\). The latter error in output size need not change the exponent in the upper-bound accounting: by the proposition the raw proper values are \(O(N^{5/6})\); any individual-witness value in the full-gcd case is at most \(U_d=O(N^{1/3})\); and the paper counts \(O(\log N)\) proper pieces. The already-published general \(x^{1/4+o(1)}\) bound for complete factorization of a piece of size \(x\) [Bostan–Gaudry–Schost, Theorem 11](https://mathexp.eu/bostan/publications/BoGaSc07.pdf) is \(N^{5/24+o(1)}\) on those sizes, strictly below \(N^{2/9}\), even including the logarithmic multiplicity. This is only accounting for the stated interface, not a claim that every line of the paper has been re-proved here.

Theorem 1.1 is a deterministic **worst-case bit upper bound for full prime factorization on each original positive input**. The prime-or-distinct-semiprime premise later in the proof is on a residual branch, and the large-order element in §5 is a supplied hypothesis of that sublemma rather than an oracle premise of Theorem 1.1: §6 explicitly invokes Theorem 2.2 and charges its cost. The two interface discrepancies above do not refute Theorem 1.1. Its \(N^{2/9+o(1)}\) bit bound is exponential as an upper bound in binary input length, not a lower bound, an average-case claim, or a claim of polynomial time.

Self-check: exact arithmetic on \(16\le N<1500\), \(1\le\Delta\le\lfloor\sqrt N\rfloor\), \(U_d<N\), verified 37,947 support comparisons and found 166 discrepancies restricted to square requested cutoffs. The stated \(65^6\) gcd and the prime valuation of the extremal identity for six fixed $k$ values were checked separately. These finite calculations test identities and examples; the proofs provide the general statements.
