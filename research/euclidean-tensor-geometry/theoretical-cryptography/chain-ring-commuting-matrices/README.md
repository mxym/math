# Commuting matrix algebras over finite chain rings

For a finite commutative chain ring of length e and residue order q, we determine the maximum size of a pairwise commuting subset of n-by-n matrices, identify all extremizers, and determine the largest commuting algebra outside the unique top algebra when e is even. For fixed ring and n, ordered commuting k-tuples under simultaneous conjugacy have an exact finite exponential spectrum. We give the leading coefficient for odd length and both leading terms with explicit coefficients for even length.

The even-length second exponent is the leading exponent minus 2n-3. A centralizer tradeoff in the residue field, proved by torus degeneration, makes this gap sharp. The field Schur bound and maximal-algebra classification are classical and are attributed separately. This note counts matrix tuples, not just tuples of units, and does not assume that the chain ring contains a coefficient field.

* [PROOF.md](PROOF.md): full proof and closed constants.
* [UPSTREAM.md](UPSTREAM.md): primary sources and scope.
* [RESULTS.txt](RESULTS.txt): exact finite replays.

Replay with Python 3.10 or later (standard library only):
```sh
sha256sum -c SHA256SUMS
python3 -B verify_small_ring_orbits.py
python3 -B verify_field_tradeoff_and_lifts.py
```
The first verifier exhausts 2-by-2 modules and orbit counts on small rings by scalar-quotient recursion. The second uses a different, full-matrix computation over the field and constructs the 3-by-3 outer lifts in both of the small chain rings with residue field F2. They are exact finite checks, not substitutes for the proof.

For the first replay, rows report the number of commuting scalar-containing modules, top algebras, largest outer algebras tested (only for even length), the top two adjacent coefficient slots, and the first four orbit counts including the empty tuple.
