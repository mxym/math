# The two remaining eight-type supports have disjoint 016 and 024 stocks

Zhang, Yongxian

Throughout, rank 38, no genuine 018 or 026, and exactly eight of the ten published genuine types. By the [six-support inventory](https://github.com/mxym/math/commit/0fe7f291d237bdecb06e16cd2f68b07e020d8cbd), the options are the compulsory seven types extended by 125 or 230. In the +125 row set U228=U230=0; in the +230 row set U125=U228=0. Never suppress raw 125, raw 026, or true 121. The following are simultaneous necessary conditions, not a nonexistence proof.

| additional type | D, unoriented 016 | L24, unoriented 024 | g, genuine 121 | B, genuine 337 |
|---|---:|---:|---:|---:|
| 125 | 108–319 | 2,251–12,292 | ≥1,714 | 88,188–95,904 |
| 230 | 346–433 | 18,765–25,021 | ≥1,952 | 79,214–89,704 |

The direct integer ceilings for g are 1714 and 1951, the latter rounds up to the next even integer by the published 121 edge pairing. Thus, for instance, 320–345 016 lines cannot occur on *either* exact-eight support. Nine- and ten-type supports need not obey the table.

## Bounding common sites without inferring true absence from raw absence

Take distinct 016 lines, orient f,g so f·g=j≥0. Let A be their common sign agreements, B their disagreements; |A|−|B|=j. No edge joins A to B, as it would be a same-shore edge in one of the two bipartite 016 supports. At j=0 the blocks have equal size. No block has three sites of one sign: for three putative such sites p,q,r the shifted field d_p+d_q+d_r−f−g has charge three and squared norm 29<33 (reverse signs first if necessary). If p,q are two same-sign agreements (or disagreements, after reversing g), the vector u=d_p+d_q−f−g has charge two and norm 26. Its two positive entries u(p)=u(q)=1 exhaust the entire positive budget ∑u(v)(u(v)+1)=4. Every opposite-sign agreement therefore has to be adjacent to both p and q. If |A|=|B|=4 this gives a shared K2,2, impossible for orthogonal 016 lines by the [shared-square exclusion](https://github.com/mxym/math/commit/be3725d51427e2f1d8bf6e4e65953226ae9ecdf8). If both blocks have size three each is a 2-edge star, and the two stars are anticomplete. Enumerate the two actual 016 supports with their shared stars identified. The independent standard-library checker verify_common.py lists all 464 ordered anticomplete disjoint two-star pairs per deck. It checks every sign-respecting identification (agreement preserved; disagreement reversed), equality of the shared induced graph, and pairwise actual codegrees in the union. None survive. This proves, without any palette or rank restriction, that orthogonal 016s have at most four common sites and at most two common edges.

For j=1 and j=2 in the +125 palette a pair of sites of the same sign cannot lie in one agreement cell: the two-root tariff would produce respectively genuine 228 or 230, both forbidden. In a disagreement cell their opposite orientation would have negative signed inner product, which is excluded by the same two-root tariff. (See the actual same-shore price in [the independent 339 theorem](../2026-12-26-all-rank-016-angle-five-independent-339/README.md).) Consequently, |A|≤2 and |A|+|B|≤3 for j=1, or ≤2 for j=2. For j=4, f−g has norm24 and charge zero, hence is signed unit (all nonzero entries ±1) in these spectra, so the two supports have exactly four common vertices. The six-exclusion and older exclusions leave only j=0,1,2,4.

Now count pairs of 016s through an unordered pair of physical sites. Each 016 occupies 32 edges and 88 nonedges. If a site pair is occupied by m different lines it contributes binom(m,2)≥km−binom(k+1,2). Separating the 693 actual edges from 4158 nonedges yields, for all nonnegative ke,kn, the +125 inequality
```
6b0+3b1+b2+6b4 ≥ (32ke+88kn)D − 693 binom(ke+1,2) − 4158 binom(kn+1,2).
```
The left side bounds all common unordered pairs using the proved maximum intersection sizes. The other optional new price comes from the published same-shore 226/228/230 tariff: summing over the 56 same-shore pairs per 016 and all 4158 possible hosting nonedges gives G226+3G228+6G230+2b4 ≥ 56kD−4158 binom(k+1,2). Its 4-angle cost uses at most two same-shore pairs. No occupancy inequalities are needed for the +230 column. Every other positive row comes from the full-fourth seven-price proof.

**Concrete obstruction to attack.** Every 016 contains 20 four-cycles and the whole graph has 2079 (each nonedge is one diagonal, each square has two). The lower bound D≥108 in +125 forces at least 81 repeated square incidences. A physical square cannot be shared by distinct angle-zero 016s; the 1 and 2 angles cannot even share its four vertices in this palette. Therefore every such repeat is at angle four, not merely a formal 024 route. Neither their total exclusion nor the full +125 branch is claimed.

## Reproduce
```
python3 -IB verify_common.py
python3 -IB verify.py rank38-four-families.zip ../2026-12-24-rank38-global-small-shelf-prices/verify.py ../2026-12-21-rank38-six-type-convex/replay.tar.gz ../2026-12-26-rank38-fourth-angle-five/joint.b64
```
As in the seven-price proof, each of the four original inputs is hash-pinned. The 14 exact signed combinations are reconstructed in all 221 original coordinates using standard-library Fraction, not the compressed 137 coordinates from which the duals were discovered. The optional true absences are tested separately for each face. No unpublished continuations or floating values are used.

An independent cold replay of both the finite shared-star enumeration and all 14 exact prices using the four complete pinned source inputs exited zero: 464 single-deck ordered stars, no surviving glued pair, and all 14 original-coordinate identity ceilings reproduced.
