# Uniform sharp secondary order for the bounded-support Erdős–Surányi problem

**Research note, 1 December 2026. Author-checked.** The [fixed-support main note](https://github.com/mxym/math/blob/619f0d8cca345738c218f82a7a7ec144a058caf3/research/euclidean-tensor-geometry/theoretical-cryptography/erdos708-fixed-prime-support-product-cover.md) remains unchanged. This supplement removes the dependence of the upper-bound constant on the prime labels and tracks a slowly growing support-size range. It concerns a restricted version of Erdős #708.

For \(A\) a set of \(n\) distinct positive integers at least 2, put \(M=\max A\) and let \(\tau(A,I)\) be the minimum size of a subset \(B\) in a length-\(M\) interval \(I\) of positive integers with \(\prod_{a\in A}a\mid\prod_{b\in B}b\). For \(r\ge1\), let \(G_r(n)\) be the supremum over all such \(A,I\) with total prime support of \(A\) at most \(r\), **allowing the prime labels to depend on \(A\) and \(n\)**.

**Theorem.** \(G_1(n)=G_2(n)=n\) for all \(n\), by the planar transfer already proved in the main note. For each fixed \(r\ge3\),
\[
 G_r(n)=n+\Theta_r\!\left(n^{(r-2)/(r-1)}\right)\qquad(n\to\infty).
 \tag{1}
\]
The lower side follows by choosing any one fixed alphabet of \(r\) primes in the main note. The upper side is proved below with no restriction on the labels. Moreover, if the support size \(r=r(n)\) satisfies
\[
 r^2=o(\log n),
 \tag{2}
\]
then uniformly over all instances of that support size, \(\tau(A,I)\le(1+o(1))n\). The same conclusion in fact holds for \(r\le c\sqrt{\log n}\) with a sufficiently small absolute \(c>0\). The unrestricted \(g(n)\le(2+o(1))n\) conjecture is not addressed.

## 1. Uniform Hall preparation

Let \(s\le r\) be the number of primes actually used. For \(s\le2\) apply the main-note theorem, so assume \(s\ge3\), and order the primes \(p_1<\cdots<p_s\). Put \(L=\log M\), \(u_i=L/\log p_i\ge1\). Directly counting exponents with each prime at least 2 gives
\[
 n\le(1+L/\log2)^s,\qquad L\ge(\log2)(n^{1/s}-1).
 \tag{3}
\]
Choose \(E=3\) and \(C=10^{4s}\). We have \(\sum_{p\in S}p^{-3}<1/4\), since \(\sum_{m\ge2}m^{-3}<2^{-3}+\int_2^\infty t^{-3}\,dt=1/4\). If \(\Psi_S(x)\) counts all support-smooth positive integers at most \(x\), then the elementary Rankin estimate with exponent \(1/4\) gives
\[
 \Psi_S(C^2)
 \le C^{1/2}\prod_{p\in S}(1-p^{-1/4})^{-1}
 \le C^{1/2}7^s.
\]
Here \((1-2^{-1/4})^{-1}<7\). Thus \(C\ge4s\) and
\[
 E^s(\Psi_S(C^2)+s)\ \le (2100)^s+s3^s\ \le C/2.
 \tag{4}
\]
In the last inequality each of the two terms is at most \(C/4\), using \(s\le2^s\) for the second. In particular \(C=\exp(O(s))\) with an absolute constant.

At each step, some primes will have been declared small and the rest large. We will use (4) to match a specified group of regular inputs, where we assume any regular \(a>M/C\) has small-prime part \(>C\). For regular \(a\le M/C\), leave \(q_a=a\). For \(a>M/C\), choose \(q_a\mid a\) with \(q_a\le M/C\) by removing small primes only. If a small prime divisor \(p>C\) is present, remove just one copy, reaching \(q_a\le M/C\). Otherwise remove small primes at most \(C\) until reaching the threshold, which is possible by the hypothesis on the small part. The removed ratio is at most \(C^2\) in this case: just before the last division it was less than \(C\), and the last prime is at most \(C\). Thus the loss at each small prime is at most \(1+2\log C/\log2\), and no large-prime valuation is lost. For fixed \(q_a=q\), the number of preimages is at most \(\Psi_S(C^2)+s\), because \(a/q\) is either one prime from the support or a support-smooth integer at most \(C^2\).

Match inputs to multiples \(b\) of \(q_a\) in \(I\) with \(v_{p_i}(b/q_a)<E\) for every \(i\). There are at least \(C\) consecutive candidate quotients. Among \(t\ge C\) quotients at most \(t/4+s\) have any valuation \(\ge E\), by (4) and the progression rounding bound, so each regular \(a\) has at least \(C/2\) neighbors. Each \(b\) has at most \(E^s\) distinct possible \(q_a\), since \(q_a=[b]_S/v\), where \([b]_S\) is the product of its prime-power parts in the support \(S\), and \(v\) has all exponents below \(E\). Using the preimage bound, each \(b\) has at most the right-hand quantity in (4) neighbors. Edge counting verifies Hall, so all regular inputs have distinct sites \(B_0\). Their matched \(b\)'s contain every valuation of \(q_a\).

## 2. Choose the cutoff from the thin strip

Hold \(s\) fixed for now. Define
\[
 \lambda=n^{(s-2)/(s-1)},\qquad
 P=\prod_{i=2}^s(1+u_i),\qquad Q=\min(n,P),\qquad U=Q/\lambda .
 \tag{5}
\]
The number of inputs in \(M/C<a\le M\) is at most \((1+\log C/\log2)Q\): after fixing all the exponents except that of \(p_1\), the remaining exponent lies in an interval of length at most \(\log C/\log p_1\). Taking the lesser of this strip count and \(n\) gives the asserted version in terms of \(Q\). This uses the actual positions of the primes, not just the generic bound \((\log M)^{s-1}\).

If \(U<8\), declare all primes small and all inputs regular. For large \(n\), \(M>C^2\) by (3), so any \(a>M/C\) has small part \(a>C\), as required for Hall. Only \(O((1+\log C)Q)=O((1+\log C)\lambda)\) originals were shrunk. At each prime the positive valuation deficit after \(B_0\) is \(O((1+\log C)^2\lambda)\). The whole interval contains at least as many multiples of every prime power as \([1,M]\), hence it supplies at least the full demanded valuation. One may fill the remaining deficit at this prime by adding at most one site per missing valuation unit: each outside site of positive valuation supplies at least one unit, and if fewer outside sites exist then using all of them supplies enough. Take unions over primes; overlaps do not reduce coverage. This proves the claimed bound in the low \(U\) case, with total excess \(O(s(1+\log C)^2\lambda)\).

If \(U\ge8\), call \(p_i\) small when \(1+u_i\ge U\). At least one of \(i=2,\ldots,s\) is small: if not,
\[
 P<U^{s-1}=Q^{s-1}/n^{s-2}\le Q\le P,
\]
a contradiction. Also \(p_1\) is small, since its \(u_1\) is largest. So there are at most \(s-2\) large primes. Call an input exceptional if its small part is at most \(C\), and regular otherwise. If \(m\) is the number of exceptional inputs, their small part has at most \(C\) possible values and their large exponents lie in the ordinary exponent box, so
\[
 m\le C\prod_{i:\,p_i\ {\rm large}}(1+u_i)\ \le C U^{s-2}\ \le C\lambda .
 \tag{6}
\]
The last step uses \(U\le n/\lambda=n^{1/(s-1)}\). Apply the Hall construction on the regular inputs.

## 3. Two types of repair in the high \(U\) regime

For each small \(p\), the full demand after \(B_0\) has positive deficit
\[
 O\big((1+\log C)^2 Q+(1+\log C)m\big).
 \tag{7}
\]
Indeed the regular loss is bounded per prime per shrunk input, only the \(M/C<a\le M\) strip can shrink, and the exceptional small part is \(\le C\). By (3), for sufficiently large \(n\) with \(L\ge2\log(2n)\), and \(p=p_i\) small,
\[
 h_p=\left\lfloor\frac{L-\log(2n)}{\log p}\right\rfloor
 \ \ge (U-1)/2-1\ \ge U/4 .
\]
There are at least \(2n\) multiples of \(p^{h_p}\) in \(I\) and at least \(n\) outside \(B_0\). Thus this deficit is repaired by making at most
\[
 O\big((1+\log C)^2 Q/U+(1+\log C)m/U+1\big)
 = O\big((1+\log C)^2(1+C)\lambda\big)
 \tag{8}
\]
additional picks, when the bound is \(<n\). For fixed \(s\), this holds for all sufficiently large \(n\) since \(\lambda=o(n)\). This inequality also holds under the support-growth hypothesis below.

For a large \(p\), the number of selected \(B_0\) sites divisible by each \(p^\nu\) is at least the number of regular inputs with that divisibility, since \(q_a\) retains all their large-prime valuations and the matching is injective. The full interval dominates the input count at each \(p^\nu\), so the outside sites supply every remaining positive threshold deficit. Each such deficit is at most \(m\). Take the \(m\) sites of highest \(v_p\) outside \(B_0\) (or all if fewer than \(m\)); this single selection meets every threshold simultaneously, since it supplies the minimum of \(m\) and the outside supply count at every threshold. Summing thresholds yields the full aggregate valuation. Thus at most \(m\) picks per large prime suffice, not the sum of exceptional exponents.

Take the union of all the repair sets, chosen outside the initial \(B_0\); overlaps are harmless. With (6) and (8), the excess over \(n\) is bounded by \(O(s(1+\log C)^2(1+C)\lambda)\), in particular \(\exp(O(s))\lambda\). Small \(n\) for fixed \(s\) can be absorbed by the elementary \(sn\) bound: select the largest \(n\) valuations at each prime separately, which dominate the inputs by thresholds, and take their union. This proves the fixed-size upper bound, replacing \(s\) by the fixed bound \(r\) if needed. The fixed support lower example from the main note gives the other side of (1).

## 4. Slowly growing size

The choice (4) and the estimates above use \(C=\exp(O(s))\) with an absolute implicit constant, and the excess bound is of the same form times \(n^{(s-2)/(s-1)}\). If \(r^2=o(\log n)\), then uniformly for \(3\le s\le r\), (3) implies both \(M>C^2\) and \(L\ge2\log(2n)\) for all large \(n\). Also
\[
 \exp(O(s))\,n^{-1/(s-1)}=o(1)
\]
uniformly in this range, since \(s(s-1)\le r^2=o(\log n)\). This both verifies the capacity proviso in (8) and shows the full excess is \(o(n)\). Smaller support is covered by the exact result. Hence the growth corollary is uniform in the prime labels, the set \(A\), and the interval phase. In particular, the bound \(\exp(Ks)n^{-1/(s-1)}\) with some absolute \(K\) and a sufficiently small absolute \(c>0\) gives the same \(o(1)\) uniformly for \(3\le s\le c\sqrt{\log n}\): choose \(c\) with \(Kc^2<1/2\), then the logarithm of the ratio is at most \(-\log n/(2s)\). Equation (3) still supplies the two size conditions. We make no unrestricted support-size claim.

## 5. Position relative to other regimes

The paper of [Hu, November 2026](https://aixiv.science/pdf/aixiv.261127.000002v1.0.pdf) treats near-\(2n\) regimes defined by the input maximum, small high-demand part, or products of a fixed number of primes from a moving prime window. A fixed number of prime factors per input does not bound the total prime support across the set; this supplement fixes the latter (or allows the growth control (2)). Conversely the present proof places no cap on the number of prime factors of an individual input counting multiplicity. [Tripodo, November 2026](https://hexagonmath.org/pdf/2611.01306v1) provides an unrestricted leading coefficient six, which is a different quantifier. These antecedents and the original problem are discussed in the main note. No priority claim is made concerning unpublished or informal concurrent work.

## 6. Supplementary finite checks

An integer-arithmetic test of the cutoff inequality in (5)–(6) covered 44,793 groups: for each support size 3 through 8, take weakly ordered weights in {2,…,8} and n in {3,10,19,37,100,1000,1000000}, using powers of order s−1 to compare to U without roots. The test verifies that at most s−2 weights fall below U and that their product is at most lambda. In a separate finite check using Python's random.Random with seed 708731, each of 300,000 trials generates eight independent uniform entries in {0,…,5}, samples five entries without replacement in their sampled order, and for each positive sampled entry a subtracts an independent uniform value from {0,…,a} with probability 1/2. Independently sample three positions of the original eight as the initial selection. In the test the fair coin is drawn for every sampled entry, including zero. For the 195,091 cases whose initial selection meets every threshold of the first three inputs, adding the two highest remaining entries meets every threshold of all five inputs. These are checks of the cutoff and the one-prime repair in isolation; they do not replace the proofs above.
