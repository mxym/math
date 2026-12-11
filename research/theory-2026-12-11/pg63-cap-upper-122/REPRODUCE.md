# Reproducing the upper bound 122

The proof is in [README.md](README.md). The exact [high-job receipt ledger](2026-12-11-pg63-N123-upper122-P2free-high-publication-receipts.md) and [local input table](2026-12-11-pg63-N123-upper122-P2free-external-geometry-inputs.md) are included. See [REFERENCES.md](REFERENCES.md) for the exact scope of the primary references and inherited local classifications. No earlier ambient upper bound is used. [AUDIT.md](AUDIT.md) records the scope of the independent checks.

Preserve the exact artifact filenames. The verifier uses Python 3 with assertions on (and NumPy for the exact integer-combination check), and the native jobs use Linux x86-64, GNU g++ (C++17), GNU ld, and the Linux memfd interface. The author used Python 3.12.16, g++ 14.2.0 and GNU ld 2.44. A full replay includes long finite computations.

```sh
sha256sum -c SHA256SUMS
python3 2026-12-11-pg63-N123-verify-all-P2free-fixed.py --list
python3 2026-12-11-pg63-N123-verify-all-P2free-fixed.py
python3 2026-12-11-pg63-N123-Class19-double45-coverage-check.py
python3 2026-12-11-pg63-N123-high-archives-new-coverage-check.py
```

The scheduler lists 71 commands. Run separate groups with `--group geometry`, `--group no9`, `--group class19`, `--group low`, `--group middle`, or `--group high`. Direct Class19 V3 without the `resume` option independently covers the full right-bank interval. The coverage checker audits the recorded 28 disjoint intervals using the exact V1/V3 sources and terminal receipts. Runtime assertions distinguish raw counts from exact survivors.

## Highest-case coverage

The integer coverage checker verifies 56 actual deletion-size pairs. The four r4/s9 shards, split between the two exact engines, cover all 444 left orbits and 58,905 literal left deletions. Five fresh negative-first logs (prefix `2026-12-11-pg63-N123-high-archives-new-replay-`) establish the previously unarchived groups:

| Parameters | Half-open intervals | Weight | Decoded right deletions | Raw / precise survivors |
|---|---|---:|---:|---:|
| r=5, s=8 | [0,600), [600,2544) | 376,992 | 215,218,885 | 0 / 0 |
| r=6, s=7 | [0,1500), [1500,12475), [12475,12653) | 1,947,792 | 278,737,244 | 1 / 0 |

The remaining terminal receipts, provenance for the Class19 historical prefix, and certificates are included. The interrupted V1 tail is not treated as a completed job; only its fully processed covered prefixes count. Independent short replay and scope checking are not an end-to-end independent rerun.
