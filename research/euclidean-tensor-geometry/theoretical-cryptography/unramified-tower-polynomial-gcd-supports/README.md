# Joint polynomial gcd supports in every unramified local degree

Fix a Galois field and an admissible Frobenius table of joint finite polynomial gcd valuations. This note classifies the exact possible tables over the unramified tower at each of finitely many designated primes, while preserving the defaults at every other prime and every unramified local degree.

The entire support is eventually a function of the gcd of the local degree with one fixed integer. The finite initial panels may differ. The exact compatibility tests are divisibility inclusions, a common content lower bound attained in every tail panel, and decomposition-group restrictions on the additive directions of each shifted monoid.

The proof separates classical uniform elimination and finite-field Galois stratification from the explicit inverse construction. It does not prescribe Haar probabilities or tables over ramified input extensions at the designated primes. See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md).

Replay the independent checks using `python3 -B verify_tower_fixture.py` and `python3 -B verify_orbits_and_divisibility.py`. Outputs are in [RESULTS.md](RESULTS.md).
