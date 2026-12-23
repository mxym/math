# Direct middle-angle five-station flags are forced, without cube or parallelogram alternatives

Zhang, Yongxian.

Only the rank-38 final exactly-seven palette 016,020,121,125,127,226,337 is under discussion. Genuine 018,024,026,228,230 are absent in the ordinary graph. There is no subfamily, minimum-field, small-defect, or triangle assumption. In the notation of fbcf9ca34e7806b2aad58b208371aca8f9592476 and 634ea566b994788bf697e9a64678fe1b31dc59e0, define H_mid to count ONLY actual (unordered two 020 lines, common aligned alternating square, corner, distinct common occupied neighbor of that corner outside the square) at aligned product 7,9,10,12, with their physical weights j+2(a−6). Here j=1 or 2 at a=7, and zero at the others. It is a weighted flag count, not a count of fields, pairs, or distinct vertices. Write d=G014/2=0,1,2 for the number of ordinary unoriented Fano lines. Then:

    d=0: H_mid ≥ 56444;    d=1: H_mid ≥ 4763;    d=2: H_mid ≥ 1438.

In particular, unlike the earlier bounds with P1,P2 or high-angle cube terms, this forces actual pairs sharing the full rooted square AND an extra aligned neighbor on all three cases. B=Σ b(f) over the full unoriented 020 family can be retained as indicated below. This is NOT a contradiction of the last palette. The previous 166 disjoint common-square pairs need not all have an additional tip.

### Paying product six by actual bounded-center decompositions

Let G=G020 be the whole directed true020 count (G≥11844), F=G014=2d, U=G123−99−7F, E=693(344a769−343a770), T=C123−99, E0=693a770. U,T count ordinary versus original/native genuine charge-one norm23 fields; E,E0 count those with their unique possible positive edge, in the respective sector. In particular 0≤E0≤T and 0≤E≤U. Original C014=0 at rank38, and station fields all belong to that original sector. E and E0 have no additional orientation factor. See the ordinary-123 stock theorem and the public canonical station atlas.

Take a physical term in H6, of product exactly six and opposite overlap one or two. It gives a neutral doubled norm28 line w; fix an orientation and a +2 pivot once. A source yields one actual unordered signed decomposition f+k=w, and no source pair is counted twice before its literal number of direct square-corner-tip flags is charged. As in 634ea566, single-double lines are ≤6U−2E, adjacent-double lines ≤E, nonadjacent-double lines ≤21d. The respective **native** single and adjacent lines number ≤6T−2E0 and ≤E0: the earlier inverse uses h=d_t−w or a reflected pair of such h, and station addition/reflection and sign do not change native membership. Nonadjacent-double lines are nonnative: subtract the station difference to get a true Fano. The previous per-decomposition direct weights are ≤9 (single) and ≤28 (double) except for 20 extra on a cubical opposite-double pair. The previously verified full cube double-count gives a total extra ≤50B+40K_hi, where K_hi counts actual pairs and common aligned cubes at all five high products.

Apply 66b7e47aed7541e833276e92a71eeb064884dfcc. A single or adjacent center has at most 21+d decompositions if nonnative, 172+d if native. Nonadjacent centers never need more than 20, by 7059b09b5d4a7090e3c29aa79843afc58c69d9a8. Taking the whole population at the smaller cap, then adding 151 times the native portion, gives for each fixed d
    P_d=(21+d)(54U+10E)+151(54T+10E0)+11760d−540(G−11844).
The factor 54U+10E = 9(6U−2E)+28E; 11760d=28·20·21d. Subtract H6 from the proved full flag law H_hi+H6 ≥408240+540(G−11844)+72B:
    H_hi+40 K_hi ≥408240−P_d+22B.                                  (1)
These P_d are price objectives, not the parallelogram inventories called P1,P2 in other notes.

### Across centers: count only same-ray source-edge pairs on the Fano

A sharper accounting uses base caps 21 (nonnative) and 172 (native). For nonnative w the labels required to pay excess are only the duplicates of a PROJECTIVE ray in the quotient [w]^perp/<[w]>. Each duplicate is a bad edge between two decompositions; its physical Fano label v satisfies [v]∥[w]. Pick all such edges, so the number deleted leaves ≤21. For native w remove one endpoint per bad edge; remainder ≤172 by the parabolic argument. In either case a paid edge from f+k=f'+k'=w can, after ordering, be written f−f'=k'−k=v. Its two 13-source edges are the unordered pairs of PHYSICAL lines {f,f'}, {k,k'}, which are different since otherwise the two decompositions coincide. Write their real signed midpoints y1=(f+f')/2, y2=(k+k')/2. They have cost 33/2 and y1+y2=w; each unoriented midpoint line is determined by the physical 13 source, since the positive product orientation is unique. For fixed v and fixed unordered pair of such edges, the only possible centers up to sign are y1±y2, whose costs add to 66. They cannot both have cost 28. Once w and v are known the rectangle is unique by the physical short-axis theorem 0bdd8a5d9bc194ab87b73acdd18fa404a510a5c0. This is injectivity across ALL centers and both center classes, not a multiplicity estimate for one already-chosen pair.

