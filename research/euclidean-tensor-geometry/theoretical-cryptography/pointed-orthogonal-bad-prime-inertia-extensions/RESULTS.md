# Exact finite consistency checks

Both programs use only the Python standard library. The first checks the actual restriction in two rings, not only the Lie module. It enumerates the connected pointed subgroup from the split even quadratic ambient, lifts each residue by generic form/point correction, and compares the restricted set of matrices with an independent direct enumeration of the odd determinant-one group. It also checks the character obstruction on every nonzero kernel character.

```
split O4 residual / point / connected / SO3 / kernel / inertia-size sum: 72 12 6 48 8 144
mixed O4 residual / point / connected / SO3 / kernel / inertia-size sum: 72 12 6 48 8 144
```

The second computes actual polynomial radicals from Pfaffian minors over `F2[t]`, divides their gcd, and checks isotropy, the coincidence of the two annihilating spaces, and nondegeneracy on the quotient. It exhausts all 1024 testers on a five-dimensional hyperplane and uses fixed deterministic samples in dimensions seven and nine. Each last column lists ((coefficient span dimension, primitive degree), frequency).

```
2 1024 [((1, 0), 64), ((2, 1), 240), ((3, 2), 720)]
3 240 [((1, 0), 2), ((2, 1), 10), ((3, 2), 67), ((4, 3), 161)]
4 120 [((2, 1), 3), ((3, 2), 3), ((4, 3), 28), ((5, 4), 86)]
```
