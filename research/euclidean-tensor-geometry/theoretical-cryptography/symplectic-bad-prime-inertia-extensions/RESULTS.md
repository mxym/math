# Exact independent finite checks

These replays are finite consistency checks, not a substitute for the general proof. Both require only the Python standard library.

`verify_sp4_orbits.py` enumerates all 720 residue symplectic matrices, lifts them by exact Gram–Schmidt over `Z/4`, partitions all 1024 coadjoint functionals into orbits, and computes the derived group in the central pushout for every nonzero orbit. The first four columns are a binary tester label, residue orbit size, residue stabilizer order, and pushout derived order. The central involution never occurs in these derived subgroups.

```
1 15 48 12
2 60 12 3
4 45 16 2
19 20 36 9
20 180 4 1
22 180 4 1
23 60 12 3
40 60 12 3
41 90 8 2
42 120 6 3
133 15 48 12
184 90 8 2
186 72 10 5
258 10 72 18
275 6 120 60
PASS all 1024
```

`verify_surface_and_similitudes.py` independently enumerates the exact Sp_2 commutator distribution on every residue pair in the mixed ring `Z/4[e]/(2e,e^2)` and the split ring `F2[e,t]/(e,t)^2`. Multiplying those finite tables compares every target for all neutral residue tuples of genus one and two, not just their counts at the identity. It also directly checks central pushouts for all nontrivial GSp_2 congruence characters in both rings, including the scalar-annihilating subset for the projective quotient.

```
Sp2 dimension-two ideal: genus 1 / genus 2 fibres, then supported targets: 18 486 165 7221
similitude chars / scalar-annihilating / stabilizer sum / max derived: 255 63 330 3
similitude chars / scalar-annihilating / stabilizer sum / max derived: 255 63 330 3
```
