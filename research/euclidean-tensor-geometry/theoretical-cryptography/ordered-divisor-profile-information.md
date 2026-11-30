# Initial ordered-divisor counts and exponent-profile ambiguity

For a finite multiset \(A\) of positive integers, let
\[
 d_k(A)=\prod_{a\in A}\binom{a+k-1}{k-1},\qquad k\ge1.
\]
If \(A\) is the multiset of positive exponents in the prime factorization of \(N\), this is the Piltz divisor function: the number of ordered \(k\)-tuples of positive integers with product \(N\). The product formula counts weak compositions of each exponent into \(k\) parts, and does not depend on the values of the primes. This dependence on exponent profiles also occurs in numerous other factorization statistics; see [Sprittulla, *Unordered factorizations with \(k\) parts*, §1](https://cs.uwaterloo.ca/journals/JIS/VOL23/Sprittulla/sprit4.pdf).

We compare the information in the consecutive values \(d_2,\ldots,d_{K+1}\), with \(d_1=1\) always known. The following results are statements about these exact data as an invariant; they do not give a means of calculating the data from an unfactored integer, make a claim about other observations, or assert a running-time bound.

## 1. Two injectivity bounds

Let
\[
 G(E)=\max_{1\le a\le E} \bigl(\min\{p:p>a,\ p\ {\rm prime}\}-a\bigr).
\]
The first \(K\) values distinguish all exponent multisets supported on \([E]=\{1,\ldots,E\}\) once \(K\ge G(E)\). Separately, they distinguish all exponent multisets with at most \(w\) elements once \(K\ge w\), with no bound on their largest element.

Indeed, the data give the successive ratios
\[
 \frac{d_{j+1}(A)}{d_j(A)}
    =\prod_{a\in A}(1+a/j),\qquad 1\le j\le K.
\]
For two multisets supported on \([E]\) that differ, choose the largest exponent \(a_*\) with a different multiplicity and let \(p\) be the next prime above \(a_*\). Take \(j=p-a_*\). All larger exponents cancel in the ratio of the respective observations. None of the smaller factors \(a+j\) is as large as \(p\), and \(j<p\), so the \(p\)-adic valuation of this ratio is exactly the multiplicity difference at \(a_*\). This contradicts equality of the observations if \(j\le K\). In particular the [Baker–Harman–Pintz short-interval theorem](https://doi.org/10.1112/plms/83.3.532), Theorem 1, gives a sufficient \(K=O(E^{0.525})\). This is a consequence of their prime-gap bound, not an improvement of it.

For the cardinality bound, write \(P_A(Y)=\prod_{a\in A}(1+aY)\). The observations are its values at \(Y=1/j\), and \(P_A(0)=1\). These \(w+1\) points distinguish polynomials of degree at most \(w\). Equal polynomials have equal roots with multiplicity, and hence equal profiles.

## 2. Exponential ambiguity from a logarithmic truncation

Let \(H\) denote Shannon entropy with natural logarithms, and define
\[
 \mathcal C=\sum_{m\ge1}
       \frac{H(\operatorname{Bin}(m,1/2))}{m(m+1)}.
\]
Fix \(0<c<(\log 2)/\mathcal C\), put \(K=\lfloor c\log E\rfloor\), and let \(T_E\ge0\) be an integer with \(T_E=o(\sqrt{E/\log E})\). For all large \(E\), there is a family of at least
\[
 \exp\bigl((\log 2-c\mathcal C+o(1))E\bigr)
\]
different exponent sets, each of size \(\lfloor E/2\rfloor\) with maximum \(E\), sharing all \(K\) observations and all the power sums \(\sum_{a\in A}a^t\) for \(0\le t\le T_E\). In particular, when \(T_E\ge1\) their cardinalities and total exponent sums agree. This does not assert that \(c\) is sharp.

**Proof.** Make \(A\) uniform among the subsets having the required size and containing \(E\). Its entropy is
\[
 H(A)=\log\binom{E-1}{\lfloor E/2\rfloor-1}
      =E\log 2-O(\log E).
\]
For each \(1\le j\le K\), consider the integer \(Z_j=\prod_{a\in A}(a+j)\). The known size of \(A\) implies that the \(Z_j\) determine the successive ratios and hence the observations. By unique factorization and subadditivity,
\[
 H(Z_j)\le \sum_{p\le E+j}H(v_p(Z_j)).
\]
Primes \(p\le\sqrt{E+K}\) contribute \(O(\sqrt E\log E)=o(E/\log E)\). For instance \(Z_j\) divides \((E+j)!\), so each valuation is bounded by \(E+j\) and has entropy \(O(\log E)\).

When \(p>\sqrt{E+K}\), there are no square multiples and \(p>j\). The fixed contribution of \(E+j\) may be subtracted without changing the entropy. The remaining valuation counts the marked positions drawn in a uniform sample of size \(\lfloor E/2\rfloor-1\) from \([E-1]\), with \(m=\lfloor(E+j-1)/p\rfloor\) marked positions. Its distribution is hypergeometric. For fixed \(m\), the joint indicators of the marked positions converge to \(m\) independent fair bits, by the finite ratios of falling factorials for sampling without replacement. Thus the entropy converges to \(H(\operatorname{Bin}(m,1/2))\). Without keeping \(m\) fixed the entropy is at most \(\log(m+1)\).

Put \(X=E+j-1\). For each fixed \(m\ge1\) the number of primes in \((X/(m+1),X/m]\) is
\[
 \left(\frac{1}{m(m+1)}+o(1)\right)\frac{E}{\log E}
\]
by the prime number theorem. This is uniform in \(j\le K\) since \(K=O(\log E)\). The terms with \(m\) above any fixed \(M\ge2\) contribute \(O((E/\log E)\log(M+1)/M)\), apart from the already removed small primes. To see this, split \(p\le X/M\) above the square-root cutoff into dyadic intervals, with upper endpoints \(X/(M2^i)\). The prime count is \(O(E/(M2^i\log E))\) per interval and \(\log(m+1)=O(\log(M+1)+i)\). Summing the geometric bound and then taking \(M\to\infty\) proves \(H(Z_j)\le(\mathcal C+o(1))E/\log E\) uniformly. The possible prime with \(p>X\) has no random contribution.

The additional \(t\)-th exponent power sum has at most \(1+E^{t+1}\) possible values. The whole list of such sums has entropy \(O((T_E+1)^2\log E)=o(E)\). Let \(D\) consist of the \(K\) products and these power sums. By subadditivity,
\[
 H(D)\le (c\mathcal C+o(1))E,\qquad
 H(A\mid D)=H(A)-H(D)\ge(\log2-c\mathcal C+o(1))E.
\]
Because \(A\) was uniform, each conditional distribution on a fiber is uniform, so its conditional entropy is the logarithm of that fiber's size. At least one fiber meets the claimed bound. \(\square\)

For comparison, simply counting divisors of \((E+j)!\) would replace each binomial entropy in \(\mathcal C\) by \(\log(m+1)\). This gives the constant in [Erdős, Graham, Ivić and Pomerance, *On the number of divisors of \(n!\)*, Theorem 1](https://math.dartmouth.edu/~carlp/factorial.pdf), \(c_0=\sum_{m\ge1}\log(m+1)/(m(m+1))\approx1.25775\). The entropy constant is strictly smaller because the binomial distribution is nonuniform already at \(m=2\).

For the binary scale, the profiles in the theorem can be realized on distinct primes from among the first \(E\). Then \(E\log 2\le\log N=O(E^2\log E)\), so these examples have \(\log E\) of order \(\log\log N\). This only restates the number of invariant coordinates on the exhibited families.

## 3. Finite calibration

The exponent sets \(\{2,3,11\}\) and \(\{1,7,8\}\) have the same cardinality 3, total exponent 16 and \(d_2=144\). Adjoining 12 to both makes their maxima equal as well. The sets \(\{5,8,13,14,31\}\) and \(\{6,7,9,23,26\}\) have the same cardinality 5, total exponent 71, and identical shifted products \(362880,\ 554400\) at \(j=1,2\), so their first two observations agree. These are individual exact equalities, not evidence for an optimal cutoff.

As further checks, 1,500 exact ratio calculations and 54,223 finite profiles agreed with the injectivity bounds under their stated hypotheses, and 225 finite hypergeometric marginals agreed with direct subset counts. The finite checks are not used in the proofs.
