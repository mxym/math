# Two more exact scalar exclusions for the exceptional H+B wing

Zhang, Yongxian · 2026-12-20

Use the conditional h=1 F7 shared-mode branch of the same exceptional H=(0,4,2,477), B=(0,4,2,558) rank-38 triangle wing. The [Boolean word and full-star method](METHOD.md) excludes charts 14 and 58, in addition to the five already published (#0, #29, #36, #112, #161). These two use neither a binary-annihilator rank assumption nor a missing population in the full theta chart. **Seven original charts are excluded; 202 of 209 are not excluded by these results.**

| Original scalar chart | Mandatory word choices | Complete exact search nodes | Surviving stars |
|---|---:|---:|---:|
| 14 | 25 | 11,260,156 | 0 |
| 58 | 21 | 16,901,665 | 0 |

The checker reconstructs word lists, the exact adjacency gates and each complete old-site search from the observation and witness files. It treats a cutoff or nonempty star as unresolved. Place the same three inputs from `../scalar-star/` beside the files as described in [METHOD.md](METHOD.md), then run `python3 replay.py 14` and `python3 replay.py 58`. The original full chart-14 run used the equivalent three-coordinate precomputation of the four-anchor quadratic expression. At publication the separately written four-anchor version had repeated the first eight cases with identical results; the original all-25 exhaustion is the underlying certificate. Chart 58 was run with the published version.
