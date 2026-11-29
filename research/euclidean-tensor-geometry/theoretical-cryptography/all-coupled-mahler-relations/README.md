# All algebraic relations of signed coupled Mahler observations

This research note determines the entire Laurent relation ideal for normalized
formal units satisfying a signed coupled **multiplicative** Mahler system over
`Q` or `F_p`. The coupling may be singular or have any spectrum. The base
is a common scalar radix (not a pure power of `p` in characteristic `p`) or
a nonnegative mixed toric exponent substitution satisfying the stated
expansion and Smith margin. See [the precise theorem](PROOF.md#1-the-missing-geometry).

In these ranges the only relations come from the already computable saturated
lattice of rational monomials. Equivalently, an integer monomial complement is
algebraically independent even when the system is not diagonal. The proof
uses actual formal fixed fields, norms on the unipotent bands, and positive
weighted tropical geometry to separate those bands. It does not assume a
diagonalization over the integer lattice or a separable output isogeny.

The compact relation description has the bit complexity of the preceding
lattice solver; dense expansion of the ordinary polynomial ideal is not part
of that claim. Pure scalar Frobenius has the earlier finite Kummer
description, not this transcendence statement. There is no claim about
relations at specialized values or arbitrary algebraic substitutions.

- [Proof](PROOF.md)
- [Exact dependencies and prior art](UPSTREAM.md)
- [Frozen replay output](RESULTS.txt)

From this directory, with Python 3 and no dependencies:

```sh
python3 verify_unipotent_supports.py
python3 verify_tropical_bands.py
sha256sum -c SHA256SUMS
```

The scripts check exact finite identities, not the geometric proof.
