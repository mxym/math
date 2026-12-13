# The marked-width-44 alternatives on a 19-cut of a 118-cap

Author: Zhang, Yongxian.

In PG(6,3), let a 118-point cap have no four-space with twenty or more points, and no four-space with nineteen points containing a solid (a projective 3-space) with nine or more points. Assume the width-45 or width-46 companion under discussion is internally free of nine-solids. In a pencil through a 19-cut, **neither** of the two sorted width profiles

    46,44,43,42   or   45,44,43,43

can have a nine-solid in its width-44 member. This is an obstruction **only to the marked variants**. It does not remove their unmarked variants, or the pattern 46,43,43,43, or give a new unconditional bound. No nine-free hypothesis is imposed on either of the two smaller members.

The conditional application at mxym/math e9eb1bcc55f5835ebc0a1724f90a54144ab7bc69 assumes instead: no four-space with at least nineteen cap points through a solid with at least nine, all hyperplanes of width at least 45 internally free of nine-solids, and maximum width at most 46. Its cited prerequisites give the needed no-twenty condition. For the marked-44 input no solid has ten points: if a solid had s≥10 points the thirteen four-spaces through it would each have at most eighteen, while their widths sum to 118+12s>234.

Read GEOMETRY.md for the local coordinates, transport by affine symmetries, both deletion budgets, the old-label bound, and the frequency argument. The three files in pm19 are the unchanged bootstrap sources of mxym/math 5066cf2628e2afea27e4f4df004278ee8605b3c6. Its PUNCTURE.md describes why all 69,982 incidences are covered, including the least admissible flag choice and the unique auxiliary puncture; the present argument uses neither the old three-member conclusion nor its matching search to remove any row. Both larger members share the identical actual 19-cut. The punctured classifier for the unmarked larger member uses that cut, whose largest solid has size eight as checked for every marked incidence. The missing twentieth reference direction is not an actual cap point. Here Δ and Γ are charts 0 and 1, with labels indexed by five ternary digits most significant first. The overlap p is not a quota for the marked bank: every one of its 25 labels is retained throughout.

## Inputs and coverage

| Chart | Overlap p | All incidences | Representatives | Inclusive native rows |
|:---|---:|---:|---:|:---|
| Δ | 23 | 104 | 16 | 1–16 |
| Δ | 24 | 58,562 | 10,783 | 17–10,799 |
| Γ | 24 | 11,316 | 2,194 | 10,800–12,993 |

SOURCES records all pre-run digests, including those of the two regenerable inputs omitted from the archive. MODELS.txt records their generation. The first two lines of marked-input.txt are the chart directions and the 36-label parent. Every remaining line is the chart, overlap, zero-based source incidence and its 25 actual labels. The owner records serve only to cover the original inputs; no transitivity or orbit-size assumption is needed. The optional owner check separately verifies additive maps by generators, stabilizers of the puncture, sign-and-translation witnesses for the parent, and the exact centered image for every row.

For every representative the same search tests **both** quotas together. The first budget only allows nine deletions out of A and requires at least seven or nine extras, respectively. The second allows ten deletions but needs at least twelve extras. The paired frequency tests keep a node if either of its own remaining budgets might meet its own deficit. The common deficit before |U| reaches ten is the smaller one. An inherited deficit reduced by one still bounds all completions of the longer prefix.

## Receipts and checks

Each native log is a single real invocation on the full table via stdin, with the source, table and executable digests, exact inclusive row bounds, argv, each FRAME line, DONE and the process exit. FRAME fields after the prefix are: native row, chart, p, incidence, initial count of eligible non-Ω labels; then DFS nodes, nonpositive-deficit visits, eligible completion probes, old-restoration calls, full D attempts, pre-frequency branches, frequency rejections, reserved zero. The root accounts for one node in addition to retained branches. Exits 8 and 9 would respectively report an inconclusive size guard or survivor, not a proof.

All sixteen production intervals ended with actual exit 0. The search visited 115,466,972 DFS nodes, after screening 1,082,264,249 branches by the frequency routine and rejecting 966,810,270 of them. No visited prefix reached a nonpositive deficit. Thus the fast proof does not depend on old-sign restoration, the terminal C relaxation, or a claim that merely individually feasible C labels are compatible. The six control rows use 58,828 nodes in fast mode versus 1,817,679 with the secant matching and frequency tests disabled. In the latter mode one prefix of row 2 reaches a completion probe but fails the necessary C test. This is a control for those two filters, not an independent implementation of the entire search.

Use CPython 3.10+ with assertions, Linux x86-64 with POPCNT and GNU C++17. Extract pg63-n119-no-nine.tar.gz from pg63-cap-upper-118.tar.gz at mxym/math 78e084a9cf5afa8878540a48c31deb5bc2d5ba95. Extract components/force119.tar.gz (SHA256 f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e) from that inner archive. No old size-119 joint-search conclusion is used. Run from this directory:

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --geometry ../force119.tar.gz
    python3 -B -S -u verify.py --sample ../force119.tar.gz
    python3 -B -S -u verify.py --full ../force119.tar.gz

The first Python command checks the terminal ledger only. Each optional mode first rebuilds the incidences and checks all owners; alternatively supply the already-generated frames.txt of SHA256 6b1dc76b5c66444d8a49473dc672a0dbd2f05164e8b7180b34ebe09355cad22e instead of force119.tar.gz. Sample mode adds the three slow controls, the first production block and four fast controls in the two other classes. Full mode replays all sixteen production blocks and all three slow controls. Replay compares every native output line. No binary hash equality across toolchains is required. The commands are alternatives, not cumulative prerequisites.

## Separate replay

The [original archive](fixed-marked118.tar.gz) has SHA-256 `7850acd219558d50be029e205033be7e8517f7f3c756bf8b8ae95034f39d2b53`. The [separate replay](root-sample.log) regenerated the full input and checked all 69,982 representative ownership records, then ran the sample mode described above. The other long intervals retain their original receipts.
