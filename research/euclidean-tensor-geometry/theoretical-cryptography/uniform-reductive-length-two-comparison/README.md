# The reductive length-two representation comparison at every prime

For every reductive group scheme with connected geometric fibres over a finite local square-zero ring, every first-congruence kernel character extends to its inertia group. The complex irreducible-degree multiset depends only on the residue group scheme and the dimension of the square-zero ideal. In dimension one this settles the arbitrary-prime length-two question in the opening paragraph of §5 of Stasinski--Vera-Gajardo, including the exceptional bad-prime cases.

The proof uses an optimal parabolic to handle a nonclosed coadjoint orbit. For a toral tester in a closed orbit, a finite Sylow subgroup fixes a Borel of the connected stabilizer. To lift it, the proof enlarges the positive root set, even if the residue stabilizer's roots do not close over the thick ring. A weighted inversion phase cancels the remaining Tits signs at residue characteristic two.

See [PROOF.md](PROOF.md), [UPSTREAM.md](UPSTREAM.md), and [RESULTS.md](RESULTS.md). The standard-library-only checks are

    python3 -B verify_weighted_tits_lengths.py
    python3 -B verify_normalizer_matrices.py

No splitting of the entire reduction extension, equality of character tables, or comparison at more than one square-zero layer is asserted.
