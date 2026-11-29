# A trace monoid of correlated probability tensors

A law on one fixed letter-count fibre factors uniquely into its indecomposable independent probability tensors, up to adjacent swaps of atoms with mutually independent letters. The atom heap is recoverable in deterministic polynomial bit time from an explicit list of traces and masses. It represents *all* independent prefix cuts as order ideals.

[PROOF.md](PROOF.md) gives the crossed-cut Levi property for probability tensors and the SCC algorithm combining chronology with exact multiaffine polynomial independence. A parity example shows why ordinary pairwise marginals do not suffice. No optional-factor result on arbitrary disconnected masks or compressed inputs is asserted.

Run `sh replay.sh` for both finite exact checks; see [UPSTREAM.md](UPSTREAM.md) for the distinct known ingredients.
