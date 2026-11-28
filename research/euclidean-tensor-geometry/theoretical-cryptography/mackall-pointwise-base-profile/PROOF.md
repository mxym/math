# A pointwise arithmetic profile for Mackall's base count

## 1. Statement

For n>=2 let F(n) denote Mackall's (tau_(>=2) beta)(n): the number of integer bases 2<=b<=floor(sqrt(n)) for which the ordinary base-b digit polynomial has content greater than one or is reducible over Q. Here reducibility means a factorization into positive degrees. On primitive digit polynomials this is the same as reducibility over Z by Gauss's lemma; nonprimitive cases are already counted. The two events are a union.

Define
```
delta_a = a^(-1/2) - (a+1)^(-1/2),
c_a(n) = 1 - product_{p prime, p|a and p|n}(1-1/p),
G(n) = sum_{a>=1} delta_a c_a(n).
```
An empty product is one. In particular c_1(n)=0, 0<=G(n)<=1, and the tail past a=A is at most (A+1)^(-1/2), uniformly in n.

**Theorem.** With an absolute implied constant, for all integers n>=2,
```
F(n) = sqrt(n) G(n) + O(n^(2/5)(1+log n)).
```
The pointwise estimate yields a nonatomic limiting law for F(n)/sqrt(n) as n ranges uniformly through 2,...,X: replace the flags p|n in G(n) by independent Bernoulli flags of respective means 1/p. For distinct primes p,q with p fixed and q tending to infinity,
```
F(pq)/sqrt(pq) -> K_p = (1/p) sum_{j>=1} delta_(pj).
```
If the least prime divisor of n tends to infinity along a sequence, then F(n)/sqrt(n) tends to zero. These are quantitative statements about the statistic and its normalized frequency, not an algorithmic guarantee for locating successful bases.

## 2. Which digit test actually depends on the sample integer?

Let A=floor(n^(1/5)); we can assume n sufficiently large, as bounded exceptions can be absorbed in the absolute constant. For every 1<=a<=A define an interval
```
I_a = (sqrt(n/(a+1)), sqrt(n/a)].
```
Its integer bases b satisfy floor(n/b²)=a; inclusion at the right endpoint retains perfect squares and exclusion of the left endpoint avoids duplicate leading digits. For n large the left endpoints are greater than both A and 2 because A²(A+1)<n. Thus the digit polynomial on these intervals is the quadratic aZ²+uZ+v with
```
u = floor(n/b)-ab = floor(n/b-ab),    v = n-ab²-ub,
0<=u,v<b.
```
The length of I_a is sqrt(n) delta_a, uniformly comparable to sqrt(n) a^(-3/2). Its integer cardinality M_a differs from its length by at most one, and is comparable to that length when a<=A and n is sufficiently large. All excluded eligible bases b arise from a>A, so there are at most sqrt(n/(A+1)) of them. They need not have quadratic digit polynomials.

For a positive integer m, the event m|gcd(a,u,v) is equivalent to m|gcd(a,n) and m|u, by the exact equation for n. For m|gcd(a,n), the latter condition is precisely
```
fractional_part((n/b-ab)/m) in [0,1/m).
```
Indeed write z/m=t+theta with integer t and 0<=theta<1. Then floor(z)=m t+floor(m theta), so divisibility is equivalent to floor(m theta)=0. The right endpoint must not be included. We count this interval for the smooth real phase, not the exponential of the floor. This is why the local factor at a prime dividing both a and n is 1/p, rather than the 1/p² density for two free lower digits in the all-integers mean count. For a divisor that does not divide n the content event is impossible. Möbius inclusion-exclusion now weights the density on I_a by
```
1-sum_{m|gcd(a,n)} mu(m)/m = c_a(n),
```
once the residue counts are controlled. No independence of the two digits is assumed on a fixed-n slice.

## 3. Uniform exponential-sum error

Write e(t)=exp(2 pi i t), and put H=floor(n^(1/8)). We use the classical unnormalized Erdős–Turán discrepancy bound: for M real points z_b modulo 1 and a half-open interval J in the unit circle, the interval count minus M times its length is
```
O(M/(H+1) + sum_{1<=h<=H} (1/h) |sum_b e(h z_b)|).
```
We also use van der Corput's second derivative test in the form O(M sqrt(Lambda)+1/sqrt(Lambda)) when the phase has |f''| between Lambda and a fixed constant times Lambda throughout the interval. Both estimates have absolute constants when the comparability ratio is fixed; see UPSTREAM.md. Rounding the real interval to its first and last integer points leaves the derivative comparability unchanged.

On I_a the phase h(n/t-at)/m has positive second derivative 2hn/(m t³), comparable with h a^(3/2)/(m sqrt(n)) with an absolute ratio (a+1)^(3/2)/a^(3/2)<=2^(3/2). Since M_a is comparable to sqrt(n) a^(-3/2), its exponential sum is at most a constant times
```
n^(1/4) a^(-3/4) (sqrt(h/m)+sqrt(m/h)).
```
Hence the m-divisibility count differs from M_a/m by at most a constant times
```
sqrt(n) a^(-3/2)/H
  + n^(1/4) a^(-3/4) (sqrt(H/m)+sqrt(m)).
```
The estimate also covers m=1, where the true count is exact. Inserting this into the Möbius sum and taking absolute values costs no more than summing over all positive divisors of a. If d(a) denotes their number, then sum_{m|a} m^(-1/2)<=d(a) and sum_{m|a} sqrt(m)<=sqrt(a)d(a). The divisor sum bound sum_{a<=Y} d(a)<=Y(1+log Y) implies, by partial summation, sum_{a>=1} d(a)a^(-3/2)<infinity and sum_{a<=A} d(a)a^(-s)=O(A^(1-s)(1+log A)) for s=1/4,3/4. Thus the combined error in the nonprimitive count on these intervals is
```
O(sqrt(n)/H + n^(1/4) sqrt(H) A^(1/4)(1+log A)
              + n^(1/4) A^(3/4)(1+log A)).
```
The three powers of n at the chosen A,H are 3/8, 29/80 and 2/5. Floors only change absolute constants. Replacing each M_a by sqrt(n) delta_a adds at most A. Adding both the excluded bases and the omitted series tail costs O(sqrt(n)/sqrt(A+1))=O(n^(2/5)). This proves the claimed estimate for the nonprimitive part.

