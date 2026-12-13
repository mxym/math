# Conway 99: a four-page double-support obstruction

In a hypothetical strongly regular graph with parameters (99, 14, 1, 2), consider a triangle in four induced rook grids. For the explicit hidden matchings and support pattern specified in the archive, the two hidden pairs at the third root cannot both support page 0. This excludes only that fixed combination. It does not exclude the registration with a single support or improve the bound of 63 grids.

The key extra constraint is that if a child lies in satellites at distinct roots, its diagonally opposite child in each satellite is forced into the projection class of the other satellite's page. Enumerating the local packets subject to this constraint gives an integer certificate for a 526-row, 545-column relaxation: all entries of the multiplier times the matrix are nonnegative, but its product with the target is −8. Omitting the new constraint leaves an explicit feasible control for the weaker system, not a graph.

Archive SHA-256: `e93f56ee5bb262fd8edc6ab369bfbad5fb8cbdfb987f7ca96c7af3cd12e2116c`.

```sh
tar -xzf conway99-24-double.tar.gz
cd conway99-24-double
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp actual.out check.out
```

The archive README gives the full hypotheses and derivation; the check uses only the Python standard library.
