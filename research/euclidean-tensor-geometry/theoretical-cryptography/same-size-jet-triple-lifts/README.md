# Same-size jet duality and commuting families in dimension seven

Every finite pairwise commuting family of matrices of size at most seven lifts through any commutative ring surjecting onto its residue field. The proof works over small fields, including `F_2`, without passing to a field extension, and over general kernels rather than only square-zero ones.

For square-zero extensions in any size, the obstruction for a commuting triple is trace-dual to the first-jet obstruction for a commuting pair of the same size, point by point over each fixed pair. An exact negative jet replay uses De Clercq's known size-190 characteristic-three triple, not a new nonlifting triple.

We do not settle the unrestricted characteristic-two three-matrix question or assert any general lifting result in size eight.

- `PROOF.md`: the duality and minimum-dimension bound, with exact hypotheses.
- `UPSTREAM.md`: primary source locations and scope.
- `RESULTS.txt`: exact finite fixture output.
- `check_seven_dimensional_lifts.py` and `check_trace_dual_negative.py`: Python 3 exact replays.

Run both scripts from this directory; check the frozen bytes with `sha256sum -c SHA256SUMS`.
