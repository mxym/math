# Exact verification

`verify_split_weighted.py` compares the primary-message convolution over split dual-number separators with exhaustive full tensor ideal-rank moments. Fixtures include repeated child scopes, different child scopes, an empty separator, selective zero branches and a unique-value spectrum with nonreduced length.

```text
split ramified joins: 27 full-scheme jet comparisons, 27 with support/length difference
single-value fixture: support {7}, true scheme multiplicity 5
```

`verify_nonsplit_weighted.py` independently computes full quotient multiplication traces over the rationals. Its first family shares the same embedded quadratic field. Its second joins two quadratic fields with one embedding conjugated at the bag, keeps nontrivial nilpotents, and includes a collision of nonreal values and a zero-value fibre. It also checks exact Vandermonde stopping ranks and recovers the exponents from exact even moments.

```text
complex jet ranks: [1, 2, 3, 5, 8]; exact irreducible multiplicities: {1: 3, 2: 2, 3: 5, 4: 4}
complex jet ranks: [1, 2, 3, 5, 5]; exact irreducible multiplicities: {0: 12, 1: 13, 2: 4}
nonsplit exact rational quotient traces: 8 branches through power 8
```

In the second family the compressed characteristic polynomial is
`Z^12 (Z^2+1)^13 (Z^2+4)^4`. The exponents are true scheme lengths per value, not reduced point counts.