Each y_i is considered in the original F7 quotient using 2^−1. The midpoint of a 13 edge on v lies in [v]^perp and has nonzero norm 33/2≡6. In our paid list [w] is either 0 or parallel to [v], so from y1+y2=w the two midpoints give the SAME PROJECTIVE point in [v]^perp/<[v]>. For a fixed Fano v its 13 sources split into the usual 28 canonical bins. No one bin has a repeated projective point: the canonical first endpoints of different sources in one bin have positive products 9,10 or 12, by the same-bin lemma in 4171f83a16d33cbc88217824bcfc4d634b3ea0f8 and the no-obstructing-disjoint-Fano result. These products are not ±1 mod 7. Each first endpoint projects to its corresponding midpoint; a repeated norm-6 projective point would have product ±1. This argument applies to every pair in each actual bin, independent of which centers are to be charged.

Let m_i be its 28 bin sizes, C_v=Σ_i binom(m_i,2). For each two different bins i,j the equality-of-projective-ray pairs form a partial matching, hence number ≤min(m_i,m_j). Using min(m_i,m_j)≤1+[(m_i−1)_++(m_j−1)_+]/2 and (m_i−1)_+≤binom(m_i,2), the total charged to this Fano is ≤378+27 C_v/2. Every excess decomposition costs at most 28 in the noncubical direct tariff. We do NOT use the 13 edge matching to say that an edge can participate in only one rectangle globally; the inverse uses a PAIR of physical 13 edges together.

Define
    Z=21(54U+10E)+151(54T+10E0)+20580F−540(G−11844).
Here 20580F=(11760+28·378+18816)d; the last 18816d pays the constant portion of the *direct* product-13 flags below. Replacing the d-additive source caps in (1) by the just-proved exception price gives
    H_hi+40K_hi+378 Σ_v C_v ≥408240−Z+18816d+22B.                  (2)

### Removing the 13, cube and same-bin terms

The full product-13 overlap has NO common cube; its direct per-pair tariff is ≤672 (full 3000-pattern check, 4b20bc3f78c90b011ae49754683bb7012f88e5b0). The number of 13 sources on v is Σ m_i≤28+C_v. The actual cross-Fano nonreuse bound 108 Σ C_v≤H_mid is from 9fcac2c7ba9df4c5c5eb222603f1a17d15f1cbb0. Thus H13≤18816d+672Σ C_v. Every cube that still appears is at a middle product. Within the cube all six faces and four corners produce 24 direct flags of this very pair, each of weight at least three. Such a flag (square,corner,extra neighbor) determines the cube: the external tip and each of the two adjacent square corners are nonadjacent and already share the marked corner, forcing their other common neighbors; these latter two nonadjacent sites already share the external tip, forcing their other common neighbor. Thus the same physical pair/flag cannot be claimed by two cubes. Hence 40K_hi≤(5/9)H_mid. These statements make (1) and (2) respectively imply
    [14/9 + (56/9)·1_(d>0)] H_mid ≥ 408240−P_d−18816d+22B;
    (203/18) H_mid ≥ 408240−Z+22B.
Indeed 203/18=14/9+(672+378)/108. At d=0 there is no 13 or C_v term. No diagonal, binary relation, cube, or auxiliary count other than nonnegative B remains on the right-hand side.

### Exact price and replay

The four exact 144-coordinate signed identities give
    P0 ≤169299314164583190014487363390398162227878320/528336258075699722468727738571245764171;
    P1 ≤4978383204173079089909742485629549393854956/14127762360252037744844087834991230951;
    P2 ≤5421317737103420937582402440064040726602024/14127762360252037744844087834991230951;
    Z  ≤5538515016995045909552938242847708847432568/14127762360252037744844087834991230951.
Each replay checks the permitted signs and all 144 coordinates with rational arithmetic; no numeric LP is required. The first three use their indicated value of d, the fourth is uniform. Ceilings give H_hi+40K_hi≥87802/55858/24505 in the three cases before B, then the advertised H_mid≥56444/4763/1438 (use the uniform fourth certificate for d=2).

Run the stdlib script with eight unmodified files in order. First five are the following public archive paths under research/conway-99/progress, pinned to Git blob IDs inside the verifier:
1. 2026-12-21-rank38-unrestricted-colored-cover/replay.tar.gz
2. 2026-12-21-rank38-six-type-convex/replay.tar.gz
3. 2026-12-21-rank38-final-six-stock-bounds/sixstock-replay.tar.gz
4. 2026-12-21-rank38-colored-neighborhood-fan/replay.tar.gz
5. 2026-12-21-rank38-five-support-54/station-atlas.tar.gz
6. 2026-12-22-last-seven-square43-triangle-bounds-and-A2-five-charts.md
7. 2026-12-22-low-angle-square45-and-opposite-double-stock516.md
8. 2026-12-22-020-at-least5922-and-active121-coordinates.md

The checker reads only the overlapping original-coordinate row excerpts in these four prior fullcone archives, insisting on exact equality on common rows, plus their published 138 free coordinate positions and the stable 21-parameter scalar forms. No older scope-specific inequality is taken from the lower or six-family face: only original nonnegative chart rows or the previously audited final-seven color/cone/fixed rows allowed by the last three pinned numerical certificates are used. The two additional inequalities are E≤U and E0≤T, each the physical at-most-one-positive-edge fact in its own sector. This compact route removes the need to hunt down or regenerate any missing large canonical atlas.

Independent replay against the eight unmodified main-branch sources succeeded for every exact coordinate identity. In the d=2 case the fourth (uniform) bound gives the stated positive direct demand.
