# Exact split memory at unit constrained spectral radius

For a strongly connected finite labelled graph with integer unimodular maps and a rich fixed integer digit alphabet, test from the original graph whether homogeneous legal words have joint spectral radius one. On this boundary full equality has a leading split-state count given by the intersection of forward and backward shapes. A finite cover constructs the shapes but adds **no** phases to the original count. Partial equality has a precise polynomial-growth exponent, found by binary exact-length matrix-span composition without listing the cover or exponentially long words.

`PROOF.md` proves the finite-holonomy theorem. `BASE.md` is the independently checked common-unipotent theorem it invokes, byte-for-byte from the fixed predecessor. The claim concerns the precise integer graph model in these two files.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_cover_deck.py
python3 -B verify_compressed_paths.py
```
