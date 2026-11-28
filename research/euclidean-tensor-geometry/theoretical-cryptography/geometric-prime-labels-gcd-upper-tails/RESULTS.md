# Exact fixture replays

Requires Python 3 with only the standard library. Both commands exited with status 0.

```text
$ python3 verify_local_masses.py
coordinate histogram cells: 400
nonsplit-panel root tests: 85668
exact local correction and tilted residual identities: 16
$ python3 verify_weighted_product.py
exact weighted-product coefficients: 40000
harmonic summatory error checks: 40000
local labelled exponent checks: 186
```

The local check enumerates capped coordinate-order cells and roots in residue rings to compare with the two configurations in §5. The second check independently enumerates weighted product coefficients and compares them with their multiplicative factor formula and the harmonic floor-sum bounds. The finite checks do not establish the analytic or birational theorem; those parts are proved in `PROOF.md`.
