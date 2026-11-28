# Finite scheme length across Artin separators

Counting geometric points forgets nilpotents. This package instead computes the dimension of the coordinate algebra over the rationals.

At fixed bag width, monogenic ambient separators admit an exact polynomial-bit algorithm. It exchanges only the multiplicities of cyclic elementary-divisor blocks. For any fixed nonmonogenic separator algebra, the same exact degree problem is #P-hard even on width-two path decompositions with that separator. A separate six-dimensional example is hard at width one with a fixed finite set of local coefficients. In the hard reductions the reduced point count is known and local scheme lengths are only one or two.

The precise model, proofs, and limitations are in [PROOF.md](PROOF.md); [UPSTREAM.md](UPSTREAM.md) distinguishes earlier structure algorithms and counting methods. This is finite algebra and computation, not an integer-factorization or cryptographic result.

Replay with Python 3 (standard library only):

```sh
sha256sum -c SHA256SUMS
python3 -B verify_monogenic_messages.py
python3 -B verify_nonprincipal_barrier.py
```

The finite checks complement the proofs; they do not establish complexity.
