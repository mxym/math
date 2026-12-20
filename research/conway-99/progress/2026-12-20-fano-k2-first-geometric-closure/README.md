# First complete two-aligned geometry via the 13-dimensional and ternary-border gate

Research progress, 2026-12-20. Zhang, Yongxian.

Within the norm-14 Fano/binary rank14 branch, **one entire ordered first-shore k=2 geometry** (π,M as specified, not fixing any opposite labels) is now excluded. The enumeration is over all normalized opposite pairings and Fano labels, not a chosen opposite pairing. There are 19,039 first-shore geometries, and no general k=2 conclusion from this example. K2 geometry #0 had 23,816,160 physically admissible normalized labels when exhaustively enumerated by the predecessor; 342 pass the first old ternary rank/squareclass test. A partial-prefix alternate enumerator gives the identical 342 with only 38,429 depth-six prefixes. Of the full 342, 340 have a negative old pivot; 1 cannot fill a positive W pair contact; the last cannot supply a legal twin anchor for its needed W pair. The [13-dimensional Schur method](../2026-12-20-fano-short-real-projection/README.md) and [ternary-border method](ternary-twins-endpoint-color.md) give the exclusion tests. Two independently implemented F3 elimination LP steps produce the same 342 in the same order. The hashes below distinguish the scalar source and fast-lut output. Codes in fano-thirteen-bulk-cpp and here allow full reproduction from empty directory.
```
RESULT 0 240 REJECT_FORCED 632 815 0 1627 5 0
RESULT 0 244 REJECT_CELL 38 103
42 0 3 1 2 5 6 7 12 9 13 8 11 4 10 5 6 3 2 10 0 1 13 11 12 4 8 9 7
fano35-mate-two-geometry.dat 1866d917c45dd7faa106f11f87b038b1269a90f3f5e8334126a4f49d9d9bc3b4
fano35-partial-two-first.txt 4baa4bd532c90f6180d5fcf766be7f41bb40914d89da00fbdf2bd81ebc248677
fano35-k2-first-bulk13.txt e3eb03c2dd74ed128ba0a90f4c844340b6e58c97be84f35b61b5b3c34c182bdc

```

Run python fano35-two-geometries.py, compile `fano35-partial-gram-fast.cpp` (C++17), run ./fano35-partial-gram-fast fano35-mate-two-geometry.dat 0 1 > seeds.txt, compile fano35-bulk-schur.cpp (C++17 plus GMP: `c++ -O3 -std=c++17 fano35-bulk-schur.cpp -lgmpxx -lgmp -o checker`) and run ./checker fano35-mate-two-geometry.dat 0 < seeds.txt. Expected last line: DONE 342 REJECT_CELL 1 REJECT_FORCED 1 REJECT_PIVOT 340. Nonnegative square/low rank/other unresolved statuses are not silently excluded.

The geometry generator uses NumPy. The C++ label enumeration and bulk checker do not depend on the earlier output files; the hashes identify the named reference artifacts.
