# Rank-two restrictions at the 40-point section

**Author:** Zhang, Yongxian

Assume a 76-point binary Sidon set in dimension twelve, affine hyperplane width at most 45 and nonzero sum g. On H=g⊥ write q as half the evaluation weight modulo two. Assume its polar rank is ten, q(a)=0 at the nonzero polar radical vector a, and the sections have sizes 36 and 40. If the 40-side projected to X=ker(a)/⟨g⟩ has rank two, [SIGNED.md](SIGNED.md) gives a signed-coset identity and the resulting three possible bias cases. [CELLS.md](CELLS.md) proves that in the **zero-bias** case the 40 points split further into four cells, with sizes (12,12,8,8), (16,8,8,8) or (12,12,12,4) and each point sum zero in X. The assumption is **not** eliminated.

The only preceding theorem required is [R, projected section ranks](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md). Its §1 supplies the two spectral bounds and the quadratic signs on the frequency quotient. Its §2 forces bias +1/2 for the 40-side sign in rank two, and excludes the case where that original section sum is zero instead of g. The bias λ used here is a *different* one, on the negative affine coset of that sign. No frequency-line classification from the 36-point side is used.

The argument is mathematical. `sh replay.sh` checks the hashes and reproduces only the short corroborating calculations in CELLS §6. Requires Python ≥3.10 with assertions enabled.

The original `sidon12-size76-q0-40-signed-coset.zip` has SHA-256 `a1b7fca6824c9cdfd8709381684f360faf08a4a4b8b8b1ec67a27556cc7241ce`. The signed-affine Fourier identity and four-cell argument were independently reviewed. The companion arithmetic replay matched the original output; see `independent-replay.log`.
