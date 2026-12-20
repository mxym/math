# An improved rank-40 bound using the three-root extension theorem

Zhang, Yongxian · 2026-12-20

The [four-root exclusion](../../four-root-exclusion/README.md), which follows the earlier four-pair cap, proves that **every** integral marked extension has at most three opposite root pairs. At mod-seven rank 42 every integral norm-14 negative eigenvector belongs to the zero class of the anisotropic binary discriminant, so the already known full bound there is three pairs, or six signed vectors.

At rank 40, use the [same dictionary between roots and projected isotropic lines](../2026-12-20-rank40-shell-65/) but substitute the stronger cap: if there are c radical lines, all three colors over one isotropic projective point together have at most 3−c lines. Indeed they and the radical roots lift simultaneously to one integral marked extension. In particular each individual color has multiplicity m≤3−c. The [finite color Schur and trace conditions](../2026-12-20-rank40-shell-73/) still apply. They bound the total by 63,57,50,3 when c=0,1,2,3 respectively. Run `python3 verify.py` to reproduce the exact rational count scan.

Thus rank 40 permits at most **63 opposite pairs of norm-14 vectors**. This remains a shell bound: there may be no such vectors, so no entire Seidel rank is excluded.
