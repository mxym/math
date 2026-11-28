# Output maps on cyclic prime-power state rings

For linear word series whose source states are over cyclic prime-power rings, this note gives the sharp worst-case dimension of an output table over a target field. Compatible components use finite Newton (binomial or Mahler) degree, not the base-prime digit sum for finite **fields**. In other characteristics the exponential cost is controlled by the table's active additive conductor profiles, which can be smaller than the full residue modulus.

The proof pairs an integer Newton feature lift with exact Boolean-cube rank and a primitive-lift Fourier lower bound. It also gives exact fixed-ring binomial polynomials for the point-hyperplane ranks of Łaba–Trainor (2025): full homogeneous rank in every dimension, primitive and affine ranks once `(p-1)n > p^k-1`. The fixed coefficient matrices do not grow with dimension. Smaller primitive exceptions are computed directly, and there is no uniform efficiency claim as the ring size grows.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md), and [RESULTS.md](RESULTS.md). Replay with Python 3 standard library:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_newton_lifts.py
python3 -B verify_conductors.py
```
