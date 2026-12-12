# Three nonexistence results for binary projective three-weight codes

The following binary linear projective codes do not exist:

| Length | Dimension | Nonzero weights | Proof |
|---:|---:|---|---|
| 40 | 10 | 16, 20, 24 | [Walsh projection and exact finite checks](weight40/README.md) |
| 56 | 10 | 24, 28, 32 | [Cubic parity and derivative weights](weight56-64/README.md) |
| 64 | 10 | 28, 32, 36 | [Cubic parity and derivative weights](weight56-64/README.md) |

These are three entries marked open in Table 1 of Kiermaier, Kurz, Solé, Stoll and Wassermann, [On strongly walk regular graphs, triple sum sets and their codes](https://doi.org/10.1007/s10623-022-01118-z). We do not claim a classification of the other entries. The two derivative proofs are analytic. For length 40, the proof reduces to three finite checks, includes standard C++17 source and terminal outputs, and has been independently audited with all three checks fully replayed. An [alternative signed lift](audit40/README.md) independently tests the lift stage while reusing the geometric front end. It is not needed for the main replay.

This package is a preprint; the independent audit is not external peer review.
