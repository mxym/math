# Five-pair contact bound: replay cross-reference

Archive SHA-256: `579dce3f207c43862b5f131a1e72c3b4ec17a6d8e36d7a4df4bd16809cc95dae`.

Line numbers start at one, counting blank lines. Driver means the archive-level replay.sh. Command, output and argument columns refer to the indicated module's README.md. Record refers to the same module's TERMINALS.txt. The terminal text in each row agrees literally in both places (ignoring indentation).

| Module | Test | Driver | Command | Output | Record | Argument | Terminal text |
|:--|:--|--:|--:|--:|--:|:--|:--|
| 09-NoFull68 | plain 20 | 83 | 23 | 58 | 31 | 90–98 | `charts 23 calls 305931497 terminals 0` |
| 12-Nine | extend 4 10 | 113 | 62 | 67 | 1 | 40–50 | `charts 33 leaves 1092846 fifth 15607109 peak 28 completion 1467 hits 0` |
| 12-Nine | extend 6 9 | 114 | 63 | 68 | 2 | 40–50 | `charts 303 leaves 1646032056 fifth 11130686 peak 45 completion 15772 hits 0` |
| 13-Cap60 | plus 20 (rows 1–3) | 128 | 30 | 45 | 9 | 77–83 | `charts 3 calls 163084219 terminals 0` |
| 13-Cap60 | plus 19 (rows 4–95) | 129 | 31 | 50 | 14 | 77–83 | `charts 92 calls 1200936353 terminals 0` |
| 13-Cap60 | original paired | 130 | 32 | 57 | 21 | 169–187 | `5 32 90 676 2640 calls 5369337 hits 0` |
| 15-Q40 | six.py | 150 | 34 | 39 | 1 | 29–40 | `100 18 18 5 0` |
| 16-Q34 | revised paired | 160 | 27 | 42 | 12 | 130–140 | `5 32 90 676 2640 calls 904238 hits 0` |

* The prior NoFull68, Nine and Cap60 results above are the original terminal records. The review of Q40 and Q34 independently checked their use, not a second full run of those earlier long searches. The 23 plain charts were regenerated, with counts 5, 6, 8, 4 at internal contact counts 0, 1, 2, 3. Only the budget-20 plain test is used.
* The two plus tests cover the complete ordered list of 95 charts at a cubic root with arm degrees (3,3,2) and one mark; together they suffice for q ≤ 38. The FivePairs range clarification is at 13-Cap60/README.md line 15.
* The 13-Cap60 and 16-Q34 copies of double.py are byte-identical, SHA-256 `cb049172a2e3b38e18acd4f8664d93618f781d0371dc8d2ff81fcef99fa998d1`. Q34 reuses the five-chart generation through the 2,640 lists, not the prior negative conclusion at a different budget. Its additional two-arm condition leaves 52 lists; its contact budget is 18. Q40 and Q34 were independently replayed in full, including high.py in both (15-Q40 record line 2; 16-Q34 record lines 1–11).
* 00-Structure is also available [at the commit with the coverage addendum](https://github.com/mxym/math/tree/48fe437c0526fe398867152ad505755123ea5185/research/theory-2026-12-12/binary-a21-size44-structure). The ZIP there is unchanged from the original commit cited inside the archive: 225,796 bytes, SHA-256 `f543149aede74e859c1b540d1a5af7293d6241f49a1fa06e5354b5a90d0a4040`.
