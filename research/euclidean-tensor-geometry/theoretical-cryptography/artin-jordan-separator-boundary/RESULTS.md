# Exact finite replays

```text
48 unprojected multiplication-rank panels, 4 fixed separator algebras, square-zero and block counts PASS
52 no-carry Boolean panels, 218 matching assignments, indexed slack bijection PASS
```

The first verifier constructs multiplication in the unprojected
monomial basis of the tensor algebra (not the split sector basis
used by the proof). It verifies square-zero on every column and
recovers the block multiplicities by exact rational rank. It covers
a nonreduced nonsimple direct product, two monogenic local examples,
and a nonmonogenic local example. The second tests the classical
digit stage by subset-sum dynamic programming and an explicit slack
map, including repeated literals, a tautology, an empty clause,
and unsatisfiable formulae. The finite fixtures are not premises of
the reduction.
