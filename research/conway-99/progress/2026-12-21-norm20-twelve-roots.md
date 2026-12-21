# An independent norm-20 line appears on at most twelve cost-21 root edges

Zhang, Yongxian

Every angle-2 pair on a root edge is now a disjoint-dark-cycle pair with [exactly four equal-sign crossings](2026-12-21-dark-four-crossings/README.md); f=z−w has two independent 10-site signs, with four neighbors of the other sign at each marked site. Fix this f up to sign. The roots p,q have f-height two, i.e. two neighbors of each sign. Each has four signed switched neighbors, eight unchanged wing neighbors of height one (one contact of each sign on the two private cycles), its partner of height two, and the root triangle cap of height zero. Thus any f-marked edge is an isolated edge in the subgraph of exterior stations of height ≥2, and its endpoints have exactly one height-zero neighbor each. Write t for the number of physical root edges arising from f.

Let n_j count exterior sites of height j, and write Z for height zero. Double-counting contacts and pairs on the ten positives gives Σ n_j=79, Σ j n_j=100, Σ C(j,2)n_j=2 C(10,2)−10 C(4,2)=30. At an exterior site y of height h, its 14−2h exterior neighbors have total height 20−5h: (A²1_P)(y)=20−h, of which 4h arrive through the negative shore. In particular no h>4 occurs. If at least one site has height four or at least two have height three, then n_2≤24 by the pair sum; each root needs two distinct height-two sites, so t≤12.

If no site has height above two then n_0=9 and n_2=30. At a zero, the fourteen exterior neighbors have total height 20, so its number of height-two neighbors is 6+d_Z≥6. At a height-two site the ten exterior neighbors have total height ten, so d_Z=d_2≤5. Its value d_Z equals one when the site is a marked endpoint. Counting Z–height-two incidences gives 54≤2t+5(30−2t)=150−8t, so t≤12.

If exactly one site has height three and none has height four, n_0=8 and n_2=27. If t≥13 it must be 13, leaving just one unmarked height-two site. Thus the incidence count E_02 is at most 26+10. The height-three site has eight exterior neighbors of total height 5; each has height at most two, so at least three are not zeros, giving E_03≤5. Counting at Z now requires E_02+2E_03=6·8+2e(Z)≥48, whereas the preceding limits give at most 46. This proves t≤12 in every case.

The known same-edge uniqueness lemma charges at most one literal pair to a fixed f and root edge (two unequal signed direction differences cannot agree by their endpoint inner product: 10 on one defining endpoint, versus at most 4 for disjoint defining pairs of directions). Hence the existing tangent inequalities for positive-charge cost-21 counts can price the angle-two conflicts at coefficient 12 instead of 31, counting only oriented independent-shore norm-20 fields if desired. The proof itself concerns literal physical station incidences and does not assume any type is absent or restrict the Seidel rank.

Previous tangent inequality: [rank-38 chart](2026-12-21-rank38-chart-8900/README.md).
