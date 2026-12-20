# At most one physical matching edge can join a single shore's equal-label pair

Zhang, Yongxian · 2026-12-20

Scope: a hypothetical norm-14 Baker 8/56/35 decomposition in the binary-rank-14 block-T₀ Fano case. On the fourteen W vertices the physical edges form a perfect matching M. On either chosen signed shore (seven vertices) the neighbor labels on W are each used twice; their equal-label pairs form a second perfect matching π. In previous linked work k=|M∩π|≥3 was excluded. This package excludes k=2, proving k≤1 on each shore in this local class. It does *not* exclude k=0 or 1, the entire Fano class, or a 99-graph. It is not the distinct question of comparing the two shores' pairings π and ψ, nor the question of comparing either to the canonical disjoint-triple matching δ.

The fourteen three-subsets of seven Z₀ neighbors are extracted in lexicographic order by the 35-bit mask 2908840579. A pair of W vertices that are adjacent in M and share a positive label in π already have a common neighbor. They cannot also share a Z₀ neighbor (λ=1). The unique disjoint three-subset partner for each W vertex defines the perfect matching δ. Thus M∩π is a subset of δ. The order-42 automorphism group of the set of fourteen triples acts transitively on unordered pairs of δ-edges: the stabilizer of the normalized two chosen edges has order 2; 42/2=21 exhausts all pairs. With these two edges fixed, the remaining ten vertices have 279 permitted matchings (no pair may have two common Z₀ neighbors). Choose ordered distinct-edge-disjoint completions (positive matching, physical matching) on these ten vertices and quotient by the order-2 stabilizer. This gives 19,039 orbits and 793,674 weighted labeled geometries. There is no automorphism assumption on the full 99-graph. The full geometry file has SHA256 1866d917c45dd7faa106f11f87b038b1269a90f3f5e8334126a4f49d9d9bc3b4.

The first program fixes the positive labels up to the genuine GL(3,2) relabeling on the Fano shores (independent nonzero basis vectors go to 1,2,4; the third positive label is 3 if linearly dependent and 4 otherwise). It then constructs all negative label fibers subject to old common-neighbor budgets. Its mod-3 Gram restriction to the ternary-kernel test space has rank ≤3 and square discriminant if of rank 3. Partial assignments use a restricted subspace on which the unknown fibers do not change the Gram, so rejection there is necessary. The second C++ replay is the same rational 13-dimensional Schur test, projective-twin and required-pair sieve as for k=3, with portable unsigned 64-bit decoding. The 8 new isolated Z₁ labels have 28 edges in K₈: each must have two distinct compatible Y₂ twins. A deficit in any positive old common-neighbor cell, after deleting sites which cannot occur in any such pair, rules a seed out. Singular 13D cases use their exact nullspace followed by the one- and two-site Schur test and the same ternary necessity. Two rank-12 singular seeds needed an additional ternary twin test (of respective ternary ranks 3 and 2).

Totals: 595 contiguous chunks with 4,618,218 normalized ternary survivors (rank 1: 56; rank 2: 36,810; rank 3: 4,581,352). Of these, 3,428,815 fail rational pivots, 3 fail off-diagonal PSD, 248,814 lack an old cell, 940,498 fail forced-twin extension, and 88 are singular. All 88 are closed: 86 by kernel-compatible single-site capacity, 2 after ternary twin checks. The final two have zero capacity in three required old cells each; raw tuples for all 88 are included. No normalized survivors remain. Parent k=3 portable rank and proof context: https://github.com/mxym/math/commit/9270b95735bf214f2ca566f66af5a4976a10c731 ; see the later portable decoder correction and previous single-shore k=4,5 results. No successor result is assumed.

## Reproduce

Download [conway99-fano-k2-full.tar.gz](./conway99-fano-k2-full.tar.gz) (167,549 bytes; SHA-256 `a18c7cf9aab608948470394ff23c0a132fa0bed9f2f2f9cc4eaf2d28911294f7`). The 350 chunks affected by or overlapping the historical decoder change were rerun with the portable code and their two output streams compared byte for byte; the other 245 originally ran with the corrected executable. The historical matching stream manifest SHA-256 is `d4ec0b46a88f544af5e9e3843bad60e7355fe0969d37390f0a1294e7385719a3`.

Requirements: Python 3 with NumPy and SymPy, a C++17 compiler with builtin parity/popcount, LP64 long, and GMP/GMPXX. Do NOT use -DNDEBUG. Regenerate and compare the exact geometries if desired:

    cp fano35-mate-two-geometry.dat expected-geometry.dat
    python fano35-two-geometries.py
    cmp expected-geometry.dat fano35-mate-two-geometry.dat
    c++ -O3 -std=c++17 fano35-partial-gram-fast.cpp -o stage1
    c++ -O3 -std=c++17 fano35-bulk-schur.cpp -lgmpxx -lgmp -o stage2
    python verify-fano-k2-complete.py 0
    python verify-fano-k2-complete.py terminals
    python verify-fano-k2-complete.py full

Each chunk id (0 through 594) can also be replayed independently, e.g. with xargs -P. Full stdout of both stages per chunk is checked against the included manifest; it is not necessary to trust gzip metadata or store millions of intermediate rows. Terminal-only verifies the 88 lower-rank rows without the long first pass. terminal-seeds.tsv can be joined to stage-1 row numbers and is checked as part of the full pass.

