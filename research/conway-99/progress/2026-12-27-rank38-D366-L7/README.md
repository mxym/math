# Only seven or eight Fanos can remain at D=366 on the dark reflected edge

Zhang, Yongxian

**Update:** The [subsequent physical angle-four discharging proof and the independent 221-coordinate stock prices](../2026-12-27-rank38-physical-angle4/README.md) exclude all remaining D366/367 layers. The entire N=2,E=2 stratum on the two no-125 fourth supports is closed; this does not exclude either support as a whole or rank 38.

On the two rank-38 supports with no true 018, 026 or 125, take the N=2,E=2 stratum (the two native 123s make one reflected positive-edge pair). D counts unoriented genuine 016s, L unoriented physical Fano lines, U all true 123s including those two natives. The true [nine-line exclusion](../2026-12-26-no-nine-fano/README.md) gives L≤8 on both full supports, independently of N. The [double-dark-core physical refinement](https://github.com/mxym/math/commit/05a2c051c3e1fa13081f8d00c140844b2465912a) leaves D=366,367.

Use the fifteen full original-coordinate prices and congruences from [the global four-layer theorem](../2026-12-26-rank38-global-phase-four-layers/README.md) at the actual parameters N=2,E=2 and its proved universal lower curvature w≥−112E=−224. No symmetry or specific local native chart is assumed. At D=366 the only coarse possibilities with L≤6 are five triples (U,g,C) at L=6. **None** satisfies the full integral I,Q,h,t1,t4,e−v,v ledger. The higher two Fano populations reduce as follows:

|D|L|coarse triples|U not yet excluded by the integer screen|
|---|---|---|---|
|366|6|5|none|
|366|7|39|2..12|
|366|8|132|2..17|
|367|4|10|2..4|
|367|5|67|2..15|
|367|6|195|2..21|
|367|7|425|2..32|
|367|8|790|2..37|

All smaller L omitted from a D have no coarse triple. In particular D366 needs **at least seven** different physical Fanos, whereas D367 at L=4 leaves at most **two** 123s besides the two native sources. These are feasible relaxation inventories only; no existence of any entry is asserted.

Reproduce using only Python's standard library:

```
python -IB verify.py ../2026-12-26-rank38-global-phase-four-layers/verify.py ../2026-12-26-rank38-N4-D387-L4-phase/certificates.b64.json
```

The two inputs are SHA-pinned. The coefficient extraction is exactly the arbitrary-affine-parameter portion of the published 221-coordinate unroll, not reusing its N=4 specializations or assuming a restricted phase witness. The finite scan uses the original unmodified `scan_l` and `boolcheck`. The repeated U occurrences need only one survivor to retain that U; no value is deleted unless every possible associated triple fails. The exact published identities, not the numerical behavior of a solver, drive the test.