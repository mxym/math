# Exact first-cover run ledger

Environment as queried:
```
3.12.16 (main, Dec  8 2026, 22:30:23) [Clang 23.1.3 ]
Linux-6.18.64-x86_64-with-glibc2.41
x86_64
2.3.5
```

No floating spectral or optimization result is part of this ledger. All three executions ran the same deterministic 28/36-site core generation. Both replay versions use exact real Gram checks and exact mod-seven rank tests. The suffix version additionally couples feasible A-wing deck pairs and imposes the necessary neighborhood-link and projected A-only aggregate tests. Those additional necessary filters are present in the release checker. Removing TRY/DONE printing and adding count assertions are the only changes in the release checker relative to the suffix replay.

SHA-256 of UTF-8 source text (not graph identities):
- Prefix execution: `934c36b8abbc6ae611bd4591670fec6151e2b73a54fb800a174a14130fcd6b85`.
- Suffix executions: `d68bc40e4fd9fbbcb2e18b9b6afc261e7e52932faf9d45283cea8dd5c421f1e3`.
- Release verifier: `dc511dbf01952f89d01147e391c45c3c51027225b8d5cf78f8d3534a3a66b3fd`.

## Execution 1: prefix through core 140

This single pure integer run visited the first cover type first. The fields printed by its step line are cover type, available A-degree cores visited so far, those passing the 36 Gram check so far, projection cores examined, and cumulative residuals. Its exact observed line was:

```
step (1, 1, 1, 1) 188 170 140 0
```

The run was interrupted after this checkpoint before completion of its final cores. It had no reported residual through that line. Only the cumulative printed checkpoint (not the discarded raw process transcript) is preserved here. Other older numerical and solver experiments are not used.

## Execution 2: cores 141–148

Command equivalently `OPENBLAS_NUM_THREADS=1 python3 suffix.py 0 141 148`. Exact single-run output:

```
TRY (1, 1, 1, 1) 141 1
DONE (1, 1, 1, 1) 141 False
TRY (1, 1, 1, 1) 142 1
DONE (1, 1, 1, 1) 142 False
TRY (1, 1, 1, 1) 143 1
DONE (1, 1, 1, 1) 143 False
TRY (1, 1, 1, 1) 144 1
DONE (1, 1, 1, 1) 144 False
TRY (1, 1, 1, 1) 145 5
DONE (1, 1, 1, 1) 145 False
TRY (1, 1, 1, 1) 146 5
DONE (1, 1, 1, 1) 146 False
TRY (1, 1, 1, 1) 147 1
DONE (1, 1, 1, 1) 147 False
TRY (1, 1, 1, 1) 148 1
DONE (1, 1, 1, 1) 148 False
END (1, 1, 1, 1) (22, 588, 198, 180, 150) (141, 148, 8, 0)
```

## Execution 3: cores 149–150

Command equivalently `OPENBLAS_NUM_THREADS=1 python3 suffix.py 0 149 150`. Exact observed output (retrieved in separate polls):

```
TRY (1, 1, 1, 1) 149 25
DONE (1, 1, 1, 1) 149 False
TRY (1, 1, 1, 1) 150 25
DONE (1, 1, 1, 1) 150 False
END (1, 1, 1, 1) (22, 588, 198, 180, 150) (149, 150, 2, 0)
```

These are three nonoverlapping checked intervals, not three independent replays of the whole theorem. In particular 149 and 150 reached full closure once in the suffix execution. Alternatives with extra W-point certificates, SMT, or incomplete date-stamped loops are not needed and are not counted as independent checks. The release script can reproduce any interval under one unified source.

Independent replay of the final source covered 141–148 and reproduced `(141,148,8,0)`.

The separate independent run of cores 149–150 also completed using the unified verifier: `END (1, 1, 1, 1) (22, 588, 198, 180, 150) (149, 150, 2, 0)`. Thus both suffix intervals, covering 141–150, were independently reproduced. The worker also re-ran the prefix 1–140 with the unified source and obtained 140 tested and zero residuals.
