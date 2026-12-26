# Unrestricted rank 38: corrected certificates for at least 21 real short directions

Zhang, Yongxian

**Theorem.** Every rank-38 candidate has at least 21 distinct unoriented true directions of squared norm 20, 22 or 24 in total. No assumption is made about the presence of 018, 024, 026, 337 or Fanos. This is a necessary count, not the exclusion of rank 38.

**Correction.** The [earlier six-box certificate](https://github.com/mxym/math/commit/8620ca44991aca03c79bfcb41faa8439e419b982) and the [earlier three-box certificate](https://github.com/mxym/math/commit/30041c2baa0c22f477a9523db458e3645ad3c8b7) reconstruct their reported linear combinations arithmetically, but used a contrast inequality proved when the scalar product between 016s in different residue buckets lifts uniquely from its value modulo seven. When ordinary angles three and four can both occur, 3 and −4 have the same residue. Unconditional cross-bucket orthogonality and the resulting dimension subtraction are not justified by that proof. The older three-box certificate also spent a native nonunit 028 payment which used these contrasts. Neither conditional ingredient is used here. The (conditional) arguments in which absolute product 3 or 4 is known absent have no such ambiguity.

**Replacement.** Form a matrix F with the D actual true 016 representatives as columns, choosing any sign on each. They lie in the real −4 eigenspace of dimension 44: with parameters (99,14,1,2) the two nontrivial eigenvalues are 3 and −4 and their multiplicities solve f+g=98, 14+3f−4g=0. On this 44-dimensional space, for every real t,
```
0 ≤ tr[(FFᵀ−tI)²] = 256D + 2 Σ_j j² b_j − 32tD + 44t².
```
Here b_j counts unordered distinct pairs at absolute inner product j. No contrast dimension or bucket orthogonality is used, and zero eigenvalues of FFᵀ are included. The six fresh simultaneous infeasibility certificates for total inventory ≤20 use respectively t=126,78,64,84,92,106 and 130,181,182,180,183,178 nonzero multipliers. They cover all integer D=0..432 and N=0..21560. The original 429 coordinates, physical short-receipt rows, finite kernels, mixed moments and case bounds have the meaning proved in the two referenced notes. Their exact mathematical statements are retained; every `clr/` row and the `nativeDoublePayment` row have been removed and are expressly rejected by the verifier. The verifier reconstructs the unrestricted base inventory, not the original final restrictions of the three-absence predecessor. Exact arithmetic proves a strict contradiction in each box. Thus ≥21, and in particular ≥11, hold on the *entire* rank.

**Reproduce** with standard Python, on the unchanged public inputs listed in the [previous package](https://github.com/mxym/math/commit/8620ca44991aca03c79bfcb41faa8439e419b982). No optimizer or private input is needed. For the pinned dependent directories follow that package and keep the neighboring atlas.py for native-016-contrast/check.py:
```
python3 -IB assemble.py
python3 -IB verify.py source.zip base.py native-016-contrast/check.py rank38-three-shorts/verify.py
```
The assembled JSON is 147200 bytes; its SHA-256 is `2cf6a6110633b838c03dcbe43816d72f4ba891d8a04e91fa6b5f6027fff55288`.