## 4. Reducibility of primitive quadratics adds only a lower-order term

On I_a, a primitive quadratic which is reducible over Q factors as (r Z+s)(t Z+w) with integers r,t>0 and rt=a, by Gauss's lemma and a choice of simultaneous signs. Both s,w are nonnegative: their product is v>=0; if both were negative the middle coefficient would be negative, and if one is zero the middle coefficient forces the other to be nonnegative. This includes zero constant term, zero middle term, and repeated roots.

Evaluating at the base gives one ordered divisor pair n=D_1 D_2:
```
D_1 = r b+s,   D_2 = t b+w.
```
This is only a counting map, not a way to determine the unknown factors of any input. For a fixed D_1,D_2,r,t, put B_* = min(D_1/r,D_2/t). Any such base has b<=B_*. Both remainders are at least r(B_*-b) and t(B_*-b), respectively, whence
```
a (B_*-b)² <= s w = v < b <= sqrt(n).
```
The number of integer choices of b is O(1+n^(1/4)/sqrt(a)). There are d(n) ordered divisor pairs and d(a) choices of r,t; allowing multiple representations of the same base can only enlarge the upper bound. Sum over a<=A. Partial summation gives
```
O(d(n) (A + n^(1/4) sqrt(A))(1+log A)).
```
For completeness d(n)=O(n^(1/40)): for each prime p>=2^40 and exponent k, k+1<=2^k<=p^(k/40), while for each of the finitely many other primes the ratios (k+1)/p^(k/40) are uniformly bounded. With A=floor(n^(1/5)) this bound is O(n^(3/8)(1+log n)), smaller than the main error. The discarded bases at a>A were already bounded without any reducibility assumption. Combining §§3–4 proves the pointwise theorem.

## 5. Bands and limiting law

For a fixed prime p and large q distinct from p, the summands indexed by a<q in G(pq) depend only on the flag p|a. The uniform tail therefore gives limit K_p. More quantitatively, for any set of selected prime flags, the union bound and delta_a<=1/(2 a^(3/2)) give
```
G <= sum_{selected p} K_p,     K_p <= zeta(3/2)/(2 p^(5/2)).
```
One also has K_p = zeta(3/2)/(2p^(5/2)) + O(p^(-7/2)), by expanding delta_a at large a and summing. Thus a second prime q contributes at most K_q to the fixed-p band. If all selected primes are >=P, the bound is O(P^(-3/2)) even summing over all integers >=P. This proves the zero normalized frequency along sequences with least prime divisor tending to infinity. It does not say the unnormalized count stays bounded.

Let (X_p)_p be independent Bernoulli variables of means 1/p, and replace every flag p|n by X_p in the series defining G. Denote the resulting bounded random variable by G_*. For a fixed A the truncated arithmetic G depends only on the finitely many flags p<=A. It is periodic modulo the product of those primes. The Chinese remainder theorem gives exactly the independent Bernoulli distribution of those flags over one period. Uniform averaging up to X converges to that distribution as X tends to infinity for the fixed A. The omitted series has absolute size at most (A+1)^(-1/2) both arithmetically and randomly. Let A tend to infinity after X for any bounded continuous test function on [0,1]. Uniform continuity and the pointwise error therefore yield weak convergence of F(n)/sqrt(n) to the law of G_*.

There are no atoms. To see this, in any finite prime range realize each X_p as Y_p Z_p with independent Y_p of mean 2/p and independent fair bits Z_p; all variables are independent across p and of the flags outside the range. Conditional on the Y_p's and the exterior flags, the choices of Z_p where Y_p=1 are equiprobable. G_* is strictly increasing in each of these bits: the term a=p alone increases by delta_p/p, and all other terms are nondecreasing. Thus any fixed value corresponds to an antichain of the active fair-bit subsets. For K active primes Sperner's bound is binom(K,floor(K/2))/2^K, tending to zero as K tends to infinity. The mean of K tends to infinity by divergence of the prime harmonic sum; its variance is at most its mean, so K tends to infinity in probability by Chebyshev. The averaged bound tends to zero because it is bounded by 1 and tends to 0 as K diverges in probability. This proves nonatomicity. Consequently the empirical distribution functions converge at every real threshold.

For comparison with the earlier mean theorem, E[c_a(X)] = 1-product_{p|a}(1-1/p²) by independent flags. Using boundedness then partial summation, the mean coefficient for sum_{n<=X} F(n) is (2/3) E[G_*], exactly the previously proved coefficient. The dedicated all-integers proof in that note has the sharper O(X^(4/3)) error for the sum; there is no improvement to its summed remainder from this pointwise argument.
