# Sparse integer digits on unit-spectral graphs

The alphabet can have just two digits per edge and rank-deficient pointwise differences. The transported differences must generate a full-rank orbit lattice, and zero must lie in the relative interior of the digit convex hull. Orbit lattices may differ across vertices.

An exact lattice local limit argument on fixed legal return schedules gives the full-observation split-state volume times the actual number of compatible cosets, and the exact partial-observation exponent at each compatible phase. The latter is polynomial to compute in the original model if the residue quotient is trivial, otherwise in the explicit finite residue model. No volume algorithm is claimed.

`UPSTREAM.md` pins two proof inputs. Replays need only standard Python.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_residue_fibres.py
python3 -B verify_segmented_reserve.py
```
