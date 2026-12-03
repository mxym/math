# BB(8): a 69-step mechanical-prefix exclusion

For the eight-state, two-symbol reference below, **every** machine that starts on a blank tape, shares its first 69 read/write/move triples, and is still running after that prefix runs forever. State names and intermediate destination states are not prescribed by the prefix.

```text
1RG1RA_1RC1LB_1RA0RH_0LE0LD_0LB1LE_0LH1RA_0RD1RZ_0LD0RF
```

This is a restriction on a single specified prefix. It neither gives an upper bound for BB(8) nor supplies any new halting lower bound. In particular the reference orbit crosses $g_{64}$ but does **not** halt.

## Reproduce

Run `node verify.js` (no package installation). It enumerates the state-label-canonical transition schemas, verifies the finite relabeling identities, and checks the short drift certificates including their read fences. Its output includes:

| Physical prefix length | Schemas | Schemas with one unvisited slot |
| ---: | ---: | ---: |
| 69 | 12 | 4 |
| 74 | 6 | 2 |
| 78 | 6 | 2 |
| 79 | 4 | 2 |

The verifier checks a finite computation, not the infinite orbit by simulation. The [certificate](CERTIFICATE.md) gives the completeness argument and the infinite continuation rules. The [corrected outer induction](OUTER_INDUCTION.md) establishes the two guards used to lift the high schemas for the entire trajectory, including the corrected gap-four case. The finite enumeration was independently reproduced with and without its optional pruning; the high-schema maps and the affected gap-four continuation were checked separately.

术语：这里的「69 步」只固定实读符号、写入符号和移动方向，不固定内部状态。结论是这一指定前缀无法接上真停，不是新的 BB(8) 下界，也没有构造出超过 $g_{64}$ 后真停的机器。
