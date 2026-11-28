# Exact finite checks

The four scripts use only the Python 3 standard library. Run them from this directory:

~~~text
$ python3 check_stable_children.py
cut orders / parents / persistent short children: 8 514 2460

$ python3 check_mass_reset.py
reweighted parents / jump-depth bounds / bridge-depth bounds: 521 135661 560903

$ python3 check_weighted_dividers.py
interval divider tests / finite weighted tails / crude prefix-cap failures: 17287 106567 4

$ python3 check_dense_pruning.py
pruned parent panels / within-hull children / strict-span mesh tests: 2058 15032 740
finite exponent panels / recurrence steps / maximum steps: 96 511 22
~~~

The first checker directly sorts orbit residues in long rational proxies for both nested cut orders and both signs of the convergent error. It verifies that the claimed short arcs are distinct, lie inside the claimed parents and are already full gaps at the release depth, remaining the same gaps at the end of the jump.

The second uses nonuniform inherited parent masses in further rational proxies, independently integrates the resulting weighted short arcs over ordinary sorted cells, exactly checks conservation and the reset in density, and checks representative early, stable and bridge depths against the power caps. Powers are compared by integer or rational fifth powers, without numerical tolerance. The third tests multiple divider-gap sums and finite tail estimates using exact dyadic proxies for power order 2. In all four panels the older single-prefix bound fails at the chosen exponent, but the sum-of-gaps estimate still bounds all tested weighted spans. The fourth verifies the exact per-parent cover split in both cut orders, strict interior hits from a translated convergent block, and finite termination of the deterministic exponent recurrence over 96 exact rational parameter panels. The rational proxies have no repeated cuts at any tested depth. The infinite construction and dimensions follow from the proof, not these tests.
