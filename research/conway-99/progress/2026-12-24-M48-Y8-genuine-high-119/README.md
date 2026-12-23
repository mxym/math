# M48/Y8: strictly fewer than 120 genuine high-angle contacts

Zhang, Yongxian

**Theorem (specified rank-42 palette only).** In the previously defined no-Fano, 026−, 125+, 230+ M=48, Y=8, t=0 face, the total number of genuine native 123 high-angle contacts with its eight actual 335 fields is at most **119**. This strengthens the old upper bound 120; it is not a proof that 119 is attained, that the whole face is impossible, or that rank 42 is excluded.

The complete equality census passes through 440 deficit necklaces, 555 canonical joint counts and Gram matrices, 22 exact first-stage profiles and three possible fiber systems (keys 6,20,21). Each of those three was strictly excluded by a full physical angle-fiber count. No symmetry of a hypothetical graph is assumed.

- [First-stage census and 19 exact prices](CENSUS.md) and [script](saturation-census.py).
- [Case 20 mechanism](CASE20.md), [cases 6 and 20](CASES6-20.md) and [combined script](cases-6-and-20.py). Exact boxed residuals 379951728824 and 2218364828759/3.
- [Physical triangle restrictions](TRIANGLES.md).
- [Final case 21](LAST.md) and [script](last-case.py). 65,980 angular profiles, 53,220 linked classes, 35,327 excluded classes. Exact residual 410958904079/2.

## Replay

Use the three digest-pinned inputs described in CENSUS.md: the published high-120 checker, the angular cache regenerated from the M48 full-layer source and the ordinary shell ledger. Run:

```sh
OPENBLAS_NUM_THREADS=1 python saturation-census.py high120/verify.py angular.cache ordinary.log
OPENBLAS_NUM_THREADS=1 python cases-6-and-20.py angular.cache ordinary.log
OPENBLAS_NUM_THREADS=1 python last-case.py angular.cache ordinary.log
```

All three programs were independently rerun in a fresh process with the published-input digests checked, producing exit zero. Python integer/Fraction arithmetic checks every certificate; no optimization solver is called.
