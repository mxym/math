# Rank-independent exclusion of the 312 component template

Zhang, Yongxian.

**Claim.** In the [previously classified three-component](https://github.com/mxym/math/commit/b36c2a0801c3bbda9663648c1aa53d39324f3215), girth-at-least-six branch for a true 337 marking with no signed-unit 026, the particular rooted template (3,1,2) cannot occur. The calculation neither assumes nor concludes a bound on the full Seidel rank. The other templates (1,1,4) and (3,1,1) require separate arguments.

Run on a 64-bit Linux computer with Python 3.10+ and NumPy:

```sh
OPENBLAS_NUM_THREADS=1 python verify.py --jobs 2
```

The default is one worker; parallel workers use fork. `--frontier` stops after regenerating the full near catalogue. No external data, stored solutions, solvers or network are used. The two deck sums are determined by the positive roots. Thus the joint 45-site PSD test is a six-dimensional Schur test. A floating eigenvector is used *only* to propose an integer negative quadratic certificate; all other cases receive an exact PSD test. The axial and cross-deck 2×2 tests explicitly check signed-64-bit product bounds, including both diagonals, before multiplication. All determinant arithmetic on the 43-site pivot uses Python integers.

Each qualifying same-deck pair in the 45-site seed has just its root as known common neighbor. A second common neighbor is mandatory and is a far zero. The code enumerates every admissible six-negative neighbor mask and opposite-deck contacts. For each candidate it checks the 44-point Gram determinant against the single rank-independent requirement
`det ∈ 3^86·({s² : s∈Z} ∪ {7s² : s∈Z})`, zero allowed ([point-lattice determinant criterion](https://github.com/mxym/math/commit/a10b2d62824b97061b36b1b37c295d67eb3acb2f)). It rejects a seed only when one mandatory pair has **no** admissible far vertex. A singular chosen real pivot is returned as unresolved, never rejected; there were none. The GF(7) ranks printed are merely a diagnostic on the 45-site seed, not a full-graph rank condition.

**Expected near counts:** 16,230 decks per shore; 8,115 first-shore representatives; 5,894,595 pairs after cheap compatibility; 352,852 one-side-reduced PSD pairs; 705,704 fully labeled pairs; 176,493 subgroup-orbit representatives. SHA-256 of sorted compact-JSON representatives: `8edb3d30847bb140a8ef4e09425e04fb8ba6f92df294d04aa9f645b6fb273647`. The checker asserts this digest and all reported counts.

**Observed complete parity-union run (three workers; runtime is hardware dependent):**
```text
ALL DONE 176493 [(38, 1), (39, 40), (40, 4348), (41, 26069), (42, 146035)] open [] seconds 2169.5
```
The same near catalogue was also independently regenerated as part of the stronger even-rank ≤42 determinant screen; its terminal check is not a second independent run of the broader parity-union filter. The final lightweight single-file verifier removes unused lower-rank routines, inserts explicit int64 and digest assertions, and otherwise retains the same near and far tests. Source SHA-256 (UTF-8, LF, terminating newline): `4f8c105035fddd72a01d899c110d30e775ec7baed8b89d4c3647357adb18a6e5`.

The final standalone checker was independently rerun through `--frontier`; it matched the near counts and digest (161.2 seconds under the first independent cloud load cited here). The complete broad parity-union far result above is the coverage evidence for the rank-independent conclusion.

## Separate feasible-even-rank replay

The independently run alternative driver `verify-feasible-even.py` regenerates the same entire near cover and applies the feasible-even-rank determinant condition through rank 42 using the preceding capsule. It also returned zero holds and the exact same histogram after **3,378.39 seconds** with two workers. This is corroboration in the feasible-even-rank scope; it does not replace the broader parity-union check for the rank-independent claim.

```sh
OPENBLAS_NUM_THREADS=1 python verify-feasible-even.py ../2026-12-22-rank40-337-template312/capsule-verify.py --jobs 2
```
