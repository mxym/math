# Six negative tips force eleven missing blocks; exclusion of all N=8 five-dimensional native spectra

Zhang, Yongxian

Scope is the fourth rank-38 entry without true 125. On the eight-native-123 population, assume the two [remaining five-dimensional spectra](https://github.com/mxym/math/commit/81fc52962810adec0e9d9d9a01475a8a645f6b5a), both previously restricted to D=412. Each is actually impossible, regardless of D. **Every surviving N=8 Gram must have dimension exactly six.** This does not exclude all six-dimensional spectra or the complete N=8 case.

## A local opposite bound

More generally consider any genuine native 123 Y with independent positive shore, orthogonal to all 016s. If p is a positive point, let A be its six negative neighbors. Let s_p=70−D_p count the lost 016 blocks at p and let ε_pq=20−R_pq be the edge deficit. From the [positive-pair separation bound](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce) one has
`
25+s_p ≤ Σ_{q∈A} ε_pq .
`
There are exactly 4s_p missing transversal triples of neighbors at p, with each tip q appearing exactly 3ε_pq times. Sum the sizes of their intersections with A. Each missing triple contributes at most two except for a triple wholly in A. There are at most binomial(6,3)=20 of the latter. Thus the *opposite* local bound is
`
3 Σ_{q∈A} ε_pq ≤ 8s_p+20.
`
In particular s_p≥11. If A includes a matched pair of tips (necessarily the unique negative edge of Y), then only 16 of its three-subsets are transversal and s_p≥12. If s_p=11, every missing triple contains at least two tips of A: the two inequalities must both be equalities and all 20 triples in A are then missing and transversal. Thus if two Ys are positive at such a root their sets of six negative neighbors meet in at least five: any three-subset of the first with two elements outside the second would violate this equality.

## The two exact station prices

The [five-type original station ledger](https://github.com/mxym/math/commit/40e703f11cf5e7625e5919bfcb69c8c0e647ea71) applies verbatim. Replace the positive-root floor of nine by eleven and insert the six-tip upper bound for every signed-positive label at the root. No integral-level binning, search over individual graphs or numerical infeasibility test is needed. The rebuilt small original-input-free certificates give:
| eight-field digit string | necessary site words | columns | exact conclusion |
|---|---:|---:|---:|
| 0102022210220200222201220120 | 53 | 1,419 | total S>338 |
| 0202122120022222202222221100 | 47 | 1,192 | total S>338 |
But the whole N=8 original price gives D≥412, hence S=6930−16D≤338. With [the complete eight-field catalogue](https://github.com/mxym/math/commit/cc59653213ca520eae2b041a6c5f525ed0eebf9f), the [four-pair exclusion](https://github.com/mxym/math/commit/33799450bb79b3851eca01927eeab94570181bce) and the [rook exclusion](https://github.com/mxym/math/commit/81fc52962810adec0e9d9d9a01475a8a645f6b5a), these were the last two Gram types of dimension at most five. In particular, by the [global contrast bound](https://github.com/mxym/math/commit/628610c16d35291227a70b88b42783dc541d797f) the dimension-six, no-contrast regime is necessary. Do not count the hundreds of other six-dimensional Gram types as eliminated by these two certificates.

Run `python3 -IB verify.py` with `duals.json` alongside it. The standard-library verifier independently reconstructs the spectral label possibilities over the rationals, all directed edge orbits, new and old inequalities, and all columns. It debits any positive coefficient rounding against the actual maximum possible column quantity (as in the original ledger) and strictly passes 338 after that debit.

Independent cold replay of both certificates passed. In combination with the [D=414 exclusion](https://github.com/mxym/math/commit/1e9f5fa383f18cfc6641d31db78ea02e006e4488), N=8 now requires true dimension six and D∈{412,413}.
