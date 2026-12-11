# Local binary Sidon section bound: exact replay

Author: Zhang, Yongxian.

A 46-point binary Sidon set in F₂¹¹ whose affine ten-sections have size at most 30 has no affine nine-section of size 22. This package is not a general size-78 exclusion. See [proof.md](proof.md) for the mathematical reduction, normalization, and counting guards.

## Fixed data and prior proofs

The complete dimension-nine affine census is in [the exact48 archive](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/Sidon11_exact48_v1.zip) at commit `8022fae01a2c79356c0cb3c9123a778bac0fb986`, Git blob `ca20bb5717a3a397b810db43ea18dd3e42ff201f`. See [the incidence-mass proof](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/README.md#2-certified-source-classes) and [coding and replay checks](https://github.com/mxym/math/blob/8022fae01a2c79356c0cb3c9123a778bac0fb986/research/theory-2026-11-20/binary-sidon-eleven/exact48/CHECKS.md). Take the 22-point rows from `d9.txt` in their original order; use zero-based indices. The raw file has 2,555 rows and SHA-256 `07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534`. Sorting coordinates inside each 22-point row and writing the one compact JSON array, without terminal newline, yields 127 rows and SHA-256 `8fbc5aa3e3ed4f8209bd0a25c1ef41516c45e0bc5800709fa7caf6bcd4539ce6`. The exact data are already embedded in each native verifier, so neither downloading nor unpacking is necessary to replay. `python3 check.py Sidon11_exact48_v1.zip` optionally checks the byte identity against the original archive.

The public earlier [46-point section restriction for ambient size 77 or 78](https://github.com/mxym/math/blob/7b88fc83fc56b211f7f6a0e55f8955fffdd621ee/research/theory-2026-11-20/binary-sidon-eleven/exact48/stability47/README.md) is background only. It is not needed for the local four-layer theorem; the cap-30 premise is explicit. The two special local case proofs are included here, not linked as if they were previous publications.

## Quick audit versus full replay

`python3 check.py` recomputes the fixed catalogue membership checks and the full disjoint 127-row terminal index. It does not rerun the expensive geometric searches. The manifest executable hashes identify the attached versions. `terminal-index.json` makes all end/owner counts explicit and includes the exact end lines for the eight formerly separately archived ordinary rows 45–48 and 53–56. `eight-ordinary-ends.txt` is the raw short-form receipt for those rows.

Full replay needs Node.js, Python 3.10 or later, and GNU C++17 and binutils on Linux x86-64. The check script uses only the standard library. The fixed sources contain unused experimental utilities, including the old closed-source lists; those lists are not consulted by candidate generation or by either native replay mode. Each index here runs its own complete normalized owner list. Run without the shell environment overrides `MAX`, `OLDGEN`, and `CHECKGEN` unless deliberately doing an auxiliary comparison.

From zero, with ordinary search's portable x86-64 compile flags:
```sh
set -e
node q22-a18-group.js
for i in 0 1 2; do
  WHICH="$i" node q22-a18-search.js > "a18-$i.log"
done
for i in $(seq 3 43); do
  IDX="$i" UNORDERED=1 A17_FILTER=1 node q22-a17.js > "a17-$i.log"
done
for i in $(seq 44 126); do
  IDX="$i" UNORDERED=1 FOURIER_HOLE=1 node q22-ordinary.js > "ordinary-$i.log"
done
```

Portable ordinary and native-optimized ordinary files differ in C++ optimization flags only, apart from the same catalogue header. On a compatible x86-64 CPU one may use `q22-ordinary-avx.js`. Terminal mathematics does not depend on execution times or on compiler optimization. To compare a short portable/optimized segment: `IDX=44 UNORDERED=1 FOURIER_HOLE=1 START=1000 LIMIT=1500 node q22-ordinary.js`; replace the filename for the other version. The bounds are absolute: START is inclusive and LIMIT is exclusive, not a length. Both versions gave 1,387,410 inverse candidates, 91,186 continued, 465,918 Fourier rejects and zero full/strict survivors in that segment. This is a code/version check, not a replacement for a full source.

To shard either native mode, partition the `NATIVE_BEGIN` owner range [0,N) into disjoint half-open intervals; do not change atlas or generator options. E.g. first run START=0 LIMIT=50000, then START=50000 LIMIT=100000, then START=100000 with LIMIT unset if N≥100000. If N is smaller, use only the appropriate nonempty pieces. For each shard, confirm `NATIVE_BEGIN source N start end mode` and expected `NATIVE_DONE end ...`, and take the disjoint union of checked intervals, not the union of output shape counts. For A18, WHICH=0 may instead run `START=0 LIMIT=512` and `START=512` with LIMIT unset (raw first-edge indices, not owner ordinals). Modes differ: 3 for A17, 5 for ordinary. A native path can return success even when it reports a legal witness; checking only exit status is not enough. Every executed shard must end with zero legal (sixth numerical field of NATIVE_DONE) and emit no NATIVE_LEGAL record. The A18 final raw completion counter must be zero.

## Executable SHA-256

| File | SHA-256 |
|---|---|
| `q22-ordinary.js` | `c4215d7fefe72db69b4613e8a2c1fca0163d9f8fb7f4c0cded228fec4083f883` |
| `q22-ordinary-avx.js` | `5dba92184ab2a143292979761f3342f7921329e090abc5b2c852d4a5631c92a6` |
| `q22-a17.js` | `4137e75298a6ddb04d16365d252c6a6274f344a7b02321989a6dd723a2abc663` |
| `q22-a18-search.js` | `2b16366ec867dc04e6da7183fcdb53ffdda678368c48514cda3a3c8e040653d0` |
| `q22-a18-group.js` | `1d7f5c25fbadcfc9954ae48c47f4b703eeb21a512a041ffd403c36b57cb50266` |
