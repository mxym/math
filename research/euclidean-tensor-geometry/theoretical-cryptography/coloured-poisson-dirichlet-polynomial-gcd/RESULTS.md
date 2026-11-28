# Exact fixture replays

Both Python 3 scripts use only the standard library and exited 0.

```text
$ python3 verify_powerful_block_coefficients.py
powerful coefficient checks: 250000 nonzero support: 993
finite deleted-factor cases and full coefficients: 14 2744
$ python3 verify_dirichlet_colour_moments.py
exact GEM/Dirichlet moments by dimension: [9, 45, 165, 495, 1287, 3003]
powerful-example raw-mass moments: 21
```

The first script independently matches direct weighted pair counts with local integer coefficients and tests deletion of two fixed prime-power states in a finite model. The second gives exact moments of the colour totals using the stick-breaking recursion, then compares their powerful-example pushforward with direct integration. The scripts do not numerically infer the asymptotic probability theorem.
