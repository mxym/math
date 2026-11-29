# Joint affine contact zeta functions at every prime

For finitely many affine row blocks over a local valuation ring, give each block its own variable and record the valuation of its smallest coordinate. We determine the exact reduced denominator of the resulting contact generating function.

- The factors are precisely the connected closed block sets whose common zero set actually meets the integral domain. This works also at bad reduction and for vector-valued blocks.
- At a positive convergence boundary, the order is the largest compatible family of tight flats. Tight but incompatible centers need not contribute jointly.
- Over all finite unramified extensions, the numerator is one polynomial in inverse residue size and the contact variables. For a fixed number of blocks its coefficients and factors are computable in deterministic polynomial bit time in the explicit unramified mixed-characteristic model.

[PROOF.md](PROOF.md) gives the argument, model, and precise scope. [UPSTREAM.md](UPSTREAM.md) records prior results, including the related scalar hyperplane weight-exposure argument.

Replay with Python 3 and no third-party packages:

```sh
sha256sum -c SHA256SUMS
python3 verify_affine_contacts_raw.py
python3 verify_affine_contacts_denominator.py
```

The first checker enumerates full small residue quotients. The second independently computes lattice probabilities by an augmented determinant formula, multiplies by predicted denominators, and checks compatible scale profiles. Exact expected output is in [RESULTS.txt](RESULTS.txt). Finite tests supplement the proof. No claim is made about arbitrary scalar specialization, monodromy, general polynomial maps, or varying-block polynomial time.
