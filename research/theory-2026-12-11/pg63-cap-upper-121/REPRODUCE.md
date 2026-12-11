# Reproduction of the 122-cap exclusion, problem #090

Author: Zhang, Yongxian. Main proof: [README.md](README.md). The result is an upper bound 121, not an exact maximum. The fixed external local inputs are separately pinned by immutable hashes; no old ambient maximum is assumed, and no removed P2 triangle decrement is used.

Download [pg63-upper121-repro.tar.gz](pg63-upper121-repro.tar.gz) and check its SHA-256 against [SHA256SUMS](SHA256SUMS). Extract all 229 files into one directory under their supplied basenames. The archive preserves the exact author source and original logs; the readable proof notes alongside it link to the independent audit. Run these commands from that directory with ordinary assertions enabled:

```sh
python3 2026-12-11-pg63-N122-upper121-verify-all.py
python3 2026-12-11-pg63-N122-upper121-verify-all.py --exact-light
python3 2026-12-11-pg63-N122-upper121-verify-all.py --native-commands
python3 2026-12-11-pg63-N122-middle-K19-doubleH48-exact-verify.py
```

The first command checks exact source hashes and real chronological terminators, overall scope/orbit coverage and remaining guard conditions; it does not rerun the native searches. The second also regenerates the short Fourier and integer/combinatorial certificates (one K19 family uses NumPy solely for exact integer rows). The third prints the original native launches, pinned through the raw command ledger, and the fourth runs the separate scalar 78-pair check including its local catalogue reconstruction. The listed native jobs are independent and can be launched in parallel as practical; for exact comparison retain the individual source and parameter lines. No numerical optimizer, external solver, warm threshold from another ambient size, or hidden archive is needed for the present replay. The fixed earlier geometry inputs are identified separately, and their historical executions are not part of these timings.

Author replay used Linux x86-64, Python 3.12.16, NumPy 2.3.5, GCC g++ 14.2.0 and GNU ld 2.44. The command lists use GNU/Linux `--memfd`; these drivers compile their fixed C++17 strings with `g++` before running. The default receipt checker is a lightweight replay. The full compiled computations vary widely with parallelism: most are short, while the largest Class19, Γ eight-deletion, and high r=7 runs repeat many exhaustive native evaluations and can take many hours in aggregate. The frozen raw logs are the observed author runs, not estimates. The high exact receipt checker also has a standalone entry point in the same directory; it reports 64 of 64, with the exception (0,14) covered by a different proof, not by the same-chart `s≤13` engine.

No9, low, middle, high, and H56 exception each have a separate proof note. The exact integer witness shards belong alongside the verifier using their supplied basenames. Check the full SHA256 map before moving or renaming any file. The bundled manifest checks all 228 source, proof, and receipt objects. The archive SHA-256 is `51d26892a3d84377e893d5f045aa5313185fd959a856298464a49128184c1f25`.
