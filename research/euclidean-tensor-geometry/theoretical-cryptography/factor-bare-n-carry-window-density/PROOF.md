# Carry recurrence with few factors: a wider tractable window and a density barrier

The earlier [recurrent-carry recognition theorem](../factor-bare-n-recurrent-carries/PROOF.md) uses an arbitrary nonnegative raw product and needs up to \(\exp(O(r^2\log b))\) candidate terminal prefixes for radix \(b\) and recurrence order \(r\). When the number of factors is bounded, the raw product has a smaller coefficient envelope at the most significant end. This widens the provably tractable window. In the opposite direction, for two independently uniform primes of equal size the actual carry recurrence typically has **linear**, not logarithmic, order. The density result uses a reversed recurrence and fresh digit pairs, not a union bound over recurrence coefficients or prefixes.

These are pure arithmetic and bit-complexity statements for abstract products. There is no general factoring lower bound or procedure evaluated on externally supplied targets.

## 1. Statements

Let \(N\ge2\) be an ordinary integer, \(L=\lceil\log_2(N+1)\rceil\), \(b\ge2\), and let \(m\) be its number of radix-\(b\) digits. Write \(W_N(X)\) for the product of the ordinary digit polynomials of its prime divisors with their multiplicities, *before* carrying. Let \(k_{-1}=0\), and \(k_j\) be the outgoing carry at position \(j\) when turning \(W_N(b)\) into the usual radix expansion, \(0\le j<m\). Then \(k_{m-1}=0\); the reversed string is \(c_i=k_{m-1-i}\), \(0\le i<m\). Order at most \(r\) means extension to an infinite sequence annihilated by a monic rational polynomial of degree at most \(r\) in the forward shift. In particular, transient terms, corresponding to zero characteristic roots, are allowed.

**A. Positive result for bounded total multiplicity.** Fix \(s\ge1\) and a public length rule for \(b\le(L+2)^C\) for fixed \(C\); allow \(r\) a known bound. On the class \(\Omega(N)\le s\) and reversed carry order \(\le r\), recognition and complete factorization from \(N\) alone take
\[
          \exp\!\left(O_s\big(r(1+\log b+\log(r+1))\big)\right)
                     \operatorname{poly}(L,r)                       \tag{1}
\]
deterministic bit time. Here \(\Omega(N)\) counts total prime multiplicity, not just distinct primes. In fixed radix, \(r=O(\log L/\log\log L)\) is permitted in polynomial bit time. No relation among the prime values is assumed besides the carry condition.

**B. Typical order is large.** Fix \(b\), independently choose two primes uniformly among the primes of specified radix lengths \(\ell_1,\ell_2\), and put \(t=\min(\ell_1,\ell_2)-2\). For \(1\le 2r\le t+1\) and sufficiently large \(\ell_1,\ell_2\),
\[
 \Pr(\text{reversed carry order}\le r)
 \le C_b\ell_1\ell_2\,
       \theta_b^{\,t-2r+1},
 \qquad
       \theta_b=1-\frac{\lfloor b^2/4\rfloor}{b^2}<1 .                \tag{2}
\]
For equal lengths \(\ell\), this makes every order \(r\le(1/2-\epsilon)\ell\), for fixed \(\epsilon>0\), exponentially rare as \(\ell\to\infty\). An analogous bound holds simultaneously for every integer radix \(2\le b\le M^C\) for independent primes of the same *binary* length \(M\); see §5. These are density results for the given sampling laws, not bounds on any factoring algorithm.

## 2. A roof on high-end carries

The arithmetic bound does not need primality. Write \(N=A_1\cdots A_s\) with positive integer factors \(A_i\); fewer can be padded with ones. The ordinary digit polynomial of \(A_i\) has degree \(d_i\). Put \(D=\sum_i d_i\) and let \(w_j\) be coefficients in their raw product. Its degree is \(D\le m-1\) by positivity and evaluation \(N<b^m\). At offset \(u\ge0\) from its top there are at most \(\binom{u+s-1}{s-1}\) contributions: removing the bounds on the \(s\) nonnegative deficits whose sum is \(u\) only increases the count. Each product of digits is at most \((b-1)^s\). So, always reading coefficients at their offsets from \(m-1\), including any leading zero padding from \(D<m-1\),
\[
         w_{m-1-i}\le (b-1)^s\binom{i+s-1}{s-1}\quad(0\le i<m).
\]
Euclidean division with nonnegative digits implies \(k_j\le(k_{j-1}+w_j)/b\). Iterating from the bottom,
\[
 \begin{split}
 c_i&\le (b-1)^s\sum_{h\ge0}b^{-(h+1)}
                                  \binom{i+h+s-1}{s-1}\\
    &\le 2^s b^{s-1}(i+s)^{s-1}.                                  \tag{3}
 \end{split}
\]
For the second bound, use \((i+h+s)\le(i+s)(h+1)\) and
\((h+1)^{s-1}\le(s-1)!\binom{h+s-1}{s-1}\), followed by the binomial series at \(1/2\). For two factors, the first line evaluates more closely to \((b-1)(i+1)+1\). There is no assumption that the prime digit strings themselves have low recurrence.

