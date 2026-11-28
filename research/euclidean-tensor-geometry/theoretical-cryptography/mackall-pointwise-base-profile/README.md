# A pointwise arithmetic profile for Mackall's base count

Let F(n) be the number of bases 2 through floor(sqrt(n)) in which the base-digit polynomial is nonprimitive or reducible. In addition to the mean asymptotic proved in the preceding note, each individual n has an explicit leading-order profile: F(n)/sqrt(n) differs by O(n^(-1/10)(1+log n)) from a convergent series depending only on which primes divide n.

This explains the limiting bands at fixed small prime divisors and shows that the normalized count tends to zero when the least prime divisor tends to infinity. It also gives a nonatomic limiting distribution over integers by replacing the prime-divisibility bits with independent Bernoulli variables of means 1/p. These are statements about a counting statistic, not about finding a base, a factoring algorithm, or practical input distributions.

See PROOF.md and UPSTREAM.md. The two scripts are fixed toy arithmetic checks and do not implement a factoring procedure.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_digits.py
python3 -B verify_profile.py
```
