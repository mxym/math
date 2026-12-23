# Graph-wide four-family surplus: 2,987 plus B, and larger population-dependent prices

Zhang, Yongxian

For an actual rank-38 Conway graph, write N016,N018,N026 for the oriented signed-unit neutral field populations, and B for the genuine charge-three norm-37 population in the 2-positive orientation. No missing marks or automorphism are assumed. The graph-wide scalar certificate is

    36 N016 + 48 N018 + 2 N026 + 5 B ≥ 311604.

It is a single exact nonnegative linear combination on the original 138 coordinates, not the sum of independently optimized benefits. With S = 8 N016 + 9 N018 + N026 + B it says

    S ≥ 233703/4 + 5 N016/4 + 5 N026/8 + B/16.

The 016,018,026 inventories are even by antipodal symmetry. If S=58426 the one-quarter slack forces N016=N026=0 and B≤4, whereas then 9 N018+B=58426 implies B≡16 (mod 18). Thus S≥58427. After retaining the full 337 bad-slot transport, the reducible excess satisfies

    R′ − B ≥ max(2987, ceil(2985.75 + 5 N016/4 + 5 N026/8 + B/16)).

Here R′ counts records beyond the first in the 55,440 slots even *after* the already-certified 026-side [cost-14](https://github.com/mxym/math/commit/1f342b8669d3aae2fa5949ca9b8ecf55adec3f90) and [016-versus-026 cost-16 deletions](https://github.com/mxym/math/commit/98ba1d11576291bfdb38469215aa856fb5cec71a). More precisely the right side increases by any verified unspent surplus of the separate 026/337 physical ledger; in particular the existing 4L16+9L18+13D0+8D1+4D2 improvement can be added. The scalar certificate does not spend those edges a second time.

**Replay.** Save the original [four-family input archive](https://github.com/mxym/math/tree/0f9fdf6f4ddb890cf268fb022819b11d6ba90f6b/research/conway-99/progress/2026-12-23-rank38-four-family-overlap-2986), decode/assemble it as in its README, and put its atlas.json.gz and unres.json.gz in DIR. Run `python -I verify.py DIR` with standard Python. The verifier checks the original uncompressed SHA-256 hashes and every coordinate of the equality. Its 45 strictly positive inequality prices use only elementary nonnegative physical atoms, original global color cones, universal marking/nonnegativity rows and the all-rank bound G121≤2772; the other 11 rows are signed original global color equalities. The extra 026 edge rows are **not needed** for the new price.

**A sharp fractional control for the original objective.** Run `python -I verify.py DIR --corner`. The separately included exact rational point satisfies all tested raw atom/nonnegativity rows, all global color equality and inequality rows of the user-supplied source, every row of the user's earlier 29-price scalar certificate, and the explicitly added real edge/orthogonal-121 prices. At that point N016=N026=B=0, N018=6491.75, G121=G024=2772; the 026 edge correction and common-zero-337 correction both vanish and S=58425.75. This proves sharpness of the *old constant in that scalar relaxation*, not realizability or a barrier against constraints outside it. It is not used to prove the new integer result.


**Independent replay.** Reconstructed the original user ZIP and ran the exact supplied verifier with --corner in a fresh directory. The 45 positive rows and 11 signed equality multipliers matched every one of the original 138 coordinates. The integer step and exact fractional control both passed; exit code 0.
