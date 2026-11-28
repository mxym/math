# Exact finite checks

Run `python3 -B verify_box_formula.py` and `python3 -B verify_graph_bonds.py` (standard library only).

```
76 rational subspace-width panels; 912 feasible vertex probes; 558 sharp failures PASS
43 connected graphic panels; 473 integer roundings; 23 largest-bond witnesses PASS
```

The first script uses rational linear elimination and enumerates bounded-polytope vertices to check the upper feasibility and lower obstruction centers independently of the elementary dual box test. It includes zero and full spaces, codimension-one lines with unequal coefficient magnitudes, coordinate constraints, and strongly asymmetric rational widths. The second works directly with graph routing and enumerates integer roundings in each tested box. It checks all connected simple graphs on up to four labelled vertices, the explicit bond-supported witness, and a distinction between the largest bond and the largest ordinary cut. These are reproducible finite checks, not proofs over all real centers.
