# A rank-at-most-38 orthogonal double edge has at most four repeated paired far labels

Zhang, Yongxian.

This is the t=5 supplement to [the preceding t≥6 exclusion](https://github.com/mxym/math/commit/4253a841012650b44f41fc50c994539aaa996b91). The precise scope is the same: a *hypothetical* SRG(99,14,1,2) with Seidel rank at most 38 over F7, and an actual edge with two orthogonal centered cost-21 directions with disjoint, uncrossed dark six-cycles. This is not an elimination of all double edges or of rank 38.

Each of the 12 exclusive wing vertices at either endpoint names its one neighbor on each of the two dark cycles; its ordered pair of these two dark sites is its label. A label appears at most once per wing. Let t be the size of the intersection of the two sets of labels. **Then t≤4.** This supplement eliminates the complete t=5 layer: 910 of the 9,931 label representatives; 296,448 allowed true matching arrangements before stabilizer reduction; 268,912 canonical 39-site diagrams. All counts are for fixed labeled representatives, not numbers of complete 99-vertex graphs. The preceding note covers t≥6.

| Terminal reason | Diagrams |
|---|---:|
| strictly negative integer quadratic in an actual eigenspace projection | 263,783 |
| an actual exterior neighborhood cannot be completed (single star) | 4,334 |
| further consistency between exterior neighborhoods is impossible | 751 |
| exact physical contact branching and the F7 rank bound | 44 |
| Total | 268,912 |

The last 44 were regenerated separately from *all* raw exterior contact words using a fraction-free exact one-site projection and multifold rank branching. No rank-38 determinant square class is used: rank≤38 alone suffices in these searches. The input/true-edge matching generation, rank Schur complement and strict proof-return conventions are described in `previous-methods.md`. The label `HOLD` in the stage-one manifest means previous geometry tests were inconclusive; all 44 such items are closed by the included rank terminal, not silently counted as exclusions. Numerical eigensolvers can only propose an integer vector, never certify the sign.

## Reproduce
Use a C++17 compiler, system LAPACK for the diagram executable, Python 3.10+ and NumPy. Unpack the [self-contained replay archive](rank38-cost21-zero-t5-replay.tar.gz) (SHA-256 `7baeda60b3fa3f22899d55d29b4a6c712f037ee69cd387da331064a82b7054b2`) into a fresh writable directory and enter `zero-t5/`:

    sha256sum -c SHA256SUMS
    sh build.sh
    OPENBLAS_NUM_THREADS=1 python replay-extra.py 5 5

The replay selects the 910 representatives directly from the full 9,931-entry incidence file, checks exactly the same identifiers occur in the manifest, enumerates every compatible matching and its stabilizer weight, and verifies every leaf. For each rank-only terminal it rebuilds raw words and uses exact one-site projection; for other leaves it checks finite, sound necessary predicates. The source provides a fraction-free fallback for a missing integer negative witness. Full complete log: `extra-replay-5.log`. Per-terminal independent raw-word replays: `raw-terminal5.log`. The earlier methods file describes how to regenerate the full input: `python zeroorbits.py`, `python zerohalves.py 0 9931 zeroall.rebuilt.in`, then compare to `gzip -cd zeroall.in.gz`.
