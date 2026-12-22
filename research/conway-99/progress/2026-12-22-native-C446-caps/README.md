# Native norm-46 charge-four upper bounds at Seidel rank 38

Zhang, Yongxian

In a Conway SRG(99,14,1,2) of Seidel rank 38 over F7 let C446 count charge +4 native zero-class fields of cost 46, with negative sum −44. Then C446≤11,448. If BOTH genuine 018 and genuine 026 are absent, C446≤7,019. No restriction is imposed on other seven-classes or on graph automorphisms. Neither inequality excludes rank 38 or the graph.

The standard-library certificate combines the rank-independent physical marked inventory
    S460 := C460−36 C339−42 C446+253 C222 ≥ 6,897
with rank38 scalar station nonnegativity, the unconditional rank38 *zero-class* C014=0, and the extra original/dual C460 Fricke compatibility row (weights 26/28). The stronger comparison uses absence of U018 and U026. The separate verify.py file replays both exact rational duals on the pinned scalar atlas, displaying their exact headroom before flooring to integers. The duals do NOT assume G014=0. The final six-type face is not improved by these bounds.

**Dependencies.** Original Fano zero-class exclusion https://github.com/mxym/math/blob/9d9704cdd8a0e809188577562d8a000da4e3e079/research/conway-99/progress/2026-12-20-rank38-original-fano/README.md ; unconditional rank52 auxiliary gluing, two-cusp reflection and split harmonic normalization from https://github.com/mxym/math/blob/f3b6a05691ccbd2c64b05fc4b52c4add83d4e657/research/conway-99/progress/2026-12-21-rank52-a8-whole-charge-fricke/README.md , BEFORE its six-type specialization. Raw chart input research/conway-99/progress/2026-12-21-rank38-five-support-54/station-atlas.tar.gz SHA256 106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5. The [physical floor proof](../2026-12-22-native-C460-floor-6897.md) supplies the 6,897 house/rook-grid inventory.

## Replay

From this folder run:
```sh
python3 verify.py ../2026-12-21-rank38-five-support-54/station-atlas.tar.gz
python3 verify-fricke.py ../2026-12-21-rank38-five-support-54/station-atlas.tar.gz --control
```
Both commands use standard-library Python and were independently replayed. The first derives the native row from the pinned theta input and checks the two duals. The second is the independent nongraph lattice control, with 36 direct count comparisons. An optional stronger whole-series comparison omits `--control` and uses SymPy; its native differences span precisely one row among the compared atlas coordinates. See [the coefficient derivation](native-C460-fricke.md). Neither the experimental new coefficient calculations outside these claims nor any floating-point solver is needed for the stated integer caps.
