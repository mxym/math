# Actual 020/022 edge rows and an exact low-B obstruction to the present collision ledger

Zhang, Yongxian

Let N_t count actual oriented neutral fields and L_t=N_t/2 actual unoriented lines. Define E_t for t=20,22 to count all pairs of a directed field and a host edge whose two values are +1. Both shores of a neutral field have the same induced edge count e. Norms 20,22 have no nonunit correction. A host edge has 693 choices. In the raw station atlas the edge pattern (charge 0,norm t,+1,+1) has canonical ordinary-sector key [1,"W",[-7,63+t,2,2]]; 9t is nonzero modulo seven, so no exceptional-sector contribution. Thus E20=693·344·atom468, E22=693·344·atom471. The attached independent label checker derives both keys. Also N22=(99·344/11) nonneg('W',(0,22,-1)): each true directed field has exactly 11 negative sites.

For collisions of two ordinary 018 fields at one slot, all products are 10,8,7. On an actual 020 line the upper prices by e=0,1 are 369,140; with at most three unoriented actual 016 they are 333,128. On an actual 022 line e=0,1,2 the respective maxima are 22,12,2. These give C20≤(369N20−229E20)/2, or (333N20−205E20)/2 with L16≤3, and C22≤11N22−5E22. Substitution in the previously certified no-j9 rooted deficit (44b9cda9) yields the universal rank-38 necessary row
  47772+21(2772−V121) ≤ 452N16+2940N20−1832E20+176N22−80E22+6N26+15B.
If L16≤3, use 2652N20−1640E20 instead. All multiplicities here are explicit; the positive shore edge of each choice of orientation is counted in E. This substitution does not assume any field family is absent.

**Negative control, not a graph.** Here is one exact rational point in the public 138-coordinate relaxation. The physical scalar projections B=N16=N20=N26=0, N18=6492, N22=272, E20=E22=0, V121=2772, G333=0, G228=4744 and G444=0 are all integers. We do NOT assert that all remaining linear statistics are integers. The point satisfies every row in the source atlas (including the eight xhi mark ceilings), and every expanded color equality and every positive-weight color inequality of the five source packages. Both the surplus bound and the price inequality above hold. The supplied standard-library checker uses Fraction throughout, verifies both original input SHA256 hashes, and substitutes the exhibited coordinates; no optimizer is required. The optional --extra checks that no original atlas row is negative. No lower bound on B, upper bound on N22, or full-graph realization follows from this point.

There is a simultaneous *integer marginal* control for the rooted-slot inequalities: at 81 host roots use 530 single slots and 30 doubles, and at the other 18 use 529 singles and 31 doubles. This fits the 560 available slots at each root and gives 52,452 singles and 2,988 doubles, all of the latter paid as product-7 pairs, accounting for all 58,428 rooted occurrences. All beta(m,2), beta(m,5), beta(m,6), same-signature triple and 3T mixed-line demands vanish at these marginals. Of the 136 hypothetical e0 unoriented norm-22 lines, pay 22 doubles with each of 132 and 21 with each of four. This respects their current per-line capacities with only four spare tickets. This last distribution is a witness for aggregate capacity ONLY; it does not construct the lines, consistent root labels, fields, or host. A different point may have more than 136 lines.

Use the original two uncompressed-source-hash-verified inputs (atlas.json.gz and unres.json.gz) of commit 0f9fdf6f4ddb890cf268fb022819b11d6ba90f6b:
    python -I verify.py PATH_TO_INPUT_DIRECTORY
For the two new labels, use the public 2026-12-21-rank38-five-support-54/station-atlas.tar.gz:
    python -I labels.py PATH_TO_STATION_ATLAS


Independent standard-library root replay on the original pinned inputs returned 5188 nonnegative atlas/color rows, 344 exact color equations, the specified boundary and integer slot checks, and 0 negative labels under `--extra`. The atom-label scan returned both 468 and 471 and scaling 238392. The exact control also has G222=0 and C222=0; this is still a relaxation control, not a graph or a global upper bound on any of these inventories.
