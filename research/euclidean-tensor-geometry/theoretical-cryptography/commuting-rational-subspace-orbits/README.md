# Finite joint rational subspace orbits

For pairwise commuting invertible rational matrices acting on
a rational subspace of a \(d\)-dimensional space, the largest
finite joint orbit has exactly \(6^{\lfloor d/2\rfloor}\) points.
This bound is sharp at every proper nonzero subspace dimension.
At equality the orbit group is a product of cyclic groups of
order six, and the generated semisimple algebra has only
Eisenstein quadratic factors and, in odd dimension, one rational
factor.

The proof passes from the matrices to a quotient of the unit
groups of finite étale algebras; the field-level torsion bound
is classical. The acting matrix group itself can be infinite.
The theorem is about arbitrary finite commuting families,
not simultaneous membership in a finite matrix group.

Replay with Python 3.9 or later and standard library only:

    sha256sum -c SHA256SUMS
    python3 -B verify_cyclic_bound.py
    python3 -B verify_matrix_orbits.py

The two scripts give finite checks of the arithmetic budgets
and exact rational orbit constructions. No actual systems,
keys, or integer-factoring problem are involved.
