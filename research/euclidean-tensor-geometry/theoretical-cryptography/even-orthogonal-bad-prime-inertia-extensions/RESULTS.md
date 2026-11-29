# Exact finite consistency checks

`verify_orthogonal_orbits.py` independently constructs the complete groups of regular split and nonsplit four-dimensional quadratic forms over `F2`. It lifts by a generic first-order form correction over `Z/4`, not the proof's flagged lifts. In each sign it checks the central pushout derived group over every nonzero coadjoint orbit; output columns after the heading are tester label, orbit size, stabilizer order, and derived order.

```
split O4 residue order 72
1 18 4 1
2 6 12 3
6 9 8 2
12 6 12 3
13 12 6 3
14 9 8 2
31 2 36 9
33 1 72 18
PASS all 64
nonsplit O4 residue order 120
1 10 12 3
2 15 8 2
7 10 12 3
12 15 8 2
13 12 10 5
33 1 120 60
PASS all 64
```

`verify_nilpotent_primary.py` works in dimension six. It constructs the full orthogonal centralizer of an actual alternating self-adjoint nilpotent with two chains of length three by independent enumeration of all rectangular-polynomial intertwiners, lifts by exact quadratic-form correction and checks the central pushout. It also directly tabulates the parity distinction behind the terminal plane. These programs use only the Python standard library.

```
O6 two length-three chains / stabilizer / tested commutators / derived: 2 32 1024 4
singular-space zero counts, split/nonsplit: 3 1 10 6 36 28 136 120
```
