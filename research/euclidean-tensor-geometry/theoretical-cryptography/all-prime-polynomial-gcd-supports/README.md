# All-prime realization of polynomial gcd valuation supports

Fix a Galois field and an admissible Frobenius table of joint polynomial gcd valuations. At each prime take the intersection of the table entries over its decomposition group. We classify exactly which supports can replace these defaults at finitely many stipulated primes: each replacement must be a nonempty finite union of translates of finitely generated additive monoids contained in the relevant intersection. The translates themselves are unrestricted.

The construction realizes the defaults at **every** other prime, including ramified primes; it creates no new exceptions. An integral-algebra selector variant also realizes the same table over every finite local extension at each undesignated prime unramified in the original Galois field, with the expected Frobenius power. The theorem concerns sets of finite valuation vectors, not Haar measures, exact densities, or the least number of parameters.

See [PROOF.md](PROOF.md) for the theorem, arbitrary-prime necessity, two constructions, a Presburger decision criterion, and the explicit quadratic example. [UPSTREAM.md](UPSTREAM.md) distinguishes the classical pieces from the joint realization result.

Replay the independent finite tests with `python3 verify_local_supports.py` and `python3 verify_selectors.py`. The expected transcripts are in [RESULTS.md](RESULTS.md).
