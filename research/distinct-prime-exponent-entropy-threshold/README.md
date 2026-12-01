# The upper tail for the number of distinct prime exponents

Research note, December 2026. Unconditional and internally checked; not externally refereed. The estimate is logarithmic with an absolute \(O(k)\) error, not a relative asymptotic for the counts.

For \(n\ge2\), let \(h(n)=\#\{v_p(n):p\mid n\}\), and put \(h(1)=0\). For \(k\ge2\), let \(p_1<\cdots<p_k\) be the first \(k\) primes and set
\[
M_k=\prod_{i=1}^k p_i^{k+1-i},\qquad
F_k(W)=\#\{n\le M_k e^W:h(n)\ge k\}\quad (W\ge0).
\]
All logarithms are natural.

**Theorem.** The least integer with \(h(n)\ge k\) is \(M_k\). Uniformly for all integers \(k\ge2\) and all real \(W\ge0\),
\[
\boxed{\ \log F_k(W)
   = W+\frac{k}{2}\log\big(1+\min(W,k)\big)+O(k).\ }                       \tag{1}
\]
For example, for fixed \(0<\gamma<1\), taking \(W=k^\gamma\) gives
\(\log F_k(W)=\frac{\gamma k}{2}\log k+O(k)\). If \(D_k\) denotes the limiting natural density of \(h(n)\ge k\), then
\[
\log D_k=-\log M_k+\tfrac12 k\log k+O(k).                                  \tag{2}
\]
The density of \(h(n)=k\) has the same logarithmic asymptotic. In fact, the count of \(h(n)=k\) in (1) is \(F_k(W)(1-o(1))\) uniformly in \(W\ge0\) as \(k\to\infty\).

## 1. Relation to the literature

Carlo Sanna, [*On the number of distinct exponents in the prime factorization of an integer*](https://arxiv.org/abs/1902.09224), Theorem 1.1 and Corollary 1.1, establishes the limiting law and estimates moments. His Theorem 1.2 gives a convergent exact expression for each density of \(h(n)=k\). His Theorem 1.4 estimates a different tail, \(\omega(n)-h(n)\) fixed, building on Aktaş–Murty for mutually distinct exponents. Gabdullin–Iudelevich, [*Distinct exponents in the prime factorization*](https://arxiv.org/abs/2609.25341), Theorems 1.1–1.3, study further terms in the mean, a model for the factorial problem and the behavior on totients. We use Sanna only for the existence of the limiting density in (2); the counting estimate (1) does not use a density limit or the factorial problem.

The weighted permutation sum below is related in form to the assignment partition functions in Mukherjee, [*Estimation in exponential families on permutations*](https://arxiv.org/abs/1307.0978), for example the Spearman rank correlation model. Here the positions are \(\log p_i\), the temperature varies with the cutoff, and the weighted sum is used to count genuine integers, including changes in the prime support and in the chosen exponents. We use no asymptotics for a permutation model from that work.

## 2. An averaged upper bound for prime pairs

We will use only the following classical estimate about prime pairs, not any asymptotic or local lower bound for prime gaps. Uniformly for \(P\ge3\) and \(H\ge1\),
\[
\#\{(p,q):p,q\le P\text{ primes},\quad 0<|p-q|\le H\}
   \ll \frac{PH}{(\log P)^2}.                                             \tag{3}
\]
A short derivation with all shifts uniform is given here. The ordinary upper-bound large sieve for an integer set in \([1,P]\) missing at least \(\nu(\ell)<\ell\) residue classes for each prime \(\ell\le R\) gives its size as at most
\[
\frac{P+O(R^2)}{\displaystyle
 \sum_{m\le R}\mu^2(m)\prod_{\ell\mid m}\frac{\nu(\ell)}{\ell-\nu(\ell)}} .
\]
This is the consequence of Corollary 1, (1.7)–(1.8), of Montgomery–Vaughan, [*The large sieve*](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf), Mathematika 20 (1973), p. 120. The actual number of missing residues may be replaced by a lower bound, because the denominator is increasing in those numbers. If the set is empty the estimate is automatic.

Apply this to \(p,p+d\) prime, with \(p>R=P^{1/3}\) and \(d>0\) even. For every \(\ell\le R\) one may take \(\nu(\ell)=1\) if \(\ell\mid d\) and \(2\) otherwise; in particular \(\nu(2)=1\). A fixed small \(c>0\) gives a lower bound for the denominator by restricting the Euler product to primes \(\ell\le R^c\) and retaining \(m\le R\). Indeed in the probability obtained by normalizing that restricted product, \(\ell\) is selected independently with probability \(\nu(\ell)/\ell\), and the expected logarithm of the product is
\(\sum_{\ell\le R^c}\nu(\ell)\log\ell/\ell\ll c\log R+O(1)\)
by Chebyshev or the prime number theorem. Take \(c\) small so that at least half the Euler-product weight has \(m\le R\) by Markov's inequality. By Mertens' product formula the denominator is therefore
\[
\gg \prod_{\ell\le R^c}(1-\nu(\ell)/\ell)^{-1}
 \gg \frac{(\log P)^2}{\displaystyle\prod_{\ell\mid d,\ \ell>2}(1+1/(\ell-2))}.
\]
In the last comparison the baseline factors at odd primes are \((1-2/\ell)^{-1}\); replacing them at primes dividing \(d\) multiplies by \((\ell-2)/(\ell-1)\). Adding back at most \(R\) values of \(p\) does not change the resulting upper bound. If \(d\) is odd, at most one pair has smaller prime \(2\). Finally the mean over \(d\le H\) of the displayed correction factor is bounded: expand the product into divisors and use
\[
\sum_{d\le H}\prod_{\ell\mid d,\ \ell>2}(1+1/(\ell-2))
 \le H\prod_{\ell>2}\left(1+\frac1{\ell(\ell-2)}\right)\ll H .
\]
Counting both orders proves (3), with the same bound when \(H\) exceeds \(P\). If \(0\le H<1\), the count of distinct prime pairs is zero.

## 3. The assignment sum

For the first \(k\) primes write \(x_i=\log p_i\). Reassigning the consecutive decreasing exponents \(k+1-i\) by a permutation \(\sigma\) raises the logarithm of the product by
\[
L(\sigma)=\sum_{i=1}^k(i-\sigma(i))x_i .
\]
The same loss is obtained if the entire consecutive exponent list is increased by a common constant. Let \(J(i)=\sum_{s<i}x_s\) for \(1\le i\le k\), and introduce the nonnegative costs
\[
C_{ij}=J(j)-J(i)-(j-i)x_i\ge0.
\]
Nonnegativity follows by expanding the sums to either side of \(i\), using \(x_1<\cdots<x_k\). Since a permutation preserves the sum of \(J\),
\[
L(\sigma)=\sum_i C_{i,\sigma(i)}.                                          \tag{4}
\]
In particular the identity assignment is minimal.

For every \(\theta>0\),
\[
\sum_{\sigma\in S_k}e^{-\theta L(\sigma)}
         \le \big(C(1+\sqrt{k/\theta})\big)^k                               \tag{5}
\]
with an absolute constant \(C\). For this we estimate the average row sum of the nonnegative matrix with entries \(e^{-\theta C_{ij}}\). Fix \(E\ge0\). Entries with \(|j-i|\le1\) number \(O(k)\). For \(d=|j-i|\ge2\), let \(m\) be the index \(\lfloor d/2\rfloor\) steps from \(i\) toward \(j\). The expression for \(C_{ij}\) contains at least \(d/2\) terms no smaller than \(|x_i-x_m|\), so
\[
\theta C_{ij}\le E\quad\Longrightarrow\quad
|p_i-p_m|\le p_k|x_i-x_m|\le \frac{2p_k E}{\theta d}.
\]
In a dyadic range \(D\le d<2D\), \(D\ge2\), a given ordered pair \((i,m)\) has at most two preimages \((i,j)\). The count in the range is bounded both by \(2kD\) and by (3) applied with \(H=2p_kE/(\theta D)\), or by zero if \(H<1\). Since \(p_k\asymp k\log(2k)\), the combined bound is
\[
O\!\left(k\min\left(D,\frac{kE}{\theta D}\right)\right).
\]
Summing the dyadic ranges by splitting at \(D=\sqrt{kE/\theta}\) yields
\[
\#\{(i,j):\theta C_{ij}\le E\}\ll k\big(1+\sqrt{kE/\theta}\big).
\]
Integrating this inequality against \(e^{-E}\,dE\) bounds the sum of all matrix entries by \(Ck(1+\sqrt{k/\theta})\). The left side of (5) is the permanent by (4). It is at most the product of the row sums (drop the distinct-column constraint), which is at most their average to the power \(k\) by AM–GM. This proves (5). In particular the argument uses a mean bound for pairs of prime positions, not an assumed pointwise regular spacing of the \(p_i\).

## 4. Changing the support and the exponent set

For \(b=1\) or \(2\), let \(\mathcal M_{k,b}\) consist of positive integers with precisely \(k\) prime factors in their support, with all \(k\) exponents pairwise distinct and at least \(b\). Put
\(M_{k,b}=\prod_{i\le k}p_i^{b+k-i}\), so \(M_{k,1}=M_k\).
Every \(m\in\mathcal M_{k,b}\) satisfies \(m\ge M_{k,b}\): its ordered support \(q_1<\cdots<q_k\) has \(q_i\ge p_i\); replacing the exponents, in their increasing order, by \(b,b+1,\ldots,b+k-1\) can only decrease the product, and (4) treats their assignments. In particular, an integer with \(h(n)\ge k\) has a divisor in \(\mathcal M_{k,1}\), and \(M_k\) itself attains the least possible value of \(n\).

For \(\theta\ge1\) and \(b\theta\ge2\),
\[
\sum_{m\in\mathcal M_{k,b}}\left(\frac{M_{k,b}}m\right)^\theta
 \le \big(C'(1+\sqrt{k/\theta})\big)^k.                                    \tag{6}
\]
To verify this, write the increasing exponent list as \(b+j-1+\delta_j\)
for \(1\le j\le k\), with the \(\delta_j\) nonnegative and nondecreasing. For a fixed \(q_i\) and assignment of the ordered exponents, pulling out the minimal exponent list and then changing \(q_i\) to \(p_i\) bounds the nonminimal factors by
\[
2^{-\sum_j\delta_j}\prod_{i\le k}(p_i/q_i)^2.
\]
Indeed \(q_i^{-\theta\delta_j}\le2^{-\delta_j}\), and \(q_i^{-\theta(b+j-1)}\le p_i^{-\theta(b+j-1)}(p_i/q_i)^2\). The sum over the \(\delta_j\) is at most \(\prod_{j\ge1}(1-2^{-j})^{-1}<\infty\), by using their successive differences. The sum over the ordered prime supports of the second factor is
\[
\left(\prod_{i\le k}p_i^2\right)[z^k]\prod_p(1+z/p^2)
 \ \le\ \prod_{i\le k}(1+(p_i/p_k)^2)
          \prod_{i>k}(1+(p_k/p_i)^2)
 \ \le\ e^{O(k)} .
\]
The coefficient inequality evaluates the nonnegative series at \(z=p_k^2\). The final bound follows since each first product factor is at most \(2\) and \(\sum_{i>k}(p_k/p_i)^2\ll k\) by \(p_i\asymp i\log(2i)\). These bounds are independent of the assignment, which contributes (5) after normalizing by the exact \(M_{k,b}\). This proves (6).

## 5. Upper bounds for the integers

If \(0\le W\le k\), any integer counted by \(F_k(W)\) is a multiple of a witness \(m\in\mathcal M_{k,1}\) with \(m\le M_k e^W\). For \(\theta\ge2\), summing over those divisors and bounding the number of multiples by \(M_k e^W/m\) gives
\[
F_k(W)\le e^{\theta W}
          \sum_{m\in\mathcal M_{k,1}}(M_k/m)^\theta .
\]
Here \(\log(m/M_k)\le W\) was used to move from the first power to \(\theta\). Take \(\theta=\max(2,k/(1+W))\). Then \(\theta W\le2k\) and \(k/\theta\le1+W\); (6) gives the upper side of (1).

For \(W\ge k\), use a witness with \(k-1\) distinct exponents all at least \(2\): among any \(k\) distinct positive exponents at most one is \(1\). Its minimum is \(M_{k-1,2}=M_k/p_k\). Summing the numbers of multiples using (6) at \(\theta=1\), \(b=2\), gives
\[
F_k(W)\le p_k e^W\big(C'(1+\sqrt{k-1})\big)^{k-1}.
\]
Its logarithm is at most \(W+\frac12 k\log(1+k)+O(k)\), as desired. This separate step is needed because a witness with an exponent allowed to be \(1\) is not summable at \(\theta=1\).

## 6. Matching lower bounds

We first construct many assignments of low cost. Let \(1\le U\le k\). Partition the index set \(1,\ldots,k\) into successive blocks, taking at each starting index \(i\) a block of length
\[
d_i=\max(1,\lfloor c\sqrt{Ui/k}\rfloor)
\]
and truncating the final one if needed, where \(0<c\le1\) will be a fixed small constant. In any permutation preserving these blocks, the contribution of a block \([i,i+d-1]\) to \(L(\sigma)\) is at most \(d^2(x_{i+d-1}-x_i)\). This follows by subtracting \(x_i\) throughout the block, using \(\sum_{r=i}^{i+d-1}(r-\sigma(r))=0\), and then the absolute bound \(|r-\sigma(r)|<d\). Non-singleton blocks have \(d^2\le c^2Ui/k\); truncated lengths obey the same bound when non-singleton. Hence the total is at most
\[
\frac{c^2U}{k}\sum_{r<k} r(x_{r+1}-x_r)\ll c^2 U .
\]
For the last inequality, the weighted sum equals \(\sum_{r<k}(x_k-x_r)\). For \(r\ge\sqrt k\), \(x_k-x_r\le\log(k/r)+O(1)\) from \(p_r\asymp r\log(2r)\); for smaller \(r\) use \(O(\log k)\) each. The total is \(O(k)\) with an absolute constant. Fix \(c\) small enough that all these permutations have \(L(\sigma)\le U/2\).

Their number is the product of the block factorials, with logarithm at least \((k/2)\log U-O(k)\). Indeed, for each \(r\) in an untruncated block, \(d_i\ge(c/2)\sqrt{Ui/k}\) and \(i\le r\le2i\), so
\(\log d_i\ge\frac12\log U+\frac12\log(r/k)-O(1)\).
Sum this over the indices, use \(\log d!\ge d\log d-d\), and note that \(\sum_{r\le k}\log(r/k)\ge-k\). The at most \(1+\sqrt k\) indices in the possibly truncated last block can lose at most \(O(\sqrt k\log(2k))=O(k)\) from the main term. This establishes the logarithmic count with absolute constants, even if many initial blocks are singletons.

For \(1\le W\le k\), take \(U=W\). Each of the distinct corresponding products of the first \(k\) primes is at most \(M_ke^{W/2}\) and has the \(k\) different exponents \(1,\ldots,k\). This gives the lower side of (1), since \(\log(1+W)-\log W=O(1)\) and \(W=O(k)\). For \(W<1\), the single product \(M_k\) suffices for the lower bound to \(O(k)\).

For \(W\ge k\), fix the permutations from \(U=k\). If \(W\) is bounded by a sufficiently large absolute multiple of \(k\), those products alone give the desired bound to \(O(k)\). Otherwise, for each such product \(n_\sigma=M_k e^{L(\sigma)}\), allow all multipliers \(d\le M_k e^W/n_\sigma\) coprime to \(p_1\cdots p_k\). These preserve the stipulated exponents. The number for each permutation is
\[
e^{W-L(\sigma)}\prod_{i\le k}(1-1/p_i)+O(2^k)
\gg e^{W-O(k)} .
\]
The displayed estimate is elementary inclusion-exclusion. Its error is harmless once \(W\) is a sufficiently large multiple of \(k\), since \(L(\sigma)\le k/2\) and the product is at least \(2^{-k}\). The sets of integers from different permutations are disjoint, as their valuations at the first \(k\) primes differ. Multiplying by the number of permutations gives \(\log F_k(W)\ge W+\frac12 k\log k-O(k)\), completing (1) for all \(W\).

## 7. Density and exact-rank consequences

Sanna's limiting law for bounded functions of \(h\), applied to the fixed threshold \(k\), supplies \(D_k=\lim_{X\to\infty}X^{-1}\#\{n\le X:h(n)\ge k\}\). The inequalities implicit in (1) are uniform in \(W\); taking \(W\to\infty\) at each fixed \(k\) and then taking logarithms gives (2). The phase \(\frac12 k\log k\) is thus an actual contribution in the logarithm of the density after removing the exact minimal-product cost \(\log M_k\), not a term obtained by expanding that cost.

Finally
\[
B_k:=\log(M_{k+1}/M_k)=\sum_{i=1}^{k+1}\log p_i\sim k\log k.
\]
If \(W<B_k\) there are no integers of rank \(k+1\) or higher in the count. If \(W\ge B_k\), apply (1) at rank \(k+1\) with \(W-B_k\) and use \(\min(W-B_k,k+1)\le k+1\). At rank \(k\) the entropy term has already saturated since \(B_k>k\) for large \(k\). The ratio of the two counts is at most \(\exp(-B_k+O(k))=o(1)\) uniformly. This proves the claim for exact \(h(n)=k\) and hence for its natural density as well.
