# A positive frequency line in the projected 36-side

Author: Zhang, Yongxian.

Under the same hypotheses as the [forced-line result](../sidon12-size76-q0-36-forced-frequency-line/README.md), there must be a line with positive spectral sign. The 36-side therefore has four parallel sections of sizes **18,6,6,6**, with four opposite sections of size 10. Negative lines are not ruled out from coexisting. The general Sidon bounds stay **66–76**.

[Proof and incremental computation](PROOF.md) · [Hand reductions, including span defect four](LABELS.md) · [Original archive](original.zip) · [Separate full replay](root-replay.log).

Notation in the incremental proof: its mask `l` records the **distinct label values** realized by the selected positions, not a mask of the positions themselves. This is the code's `1 << c[j]`. The exact original archive has SHA-256 `006bc5a8d3835b991e1332093332da086ab7846ad90f6f8b09ce3ab595c2ab34`; the separate replay checked the 19 models, independent label counts and all 57 new cases.
