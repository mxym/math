# Least real lifting fields for finite rational projective groups

A finite subgroup of PGL_d(Q) has a unique least field for any finite
real linear lift in its given projective coordinates. It is generated
by the positive d-th roots of the absolute determinants, and its
degree is the cardinality of the determinant-class image.

Over a cyclotomic field containing the necessary traces and scalars,
the further degree divides d^2. Equality requires a power-of-two
dimension and is attained for every such dimension. In odd
dimension the absolute degree is at most d, sharply; at equality
the normalized group has a regular signed-monomial form over R.
Otherwise the absolute degree need not divide d.

PROOF.md gives the argument; UPSTREAM.md distinguishes the classical
radical and representation tools from the lifting-field application.
This is not a statement about arbitrary complex lifts, or about
changing the projective coordinates over an extension.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_integer_models.py
python3 -B verify_twist_tables.py
```

Compare stdout to RESULTS.txt. The checks use only the standard
library and validate exact model examples, not the universal proof.
