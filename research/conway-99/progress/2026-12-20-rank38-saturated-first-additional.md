# Twenty-six further complete saturated triangle-shell exclusions

Zhang, Yongxian · 2026-12-20

Rank 38 excludes the twenty-six specified 39-site shells below, in addition to [#1737](2026-12-20-rank38-saturated-1737.md). All are connected inputs with old finite rank 36 in the [saturated triangle catalogue](2026-12-20-rank38-saturated-triangle-reduction.md). This gives twenty-seven complete exclusions within the catalogue's 79 old-rank-36 types, not an exclusion of all 155 saturated shapes or a proof that a saturated triangle must occur.

The [first seven cases](2026-12-20-rank38-saturated-first-additional.json) and [next five](2026-12-20-rank38-saturated-next-five.json) give all physical matchings, root sites, and compressed per-word receipts. Use the compulsory-word and adjacent-mate argument in #1737. All old/site common-neighbour bounds, finite residual frames (including isotropic alternatives in split planes), and compatible choices of the other eight stations with a four-edge matching are tested. Orbit reductions are for the partial input, not an assumed symmetry of the putative whole graph.

| Chart | Old Gram discriminant class | Compulsory words / reps | Mates per rep | Initial gate | Insufficient sites or ports | No four matching pairs |
|---|---|---:|---:|---:|---:|---:|
| 2514 | square | 835 / 222 | 6906 | 1467180 | 99 | 65853 |
| 2468 | square | 855 / 228 | 6858 | 1494120 | 132 | 69372 |
| 2268 | square | 851 / 228 | 6866 | 1495118 | 92 | 70238 |
| 2249 | nonsquare | 873 / 233 | 7291 | 1604939 | 33 | 93831 |
| 2510 | nonsquare | 889 / 236 | 7315 | 1634510 | 48 | 91782 |
| 3077 | square | 597 / 305 | 6470 | 1884438 | 162 | 88750 |
| 2998 | nonsquare | 603 / 306 | 6482 | 1870746 | 180 | 112566 |
| 2989 | nonsquare | 633 / 323 | 6146 | 1877803 | 155 | 107200 |
| 3172 | square | 659 / 336 | 6133 | 1982296 | 259 | 78133 |
| 2185 | nonsquare | 659 / 336 | 6749 | 2144299 | 150 | 123215 |
| 2991 | square | 615 / 311 | 6476 | 1922764 | 183 | 91089 |
| 3019 | nonsquare | 715 / 364 | 6186 | 2127770 | 204 | 123730 |

## Seven more charts

[Part 1](2026-12-20-rank38-saturated-next-seven-1.json) and [part 2](2026-12-20-rank38-saturated-next-seven-2.json) contain the seven exact inputs and receipts. Use the same checker and, for full replay, the corresponding `num` as the upper endpoint of the half-open representative range.

| Chart | Compulsory words / reps | Mates per rep | Initial gate | Insufficient sites or ports | No four matching pairs |
|---|---:|---:|---:|---:|---:|
| 2431 | 660 / 342 | 6776 | 2193199 | 155 | 124038 |
| 3005 | 739 / 377 | 6220 | 2219396 | 201 | 125343 |
| 2469 | 692 / 348 | 6979 | 2306895 | 101 | 121696 |
| 2157 | 667 / 337 | 6773 | 2160745 | 125 | 121631 |
| 2093 | 647 / 330 | 7037 | 2225670 | 176 | 96364 |
| 2170 | 699 / 357 | 6783 | 2322974 | 164 | 98393 |
| 3190 | 736 / 374 | 6494 | 2291450 | 305 | 137001 |

## Another seven charts

[Part 1](2026-12-20-rank38-saturated-third-seven-1.json) and [part 2](2026-12-20-rank38-saturated-third-seven-2.json) contain the seven new exact inputs and receipts, replayable with the same checker.

| Chart | Compulsory words / reps | Mates per rep | Initial gate | Insufficient sites or ports | No four matching pairs |
|---|---:|---:|---:|---:|---:|
| 1736 | 684 / 346 | 7042 | 2305950 | 106 | 130476 |
| 2172 | 701 / 358 | 6814 | 2337771 | 206 | 101435 |
| 2060 | 734 / 370 | 6627 | 2342354 | 190 | 109446 |
| 2259 | 736 / 371 | 6611 | 2338188 | 164 | 114329 |
| 1741 | 693 / 349 | 7047 | 2327504 | 163 | 131736 |
| 2244 | 697 / 351 | 7041 | 2348621 | 92 | 122678 |
| 1740 | 701 / 353 | 7008 | 2370595 | 162 | 103067 |

All rows have zero unresolved or cutoff branches. The [receipt checker](2026-12-20-rank38-saturated-batch-check.py) checks the integer receipts and orbit weight sums with the Python standard library. For a full reproduction, extract the desired case's `input` object and use the [generic bank and search scripts](2026-12-20-rank38-saturated-1737.md), in the half-open range from 0 to the corresponding representative count, with no candidate cutoff. For example:

```sh
python3 2026-12-20-rank38-saturated-batch-check.py 2026-12-20-rank38-saturated-first-additional.json 2026-12-20-rank38-saturated-next-five.json
python3 -c 'import json; print(json.dumps(json.load(open("2026-12-20-rank38-saturated-first-additional.json"))[0]["input"]))' > input.json
OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-any-triangle-star-bank.py < input.json | node 2026-12-20-rank38-any-triangle-star-check.js 0 222 0
```
