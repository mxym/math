# Finite exact checks

```text
$ python3 verify_rectangular_volumes.py
dual mixed polynomial: 44 rectangle volume comparisons
opposite-face: 32; separate phases: 21; equal-phase Jordan: 5
$ python3 verify_lattice_and_inset.py
normalized lattice indices by gcds of minors: 72
exact lower-set inset witnesses: 72; arbitrary sparse failures: 3
```

The volume checker compares determinants for genuine mixed nilpotent directions across rectangular shapes, including very asymmetric examples. It also checks opposite expanding faces, distinct phases on a common face, and equal phases separated by stable powers in a nonreduced algebra. The arithmetic checker uses gcds of integer minors after explicit rescaling: the opposite prime-adic corners in a product algebra leave an index of three, and two separate primes with nilpotents leave a normalized index of two. Rational axis division and low-kernel rounding are tested on triangular and stair-shaped lower sets, as well as three failures outside the lower-set promise.

The exact comparisons are finite sanity checks, not numerical estimates of general constants. Both scripts use only the Python standard library. Run `sha256sum -c SHA256SUMS` to verify the six payload files.
