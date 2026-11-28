# Sharp d-regular matrix bounds and mixed-length chain-module centralizers

We prove the bound proposed by O'Meara--Clark--Vinsonhaler in their 2011 book, Section 6.11: a commutative algebra of N-by-N matrices containing a d-regular matrix has dimension at most (d^2+1)N/(2d). Here d-regular means all geometric eigenspace dimensions are at most d, not a bound on the number of algebra generators.

The result is sharper in two ways. Writing N=2dh+r with 0<=r<2d, the exact largest dimension is N+h(d-1)^2+floor(max(r-2,0)^2/4), with a nilpotent witness over every field. For a specified matrix the proof gives a separate exact formula in its rational primary cyclic lengths. The same theorem determines the largest commuting set in the endomorphism ring of an arbitrary finite direct sum of cyclic modules over a finite chain ring, even in mixed characteristic and without a coefficient field.

* [PROOF.md](PROOF.md): full statements, proof, and explicit attaining constructions.
* [UPSTREAM.md](UPSTREAM.md): original book location, identified earlier results, and scope.
* [RESULTS.txt](RESULTS.txt): exact small-ring, integer-optimization, and matrix-witness replays.

Run these standard-library-only verifiers with Python 3.9 or later:
```sh
sha256sum -c SHA256SUMS
python3 -B verify_small_endomorphism_rings.py
python3 -B verify_split_and_regular_bound.py
```
The note does not classify all maximizing subalgebras, solve the distinct fixed-three-generator Gerstenhaber problem, or give the largest abelian subgroup of the general mixed-length automorphism group.

The first replay's columns are the prime, the cyclic-length tuple, and (size of the quotient by scalars, number of commuting submodules containing the scalars, number of maximum submodules, maximum composition length).
