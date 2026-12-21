# Clean/double-hat exchange fourteen is impossible at Seidel rank at most 38

Zhang, Yongxian

In a putative SRG(99,14,1,2) of Seidel rank at most 38 modulo 7, two genuine 226 fields \(C,T\) on the same nonadjacent positive diagonal, with both common hats zero in \(C\) and negative in \(T\), cannot exchange fourteen negative sites. No shells are assumed absent and no negative-triangle hypothesis is used. The same verifier handles exchange fifteen, whose status is listed separately.

## Common geometry and exhaustive extension

Use the [published exchange-sixteen conventions](../2026-12-21-226-clean-double-r16-all-covers/README.md): square corners \(0,1=P\), \(2,3=H\); \(X\) is the eight \(C\)-zero private A sites (four per \(P\)-wing), \(Y\) the eight isolated \(C\)-negative private B sites, and \(M\) the four square-edge caps. The four \(X,Y\) block matchings give the same five possible cover cycle types. The four cap-adjacent sites in A, denoted \(K_A\), are distinct and paired across their opposite cap. The clean link at each \(P\) corner matches each of its four X sites to a distinct C-negative A site, and has exactly one internal C-negative A edge left. Every C-negative A site has exactly two X contacts: it has three A-or-cap neighbors (the own-link mate and two common-neighbor slots with the other positive corner), one of which is its unique C-negative mate. Conversely every X site has exactly three C-negative A neighbors: it misses all caps and other X sites, and the same own-link and opposite codegree count gives three A neighbors. These facts and the extreme wing splits are detailed in the [companion hand proof](../2026-12-21-226-clean-double-r15-extreme-wing.md).

Let \(t=|S|\), where \(S=X\cap N^-(T)\). The exchange is \(12+t\), with \(t=2\) at fourteen and \(t=3\) at fifteen. Each T-negative A site has just one T-negative neighbor, also in A, giving a matching over four negatives per wing. The independent S sites each match a distinct J site from \(J=(A\setminus X)\cap N^-(T)\), of size \(8-t\). The remaining \(8-2t\) J sites form \(4-t\) J–J edges, also their C-negative mates. The first \(t\) J sites have distinct C-negative mates \(R\) outside \(J\cup K_A\). Thus the fixed \(P,H,X,Y,M\) labels are followed by \(8-t\) J sites, then \(t\) R sites, then four K_A sites. The total remains 36.

If \(s_i\) S sites occupy a wing it contains \(4-s_i\) J and \(s_i\) R. Each \(X\setminus S\) site has five T-negative neighbors and these can only be J or dark: it cannot see the hats because they are already paired to the edge caps in its root's link, caps and S by the clean complementary isolation of X, and all B sites are T-zero. If its own-link mate is T-negative that mate is already J. Otherwise the mate is another same-wing T-zero A site and a dark negative cannot use this adjacent pair as its two zero seats, since it already shares the positive corner. With only six zero seats per wing and distinct witness pairs, the site then has at most four dark neighbors, and at least one J neighbor. The two wings each have at most one internal T-negative matching edge: if there are \(m\) in one wing, there are \(m\) in the other, and ten dark negatives plus \(2m\) opposite-wing negatives with internal mates use distinct pairs among the six T-zero seats. The \(1+m\) pairs already mated in the positive link are unavailable, so \(10+2m+1+m\le15\). The hand proof excludes \((0,2),(2,0)\) at exchange fourteen and \((0,3),(3,0)\) at fifteen.

For each normalized fourfold-cover core, the generator:
1. Takes an orbit-minimal S subset under actual checked automorphisms of the twenty-site core. It labels the first \(t\) J sites by their unique S mate, and the remaining J sites by unordered J–J pairs. Each J chooses its wing and two X neighbors: one S and one \(X\setminus S\) if mated to S, and two \(X\setminus S\) otherwise. It checks partial codegrees, wing sizes, and both negative inner matching counts.
2. Completes the C mates \(R,K_A\) and their X neighbors. J's R mate is on the same wing exactly when J has no same-wing X contact. In that case the R site's two X contacts are both across the wings. If its mate is across the wings, it already uses one opposite common-neighbor slot and must have one X contact in each wing. A cap mate in \(K_A\) likewise has one in each wing. All other anchor edges are fixed by the C-negative matching, isolation of Y, and the square/link definitions.
3. Checks the 36-anchor Gram and generates the two ten-edge dark-pair decks and their matchings. The dark projection, all Y incidences, residual codegrees, the three aggregates and real/modular Gram tests are precisely those in the exchange-sixteen proof. Enlarging the J label block as \(t\) changes just changes which A vertices are T-negative in the corresponding row formulas.

Two attached J descriptions are identified only if a checked core automorphism transports the J–S placements and unordered J–J pairs; their R labels transport via their C-mates. No quotient is imposed on the later R/K_A extensions, which may include redundant cores but do not omit an orbit.

## Exchange fourteen closure

Use Python and NumPy, no solver or tolerance: `python3 verify.py 2 PART 1` for `PART=0,1,2,3,4`. Arguments are \(t\), zero-based cover selector, and smaller S-wing size, followed optionally by inclusive first and last projection-core index and a search flag (0 for counts only). Thus `python3 verify.py 2 2 1 1 336 1` independently replays the third row.

| Cover | J cores | 36 anchors | A decks | 36-PSD | Projection cores searched | Residuals |
|---|---:|---:|---:|---:|---:|---:|
| \(1^4\) | 201 | 880 | 108 | 80 | 76 | 0 |
| \(2\,1^2\) | 816 | 4,060 | 360 | 312 | 312 | 0 |
| \(2^2\) | 630 | 4,136 | 336 | 336 | 336 | 0 |
| \(3\,1\) | 1,336 | 7,488 | 612 | 544 | 544 | 0 |
| \(4\) | 1,216 | 7,780 | 552 | 536 | 536 | 0 |

Every row was a complete exact interval from its first to its last projection core, with no residual. In all, **1,804** projections are covered. A separate replay reproduced the full first row and the terminal core and full generation totals of each other row, again with zero residual. The attached verifier asserts the covered counts in this case and raises an error on a residual.

## Exchange fifteen status

The first cycle type of the remaining wing split is completely checked: `END 3 (1, 1, 1, 1) 1 (86, 2136, 128, 128, 128, 128)`, all false. Other cycle types are not claimed closed in this manuscript version. Count-only runs give 970, 1,440, 2,208, and 2,880 projection cores for the other four types.

Together with the [exchange-sixteen exclusion](../2026-12-21-226-clean-double-r16-all-covers/README.md) and the absent neutral 024/026 in the last rank-38 six-type support, this leaves exchange fifteen as the only open distance for this mixed clean and double-negative-hat pair in that support. This is not a rank exclusion.
