# Completion of the nine affine chart certificates at mask 15, base 39

Zhang, Yongxian · 2026-12-20

The final affine base of the mask-15 four-good K3,3 primitive search has nine normalized charts. The earlier certificates cover [charts 10, 21, 22](https://github.com/mxym/math/commit/691c1de8c89d7baae670a6068ca648c85b445de1) and [charts 4, 8, 11](https://github.com/mxym/math/commit/d2d6491947f1be387e9043b5af79e6f8fb2d886f). The attached ZIP closes charts 3, 9 and 27 by clausal reverse unit propagation, completing this affine base.

- Chart 3: unsplit refutation, 18,390 checked clause additions.
- Chart 9: all five branches at exterior pair (4,15), from the complete exactly-one group of original variables 127 through 131.
- Chart 27: all fourteen branches at exterior pair (3,6), from the complete exactly-one group of original variables 33 through 46.

The ZIP includes the original SMT models, the contact-pair ordering, the cardinality-to-CNF translator, coverage checks, and all 20 proof streams. The replay validates the split groups on the original CNF by propagating violation of at-least-one and each pairwise at-most-one. It then independently checks the recorded clauses until propagation reaches a contradiction. No solver is needed to replay. The original streams have been independently propagated; the archive's standalone Python replay provides a solver-independent way to repeat those checks.

Download [affine-terminal-three-rup.zip](./affine-terminal-three-rup.zip) (1,747,970 bytes, SHA-256 `10c0228670a7ba38e50e9a6c0c674c8bcbeac26060b842aee94fb259c0ea5786`). Extract to a clean directory and run `python3 replay.py`. Python standard library only. A single-chart run is `python3 replay.py 27`. The full check may take substantial time on one core.

Together with the [integer-cover exclusion of the nonaffine bases](https://github.com/mxym/math/commit/0976d9ea9615a413ffa2af9b6ed73fbe05746af3), this closes the mask-15 primitive branch in the stated four-good shell, not every Conway graph or every separate shell type.
