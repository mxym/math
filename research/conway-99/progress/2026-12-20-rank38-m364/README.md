# Three independently replayable terminal orbits in a two-aligned zero-partner triangle-root chart

Zhang, Yongxian. Conditional on an SRG(99,14,1,2) of mod-seven Seidel rank 38, three rooted terminal-permutation orbits in the specified two-aligned wing chart M364 are impossible. The coarse matrix rows give the destination axes of the two old sites in each source axis: (1,1),(2,3),(0,4),(2,5),(3,5),(0,4), numbered 0 to 5. The central triangle therefore has zero transversal triangle partners for each of these three endpoint orbits. Other triangles in the configuration DO have prisms: each of the two aligned bridges produces six known prism pairs. No claim here concerns every root or all globally prism-free graphs. The 2048 oriented endpoint permutations under the chosen normalization split into 32 orbits of 64 by flips of the six mate pairs, not graph automorphisms. This packet closes masks 0, 2 and 6, or 192/2048; the reverse coarse orientation is not counted anew.

**Update:** [Masks 4 and 8](mask4-and8-receipt.md) are now also fully excluded, raising the total to five of 32. [Masks 36 and 62](mask36-and62.md) raise it to seven. [Masks 10, 12 and 54](mask10-12-54.md) raise it to ten of 32 (640 of 2,048 transfers).

## Included files and reproducible commands

Use ordinary Linux Python 3.10+ with NumPy, and a C++17 compiler with GCC/Clang-style `__int128`, on a little-endian machine with 64-bit `long long`. No external SAT solver, graph software or downloaded binary. File names below refer to the suffix after the shared publication-directory prefix. Build with assertions enabled (do **not** use `-DNDEBUG`).

```sh
python axes.py
c++ -O3 -std=c++17 star.cpp -o unitwing
c++ -O3 -std=c++17 tern-star.cpp -o ternwing
OPENBLAS_NUM_THREADS=1 python unit-runner.py --data data.py --exe ./unitwing --mask 2
OPENBLAS_NUM_THREADS=1 python unit-runner.py --data data.py --exe ./unitwing --mask 6
OPENBLAS_NUM_THREADS=1 python unit-runner.py --data tern-data.py --exe ./ternwing --mask 0 --ternary --mode 0
OPENBLAS_NUM_THREADS=1 python unit-runner.py --data tern-data.py --exe ./ternwing --mask 0 --ternary --mode 1
```

See `theory.md` for the prism chart, the grounded real Schur form, area of the 38-dimensional comparison, footprint / matched-eight-neighbor constraints and final distinct-word threshold. See `ternary.md` for the extra isotropic old vector, its zero/nonzero images, residual ternary forms, stabilizers and number of distinct vector orbits per word in mask 0. Input builders `data.py` / `tern-data.py` use rational exact integer generators, accelerated with bounded integral NumPy arrays. An independent standard-library `portable-data.py` can also export the same binary input layout. The C++ source, not any compiled executable, is the deliverable. All native job invocations made by the runner use a zero node cap. The result text distinguishes individual root words, finite orthogonal orbits over a word, and disjoint normalized masks.

Each root has exactly one common far neighbor for wing sites 2 and 5. The 1045 anchored word IDs are the contiguous interval [26358,27403). The compact runner independently reconstructs the required ID set and the expected number of root-vector orbits; it fails on an omitted ID, duplicate orbit, cutoff or unexpected status within the requested mode. Both old-null mode runs in the four-command list are essential to the mask-0 conclusion. `WITNESS` denotes only a feasible *partial* star and must never be read as an existence proof; to close a case there must be none. Individual receipts: `mask0-receipt.md`, `mask2-receipt.md`, `mask6-receipt.md`. Off-path synthetic probes test both positive and negative routes without claiming an actual 99-point extension; see `probe.md`, `probe-51.py` and `probe-tern.py`. The identity of the raw logs from two equivalent but independently normalized old bases need not coincide when their finite residual coordinates chosen on each word differ; the coverage check and the stored word-level outcomes are primary; masks 0 and 6 have hashes for the exact generic runner convention.
