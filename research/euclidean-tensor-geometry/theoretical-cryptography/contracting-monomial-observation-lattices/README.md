# Contracting monomial observation lattices

Fix a nonnegative integer monomial base matrix with row sums at least two.
It may be singular and may have eigenvalues of modulus one or below one.
For rational origin-normalized labels and an arbitrary signed integer
coupling over Q or F_p, the theorem computes the full algebraic and rational
monomial lattices, the finite relative field degree, and compact rational
relation constants in deterministic polynomial bit time. It also gives
the whole Laurent relation ideal and the geometric observation coset.

The new tools are stable-lattice reduction, bounded initial-form cycles
using positive weights that kill the generalized periodic space, and exact
restriction to the ordinary periodic lattice for the formal fixed field.
The earlier divisor envelopes extend to the surviving spectrum; the
apparently new degree-one Frobenius traps cannot be origin-admissible.
No value specialization or claim for variable base dimension is made.

```sh
python3 verify_stable_weight_geometry.py
python3 verify_singular_radicals.py
sha256sum -c SHA256SUMS
```

See [PROOF.md](PROOF.md) for the theorem and [UPSTREAM.md](UPSTREAM.md) for
sources and scope. Both replay scripts are finite exact illustrations;
the proof, not the tests, gives the claims at unrestricted input sizes.
