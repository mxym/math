# Scalar chart 206: complete obstruction

Zhang, Yongxian.

For the H+B exceptional 18+18 wing with rank 38, chart `rep -1 190 16` cannot occur. This is not an exclusion of all H+B, rank 38, or an assertion about the binary output rank.

Of 8,882 raw six-contact footprints, the 125 Boolean and 22 unit-cost observations retain 8,508. The required-neighbor-range test makes no additional deletion here. Nonflat observation 19 has precisely one genuine far point in its exceptional values −1 or 2. Its 40 possible old footprints are listed in `anchor-206.txt`. Under each there is a compulsory physical old site whose ten exterior neighbors cannot be chosen: 40/40 complete empty-star searches, total 23,692,999 nodes; largest 1,365,488. No unfinished root or cap-based rejection. All successful certificates are in the first physical root tried on that footprint.

In a writable copy of this scalar-extra directory, also place `pair-11.txt`, `pair-11h1.orbits`, `prepare_grams.py` and `anchor_verify.py` from [scalar-star](../scalar-star/), then run `python3 replay.py 206`. The replay uses the published fixed-root `forcedstar3.cpp` and checks each node count. The first complete pass used the automatic root version with a four-million-node allowance, not reached on any certified root. Raw log SHA-256: b002f8fcd2c20ec4ef4ed2ac75df339ca8a86c2c9ea7b927ef2ef4a4a9e5de03. The independent fixed-root rerun has now completed all 40 cases; the two 80-line receipts matched byte for byte.
