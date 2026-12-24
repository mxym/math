# M48/Y4: four further W layers, 510, 512, 514, 598

Zhang, Yongxian.

Scope remains the selected no-Fano rank-42 palette with M=48 and four ordinary 335s (YV=t=1/2), not the entire rank 42 or entire Y4 branch. Reuse the [pinned coarse batch](../2026-12-24-rank42-M48-Y4-coarse-batch/README.md), its unchanged `batch.py` (SHA-256 e5b630c6882f4894f662e1825569a3482547b9f109e74772a9a2555e2a6985bb, including trailing newlines), its `batch.json` price bank, and the same BASE and PRIOR.py input tree. Run:

```sh
python3 -I next.py /path/to/batch.py BASE PRIOR.py /path/to/batch.json price598.json
```

Optional W arguments select individual layers. The previously fixed W508 price covers all three low W layers, and the W600 price plus the frozen W598 rational price covers the upper layer. The unchanged coarse-batch code reconstructs the actual 49-stratum model, global ordinary-angle POS5 price, affine coefficient slopes and the lower convex envelope exactly. No optimizer or tolerances are used by the checker.

| W | E groups | Original tickets | Historical pretests | Global five-row / low pretests | Remaining |
|---:|---:|---:|---:|---:|---:|
|510|31|690|690|134|0|
|512|33|798|798|186|0|
|514|36|918|918|255|0|
|598|112|8616|2671|1684|0|

An independent cloud run, retaining raw-byte hash verification, reproduced all four rows and exited zero. The respective minimum strict rational margins were:

```
510 4444378562380153447535283254823620104951/1143054199218750
512 4061774596447968597911563022436979508216/1714581298828125
514 588817925256236123496436018828402684678/1036285400390625
598 508695640360716120041/117810
```

These 11,022 new integer candidates add to the 23,011 already checked in the 20 earlier layers of this selected palette; 24 layers and 34,033 candidates are now independently covered. This is not a complete phase or rank exclusion.
