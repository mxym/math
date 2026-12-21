# Rank at most 38: clean and double-hat 226s cannot exchange sixteen

Zhang, Yongxian

Let two genuine 226 fields on a common nonadjacent positive diagonal in a putative SRG(99,14,1,2) have respectively zero and negative entries on both common hats. If the Seidel matrix has rank at most 38 over \(\mathbb F_7\), the one-sided exchange of their negative shores cannot be sixteen. The exclusion does not assume that any other shell is absent, or that either field has a particular triangle structure.

The geometry reduction, the 28/36-site generator, the independent dark-ten assignment, the real Gram and complementary Gram checks, and the exact modular Schur checks are those of the [published first-cycle proof](../2026-12-21-226-clean-double-r16-first-cover/README.md). They were not changed according to the cycle type. The earlier balanced-shore argument leaves exactly five permutation types for the fourfold cover of the light square: \(1^4,2\,1^2,2^2,3\,1,4\). They are selectors zero through four, respectively. Across the five types all 6,306 projection cores were rejected with zero residual:

| Cover | 28 representative cores | 36-anchor extensions | A-wing deck cores | 36-point PSD cores | Projection cores tested | Residuals |
|---|---:|---:|---:|---:|---:|---:|
| \(1^4\) | 22 | 588 | 198 | 180 | 150 | 0 |
| \(2\,1^2\) | 66 | 5,116 | 1,389 | 1,373 | 1,258 | 0 |
| \(2^2\) | 48 | 4,424 | 990 | 990 | 990 | 0 |
| \(3\,1\) | 100 | 8,848 | 2,166 | 2,166 | 2,062 | 0 |
| \(4\) | 84 | 8,544 | 1,846 | 1,846 | 1,846 | 0 |

## Reproduction

The attached `verify.py` keeps the already distributed first-cover search unchanged, adding the expected-count and zero-residual assertions to all five types. Python with NumPy is sufficient. Explicit commands using that source are:
```sh
OPENBLAS_NUM_THREADS=1 python3 verify.py 0 1 150
OPENBLAS_NUM_THREADS=1 python3 verify.py 1 1 1258
OPENBLAS_NUM_THREADS=1 python3 verify.py 2 1 990
OPENBLAS_NUM_THREADS=1 python3 verify.py 3 1 2062
OPENBLAS_NUM_THREADS=1 python3 verify.py 4 1 1846
```
For each ending line verify the selector's five stage counts, the requested inclusive interval and the number of visited projection cores, with last entry zero. The range starts and ends are one-based and inclusive. It is safe to run any of the closed subintervals from `cover-ledger.json` instead. `python3 check-cover.py cover-ledger.json` verifies that their unions give exactly \(1,\dots,N\) without duplicate claimed indices for each selector, **not** that a graph has been checked. Closure itself is reproduced by `verify.py`. The earlier prefix run and verbose versions differ in printed progress, and the original first-cover prefix used fewer optional necessary prunes; none of the newer provisional D0/W extension experiments is needed for this result.

Examples of observed exact checkpoints (full per-core stdout was not retained for every old interval):
```text
END (2, 1, 1) (66, 5116, 1389, 1373, 1258) (1, 1258, 1258, 0)
END (2, 1, 1) (66, 5116, 1389, 1373, 1258) (1219, 1258, 40, 0)
END (2, 2) (48, 4424, 990, 990, 990) (585, 660, 76, 0)
STEP (3, 1) 1004 60 0
END (3, 1) (100, 8848, 2166, 2166, 2062) (1001, 1070, 70, 0)
END (3, 1) (100, 8848, 2166, 2166, 2062) (1071, 1140, 70, 0)
END (3, 1) (100, 8848, 2166, 2166, 2062) (1141, 1400, 260, 0)
END (4,) (84, 8544, 1846, 1846, 1846) (1009, 1150, 142, 0)
END (4,) (84, 8544, 1846, 1846, 1846) (1151, 1200, 50, 0)
END (4,) (84, 8544, 1846, 1846, 1846) (1201, 1204, 4, 0)
STEP (4,) 1224 20 0
DONE (4,) 1225 False
END (4,) (84, 8544, 1846, 1846, 1846) (1226, 1240, 15, 0)
END (4,) (84, 8544, 1846, 1846, 1846) (1241, 1280, 40, 0)
END (4,) (84, 8544, 1846, 1846, 1846) (1281, 1400, 120, 0)
```
The 3+1 step through 1004 belongs to a run beginning at 945; the coverage ledger assigns that run only 945–1000 to avoid overlap. The cycle-four step through 1224 belongs to a run beginning at 1205, and the subsequent explicit 1225 completion closes that range.

In the last rank-38 six-type case (no 024, 026, 228, 230), earlier clean/double-hat transport gives \(12\le r\le16\), with \(r=12,13\) excluded directly by the absent neutral 024 and 026. Thus the present result leaves only \(r=14,15\). This is still not a cap on total 226 fields on a square or a closure of that support.

The released source also independently confirmed the two long early cycle-four intervals: `END (4,) (84, 8544, 1846, 1846, 1846) (1, 490, 490, 0)` and `END (4,) (84, 8544, 1846, 1846, 1846) (491, 980, 490, 0)`. These replace the single early interval in the machine ledger.

Independent suffix checks with the previously published verifier reproduced the terminal core and all generation totals for each of the three newly closed types: `(990,990,1,0)`, `(2062,2062,1,0)`, and `(1846,1846,1,0)`, respectively. This is not an independent full run of all 6,306 cores.
