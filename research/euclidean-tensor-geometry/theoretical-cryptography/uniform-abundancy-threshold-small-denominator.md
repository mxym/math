# Uniform coarse abundancy comparisons with bounded prime support

For a positive integer \(n\), write \(I(n)=\sigma(n)/n\), where \(\sigma(n)\) is the sum of its positive divisors. Write \(\omega(n)\) for the number of distinct prime divisors. This note proves an exact comparison with a rational threshold. It does not compute \(\sigma(n)\) or the prime factorization of \(n\).

**Theorem.** Fix \(r\ge 1\). The input consists of a binary positive integer \(n\) and a reduced positive rational threshold \(u/v\), with \(u,v\) given in binary. Suppose that \(\omega(n)\le r\) and \(\gcd(n,u)=1\). There is a deterministic comparison of \(I(n)\) with \(u/v\) that uses only primes up to
\[
B=(2vC_r)^{\,2^{2r}},\qquad C_r=r\,2^{r+2},
\]
and takes time polynomial in \(B\) and the binary input length. In particular it is polynomial in the binary input length whenever \(r\) is fixed and \(v\) is at most a fixed power of that length. A bound on \(\omega(n)\) is a promise; coprimality with \(u\) can be checked directly.

## Proof

For every prime power \(p^e\parallel n\), consider two events, in order of their positive integer keys:

- At key \(p\), insert the factor \(p/(p-1)\).
- At key \(q=p^{e+1}\), replace that factor by \(I(p^e)=\dfrac{p}{p-1}(1-1/q)\).

Call an inserted factor *open* until it has been replaced. The keys are distinct: different primes have no common positive powers, and \(e\ge 1\). There are at most \(2r\) events, the initial product is \(1\), and the final product is \(I(n)\). Every intermediate product \(A\) is at most \(2^r\). An insertion changes \(A\) by at most \(2^{r+1}/p\), and a replacement by at most \(2^r/q\). Thus if the next key is \(x\), the sum of the absolute changes at all remaining events is at most \(C_r/x\).

Let \(D\) be the product of the keys processed so far, with \(D=1\) initially. The open factors have denominators \(p-1\le p\), and the replaced factors may be written with denominators \(p^e\le q\). Hence \(A\) has an integer denominator at most \(D\). If \(A\ne u/v\), it follows that
\[
|A-u/v|\ge \frac{1}{vD}.
\]
Set \(K=2vC_r\). If the next key exceeds \(KD\), the sum of the remaining changes is less than \(1/(2vD)\), and the exact current comparison already gives the final sign.

The equality case can also be decided without seeing the remaining events. If an open factor exists, take the largest prime \(p\) of an open factor. Its displayed numerator is divisible by \(p\); none of the open denominators can be divisible by \(p\), since they are smaller than \(p\), and none of the replaced denominators can be divisible by \(p\), since they are powers of other primes. Thus the reduced numerator of \(A\) is divisible by \(p\), so \(A=u/v\) is impossible under the coprimality hypothesis. If \(A=u/v\), all factors noticed so far have been replaced. Their product is \(I(s)\), where \(s\) is the product of the corresponding full prime powers of \(n\). If \(s=n\), the final comparison is equality. Otherwise \(n/s>1\) is coprime to \(s\), and \(I(n)=I(s)I(n/s)>I(s)\).

To implement the comparison, first generate all events with keys at most \(B\). A sieve through \(B\), trial division of \(n\) by the primes it produces, and the integer comparisons \(p^{e+1}\le B\) suffice. Process the visible events in increasing key order. Before processing each new event, apply the equality test and the gap test above. Until either test halts, a processed key satisfies \(x\le KD\), and the update \(D\gets Dx\) therefore gives
\[
D_j\le K^{\,2^j-1}
\]
after \(j\) events. In particular the cutoff \(KD_j\) needed for the gap test never exceeds \(B\). Once there are no more visible events, either there are no further events at all or the next key exceeds \(B\) and the same gap test applies. The work on rational products and comparisons is polynomial in the binary input length and \(\log B\). This proves the claimed bound.

## Relation to prior work and limitations

Dickson's [finiteness theorem for odd primitive nondeficient integers](https://doi.org/10.2307/2370405) already implies a finite divisibility test for ordinary abundance on odd inputs with bounded \(\omega(n)\). The use of \(p/(p-1)\) and the largest open prime is consistent with the limit argument in Pollack's [Finiteness theorems for perfect numbers and their kin](https://www.pollack-math.net/dickson-fixed.pdf), Section 4. Here the two event scales give an explicit cutoff uniform over varying rational thresholds in the stated range.

Shunia's [Deterministic integer factorization from abundance decisions](https://arxiv.org/abs/2611.34242), Theorems 1.1 and 1.2, treats reductions using unrestricted comparisons. The cutoff here is polynomial in the **numerical** denominator for fixed \(r\), not generally in its binary length, and the hypotheses are not guaranteed for unrestricted queries. The result supplies neither a general abundance algorithm nor a factorization algorithm.
