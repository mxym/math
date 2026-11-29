# Exact replay

`python3 verify_unit_torsion.py`

```text
unramified/split exact power-kernel comparisons: 178
quadratic ramified exact checks and 2^2-kernel counts at length six: (342, (16, 16, 32, 32))
exact rational all-prime transient-window checks: 1185
```

The first script directly enumerates principal units in truncated unramified and split rings and in five actual quadratic mixed-characteristic rings. It compares exact repeated powering with the rational nearest-root formula, including the old quadratic pair at length six. The last line checks the predicted transient interval by exact rational breakpoint arithmetic for several primes; those checks supplement rather than replace the field construction in the proof.

`python3 verify_filtered_inverse.py`

```text
filtered-relation recoveries / threshold queries / largest corner count: (1596, 56694, 6)
mixed/equal combined coroot-sign cases: 8232
PGL2 over q=2, mixed/split length 1..3 (order/derived/linear): [[(6, 3, 2), (48, 12, 4), (384, 48, 8)], [(6, 3, 2), (48, 12, 4), (384, 96, 4)]]
```

The second script reconstructs standard single-relation filtered modules from count queries evaluated by computing the order of the relation element in a finite product of cyclic groups. It checks the sign and coincidence boundaries across combined coroot factors, and independently enumerates actual rank-two projective groups over six small rings to check the residual sign correction.