To apply (3), enumerate the first \(\min(2r,m)\) integer carries from their roof. There are at most \(\exp(O_s(r(1+\log b+\log(r+1))))\) prefixes. An order-\(\le r\) continuation of a \(2r\)-term prefix is unique when it exists: the difference of two such sequences satisfies the product of their two monic annihilators, of degree at most \(2r\), and starts with \(2r\) zeros. Exact rational linear algebra finds a shortest fitting recurrence for that prefix and extends it, so any true candidate is recovered. If \(m<2r\), enumerate the whole sequence and test the finite order equations. As in the earlier theorem, minors bound the bit lengths of the recurrence coefficients and companion powers by polynomials in \(L,r\), independent of root growth.

For completeness, verifying a candidate uses the same already established polynomial-time interface, not a factorization oracle for integers. With \(d_j\) the ordinary digits of \(N\), make the raw polynomial with coefficients \(w_j=d_j+b k_j-k_{j-1}\). Reject negative coefficients. Factor the primitive part over \(\mathbb Q\) by Lenstra–Lenstra–Lovász, strip only primes below the numerically polynomial radix from its content, and use primality testing on factor evaluations at \(b\). Arbitrary-base Cohn irreducibility guarantees that the true candidate splits into exactly the prime digit polynomials plus those small constants. One insists on the verified prime list multiplying to \(N\), recomputes its digit product and carries, and additionally checks \(\Omega(N)\le s\). The exact details and cited primary theorems are in [§4 of the fixed prior result](https://github.com/mxym/math/blob/423773d7e5de4e026425857b9abaf93429444873/research/euclidean-tensor-geometry/theoretical-cryptography/factor-bare-n-recurrent-carries/PROOF.md#4-verifying-the-factorization-and-the-actual-promise). This ensures nonmembers do not pass, including ones with too many prime factors. The change in (1) is in the prefix count, not the verification algorithm.

## 3. Fresh digits obstruct any fixed or predictable next carry

For two positive integer factors with least significant digits \(a_0,b_0\ge1\), expose their radix digits selectively from the least significant end in the following *probability experiment*. Suppose that the two digits \(A_j,B_j\) at a position \(j\ge1\) are fresh independent uniform variables in \(\{0,\ldots,b-1\}\), conditionally on both previous digit strings. The raw coefficient at that position is
\[
       w_j=b_0 A_j+a_0 B_j+Z_j ,
\]
where \(Z_j\) is already determined: the remaining terms of the convolution have indices between 1 and \(j-1\). To obtain a specified outgoing carry, \(w_j+k_{j-1}\) must be in an interval of \(b\) consecutive integers. The previous carry is determined under the conditioning, so the fresh linear form must lie in such an interval.

For all positive integer weights \(a_0,b_0\), the mass in that interval is at most \(\theta_b\). To see this, partition the \(b\)-by-\(b\) grid of fresh digit pairs into saturated increasing chains of lengths \(2b-1,2b-3,\ldots,1\). Explicitly, successively use the bottom row and rightmost column of the remaining rectangle, sharing their corner just once. Each move adds at least one to the weighted sum, so at most \(b\) points on each chain lie in the interval. The missed number is at least
\[
       \sum_{u=0}^{b-1}(2b-1-2u-b)_+=\lfloor b^2/4\rfloor.
\]
Weights both one and a central \(b\)-rank interval attain the one-column constant, by symmetry of the chains; no assertion of sharpness for the full carry string follows. This two-dimensional chain construction is elementary; general products of chains are discussed by [Srinivasan](https://arxiv.org/abs/1001.0280).

In particular, for \(t\) such fresh positions a predeclared carry prefix has probability at most \(\theta_b^t\) conditionally on the two initial units. The same argument applies to a prediction of each outgoing carry depending on the **strictly earlier** digit pairs, since it is fixed under that conditioning. It also gives a robust list bound: if a prefix may differ in at most \(e\) of the positions \(0,\ldots,t\) from one of \(K\) prescribed templates, then the probability is at most
\[
         K \sum_{j=0}^{e}\binom{t+1}{j}\,
                  \theta_b^{\max(0,t-2e)} .                         \tag{4}
\]
Indeed a fixed error set omits at most twice as many carry windows: only require both the incoming and outgoing carry to match where their two positions are outside that set. Reveal but do not impose a constraint at the other positions, and then take the union. A template may depend on an auxiliary summary with \(H\) possible outcomes if \(K\) in (4) is replaced by \(KH\), with no independence assumption on that summary. A list depending arbitrarily on all of \(N\) is not bounded by (4) with its per-input list size alone.

## 4. The reversal argument avoids paying for recurrence seeds

Suppose an actual reversed string of length \(m\) has order at most \(r\). Write one monic annihilator \(T^z Q(T)\), where \(Q(0)\ne0\), and let \(d=\deg Q\), \(z+d\le r\). The reversed string with its first \(z\) entries removed is a restriction of a \(Q\)-annihilated infinite sequence, by shifting the infinite extension \(z\) steps. Reverse that **finite suffix**. It is precisely the ordinary low-end string \(k_0,\ldots,k_{m-1-z}\), and its consecutive recurrence is annihilated by
\[
                       T^d Q(1/T)/Q(0)
\]
wherever it is fully in range. To verify this, reverse the coefficients in each \(d+1\)-term recurrence equation. The divisor \(Q(0)\ne0\) makes the reversed polynomial monic, so the finite prefix has an infinite order-\(d\) continuation. The case \(d=0\) is the zero suffix. Thus transient zero modes have only shortened the known domain at the *far* end; they have not invalidated a low-to-high prediction.

Now sample two independent uniform radix strings of lengths \(\ell_1,\ell_2\), condition their units to be nonzero, and keep the most significant digits nonzero as usual. The positions \(1,\ldots,t=\min(\ell_1,\ell_2)-2\) are fresh uniform pairs, and the output length always satisfies \(m\ge\ell_1+\ell_2-1\). For \(2r\le t+1\), we have \(m-z\ge t+1\). Reveal the digit pairs through position \(2r-1\), which also fixes \(k_0,\ldots,k_{2r-1}\). If the reversed-order event occurs, its remaining carries up to \(t\) must agree with the unique order-\(\le r\) extrapolation of this **known low prefix**. If the prefix has no such extension the event is impossible; a noninteger predicted carry also cannot occur. Otherwise the predicted future comes from a single sequence measurable with that revealed prefix. By the fresh-digit bound of §3 the conditional probability of matching it through \(t\) is at most \(\theta_b^{t-2r+1}\). This explains why no union over candidate recurrence coefficient vectors or candidate prefixes appears in (2).

Finally condition on both sampled integers being prime. By the prime number theorem, each radix-length interval has \(\asymp_b b^\ell/\ell\) primes; see, for example, [Trudgian's explicit prime number theorem estimates](https://arxiv.org/abs/1401.2689) and partial summation. All but the finitely many prime divisors of \(b\) have nonzero units. Hence the conditioning has probability bounded below by \(c_b/(\ell_1\ell_2)\) in the original independent ensemble, giving (2). This uses the abundance of primes in a long interval, not unproved independent prime digits. If one instead samples distinct primes of the same size without replacement, conditioning away equality costs a factor \(1+o(1)\), since the prime list has size tending exponentially to infinity.

## 5. A common binary-length ensemble and limits of the bridge

To avoid changing the prime sampling rule from one radix to another, sample \(P,Q\) independently from the primes in \([2^{M-1},2^M)\). For an integer radix \(2\le b\le M^C\), let \(d\) be the least integer with \(b^d\ge2^M\). Start before prime conditioning with two independent uniform \(d\)-digit strings **allowing leading zeros** and condition their units to be nonzero. In that ensemble all positions \(1,\ldots,d-1\) are still fresh uniform pairs. The event that both integers are \(M\)-bit primes has probability at least \(c/(bM)^2\) uniformly over such \(b\), by the ordinary binary-interval prime number theorem and \(b^d<b\,2^M\). For large \(M\), none of these primes divide \(b\). On the conditioned event the product has at least \(2d-3\) radix digits, since \(P Q\ge2^{2M-2}>b^{2d-2}/4\ge b^{2d-4}\).

For any fixed \(a<1/2\) and \(r\le a d\), that output length ensures \(m-z\ge d\) when \(M\) is large. Apply the preceding predictor through column \(d-1\), without conditioning on any upper digits in the predictor; the length condition is only a necessary consequence of the desired event. We get
\[
     \Pr(\text{order in radix } b\le \lfloor ad\rfloor)
               \le C_0(bM)^2\,\theta_b^{\,d-2\lfloor ad\rfloor}.
\]
Since \(\theta_b\le7/9\) and \(d\gg_C M/\log M\), even the union over all integer \(b\le M^C\) has probability \(\exp(-\Omega_{a,C}(M/\log M))\). This also rules out rescuing the low-order promise by choosing any polynomially bounded numerical radix from the input, absent a change in mathematical representation.

The larger positive window in (1) and the statistical obstruction therefore concern the **same exact carry model**. The earlier seed count does improve if the number of factors is bounded, but one cannot expect the resulting low-order class to cover typical products of independent equally sized primes. This is not a statement about every deterministic algorithm, the time complexity of factoring on typical inputs, bias of prime digits within short intervals, or a method on unstructured integers. In particular, the predictors in §4 are analysis tools with the **two low input digit streams revealed**; they are not available from the product alone. [Clifford–Jalsenius](https://arxiv.org/abs/1101.0768) study a related sequential reveal of pairs of digits, but their objective is online output-digit complexity in a cell-probe model, not recurrence of the internal ordinary convolution carries or prime-conditioned density. The enclosed checker uses only fixed and generated arithmetic cases, and has no factoring input interface.
