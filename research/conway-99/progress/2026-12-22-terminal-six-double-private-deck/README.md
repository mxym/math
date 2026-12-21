# Terminal six-family interval: double private-edge payment

Zhang, Yongxian

The rank-38 terminal six-family face now satisfies
**99,307 ≤ G337 ≤ 100,290.**
The two new signed rational certificates apply only to the `H=0,Q=1,T=E=0` branch. They add the stronger oriented nonsaturated-good-edge ledger from the [accompanying physical proof](crossed-private-proof.md) to the [already published 156-coordinate low-tail case](../2026-12-22-terminal-six-low-tail-envelope/README.md). No integrality other than integer rounding of G337 is needed, and there is no condition on GX or on the number of 337s in the input.

The private-mask coefficient vector, in the same 11-entry order as the old verifier, is `[12,8,4,4,6,0,2,0,0,0,0]`. The coarser double ledger `2*rho+2*m4` is also available: it is obtained by dropping the index-6 debit. Both are valid lower bounds on the same marked inventory; they are not summed. The two inequalities subtract the known three isolate-defect units from each genuine positive-P3 field as before (here Z=0). An inverse is counted as (actual 236 field, actual marked edge), not as an unmarked field; for a nonsaturated matching field with k≤2 positive edges its surplus isolate budget is 2(3−k)≥k.

Full old branch coverage outside Q=1,T=E=0, from the published 3d9c83e and Q=4 packages:

| Q | T=E=0 | E=0,T≥1 | E=2,T≥2 |
|---:|---:|---:|---:|
| 0 | 99,345–100,073 | 99,328–99,969 | excluded |
| 1 | new 99,307–100,290 | 99,370–100,273 | 99,515–100,107 |
| 2 | 99,340–100,243 | 99,424–100,127 | 99,582–99,961 |
| 3 | 99,390–100,101 | 99,479–99,984 | excluded |
| 4 | 99,557–99,966 | excluded | excluded |

E≥4 and Q≥5 or H≥1 had already been excluded on this face. Thus the interval is graph-wide on the terminal six-family case, not for other rank-38 supports, and is not evidence of an actual realization.

## Reproduction

Python standard library only: pass the original public 3d9c83e low-tail `verify.py`, its same six pinned source archives, and the gzip certificate `H0-double-private-deck.json.gz`, in that order. Only the trusted, SHA-pinned old row construction prefix is loaded. The gzip stores the two complete rational multipliers in the old coordinates.

Gzip: 13554 bytes; SHA-256 `83c26a9c0058c4b494913486fd7f8379ac821961e2fafec3325ed63b7862d017`.
