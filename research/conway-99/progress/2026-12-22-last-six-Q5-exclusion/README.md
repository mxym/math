# Terminal six-type face: Q=5 excluded

Zhang, Yongxian

The [already replayed](../2026-12-22-last-six-Q6-exclusion/README.md) terminal reductions give H=0 and Q≤5. The [all-E ledger](../2026-12-21-last-six-positive-edge-branches/README.md) gives Q≤4 whenever E>0. In E=0 the affine upper certificate makes Q=5 require T≤1. This package excludes T=0 and T=1 independently, proving **Q≤4 on the terminal six-type face**. It does not exclude the face, all rank 38, or the Conway graph.

At T=0, five exact bounds force G=5, J0=224, DDP=0, and no unordered companion mask of signature (3,3,0). The final two T=0 certificates give 32<J_D0<34; the actual population J_D0 is twice its unordered companion-pair count. T=1 gives a direct contradiction in 162 coordinates. The seven T=0 certificates act in 156 coordinates. No certificate uses a G337 cutoff.

Use the same six pinned public source arguments, in the same order as the Q6/T0 verifier: reduced atlas, stable38 data archive, unrestricted, convex, stock, and joint source archives.

```text
python3 verify.py reduced-atlas.json.gz stable38.tar.gz unrestricted.tar.gz convex.tar.gz stock.tar.gz joint.tar.gz
```

The verification is exact Python standard-library rational arithmetic, no LP solver. Name the compressed certificate file H0-Q5-close.json.gz. It is 50,328 bytes with SHA-256 3b2c7a899bf0e0abe2d7172607e1caec435d29834ac339008efa20c56480353a. The physical part is in [the pairing geometry](private-pair-mask-geometry.md), supplementing the Q6 proof, the previously checked 15-site theorem, and the actual e4 exterior debit.
