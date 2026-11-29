# Minimum degree of a faithful matrix specialization

The parameter of a finite normalized nilpotent rational matrix group can be specialized to a single algebraic number of the exact least degree prescribed by the actual unipotent logarithm rank. The same minimum governs arbitrary polynomial quotients, including repeated points, and simultaneous observations at rational points. A simultaneous local valuation certificate preserves all semisimple directions without raising the degree; the spectral field may be larger than the observed point's field.

The proof includes a finite exact algorithm for the least degree and for a certified minimal-degree sample. It does not bound the certificate search time or claim the previously known qualitative faithful specialization theorem.

Read `PROOF.md` and `UPSTREAM.md`. The two independent Python fixtures use the standard library only:

    python -B check_ranks_and_kernels.py
    python -B check_trace_and_local_places.py

Their combined exact output is `RESULTS.txt`.
