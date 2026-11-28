# Replayed exact checks

The two binary Jordan examples use different cycle bodies and different output lattices. `verify_cycle_lattice_calibration.py` independently records the exact sets at each endpoint and checks the closed formulas and the lattice index from real length-three loops.

```text
paired=0: cycle-body area=1/24; lattice index=1; constant=1/24
paired=1: cycle-body area=1/6; lattice index=4; constant=1/24
exact closed and endpoint panels: 122 lengths across two graphs
```

`verify_cycle_schedule.py` compares the integrated maximum of cycle means against exact dynamic programming on the original graph, in four observation coordinates. It also replaces fixed cycle segments by legal based loops with connectors, and verifies exact constant/linear moment purifications on small intervals. These checks are finite demonstrations, not a validation of all possible switch patterns.

```text
exact time-dependent support: 288 endpoint/direction panels
legal based cycle rounding: 72 graded comparisons; 36 linear-moment purifications
```
