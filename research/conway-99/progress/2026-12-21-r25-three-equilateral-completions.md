# At most three mutually non-coeligible equilateral completions of an exchange-25 pair

Zhang, Yongxian

Assume rank 38 and no unit026. Fix two genuine 337s b1,b2 with one positive pair P={p,q}, whose exchange is 25. Among genuine 337s with the same P and exchange 25 from both original fields, at most **three** can be pairwise not jointly eligible. No common extension of any inputs is presumed. In particular a ten-anchor noncoeligibility family has at most three equilateral r25 triangles through any one of its r25 pairs. The theorem does not exclude a single equilateral r25 triangle.

## Literal root geometry and the cocliques

Write C={c1,c2} for the two common neighbors of p,q, and Y for the union of their two 12-site private decks. They are independent pairs P and C by the SRG parameters. Each c∈C is negative for every 337 with P, and has two private mates (one per deck), since a root neighborhood is paired by its triangles. The four private mates are distinct and will be called special. A private nonspecial has three neighbors within Y (one own-deck mate and two cross-deck neighbors), no C neighbor and ten far neighbors. A special has one cross-deck neighbor in Y, one C neighbor and eleven far neighbors; it has no other Y neighbor. Indeed a site in one private deck has exactly two common neighbors with the opposite root, one of these being its C mate exactly in the special case. Each c in C has ten far neighbors, and the two such far neighborhoods are disjoint because c1,c2 already have p,q as common neighbors.

Each old 337 selects eight negatives per private deck and 17 far. Exchange 25 forces the two old private negative sets to intersect in exactly four per deck and its two far negative sets to be disjoint. Thus among Y there are eight common negative sites and sixteen singly negative sites of b1,b2. Let R be the 37 far sites used by neither. Each equilateral third b_j must select the same eight private sites in each deck (the complements of its two earlier disjoint four-site omission sets) and choose 17 sites D_j of R negatively. The ternary companion
```
(d_p+d_q)−b1−b2−b_j−1
```
is charge two, norm 172−2·75=22, hence exactly minus the indicator of a Hoffman 22-coclique I_j=P∪(R\D_j), as also read off from the literal cells in the [ternary companion theorem](2026-12-21-equilateral-337-companions.md).

Two thirds share their private selections and are distance at most 17. If they are not jointly eligible, their exchange integer is 4 or 6 modulo seven by the rank-38 native criterion (products ±1). The only distances in [7,17] are 11 and 13, and 13 gives a unit026 excluded here. Hence the I_j are pairwise at exchange distance 11. Use the rank-free [distance-eleven 22-coclique theorem](2026-12-21-222-fano-slice-and-eleven.md): each exterior point sees equal height one or two to the two exclusive shores, and each point in the intersection has exactly six neighbors of height one (the other eight neighbors have height two, and none lies in the union of the cocliques). Every exterior point of one Hoffman coclique sees four of its points.

## Four-completion contradiction

Suppose there are four such thirds. For a site x outside all I_j let `lambda(x)` count the six unordered pairs of cocliques for which x is exterior height one. In particular this applies to every private site and both C sites. The near-neighbor budget at p and at q gives
```
Σ_(x∈Y) lambda(x) + 2Σ_(c∈C) lambda(c) = 72 .
```
A private x sees one root in P, so its four neighbor sets in I_j\P are triples. Every pair of these triples intersects in one or two vertices, the latter exactly when x has height one. For a site c∈C the four analogous sets are pairs and their pairwise intersection sizes are zero or one, the latter exactly when c has height one.

For a private x write h_x for its number of common-private neighbors in Y, and d_R(x) for the number of its far neighbors in R. A singly negative private site has three negative neighbors in one old 337, seven in the other; a common negative private site has three in each. For singly negative ordinary and special sites the resulting exact d_R values are 3+h_x and 4+h_x, respectively. For common negative ordinary and special sites they are 7+h_x and 8+h_x. To see these, subtract from each total old negative degree the near contact weight (ordinary: 3+h_x; special: 3+h_x including its C contact counted twice), which leaves the number of neighbors in the disjoint old far shores; subtract this from its far degree, 10 or11.

Let s be the number of singly negative specials, and E the number of Y edges between singly and common negative sites. Then E≤16+2s: among the eight common negative private sites there are 4−s specials of Y-degree one and 4+s ordinary sites of Y-degree three. For a singly negative x, distinct contact triples imply 4≤d_R(x)≤6. The four triples have total membership 12 in d_R(x) slots. Their sum of six intersection sizes is at least 12, 9, or 6 as d_R(x)=4,5,6, respectively, by balancing the integral occurrence counts. Thus
```
lambda(x) ≥ 6−3(d_R(x)−4),
Σ_singles lambda(x) ≥ 144−3E−3s ≥ 96−9s .
```
At equality at any singly negative site, all its R neighbors have occurrence two or three among I_1,…,I_4, by equality in the corresponding balanced integer calculation.

We need the exact occurrence counts at C. Put R_i=R∩N(c_i), n_i=|R_i|. Each c_i had four total old negative neighbors in each 337, of which at most two are its private mates. Hence n_i≤6 by removing its at least two old far negatives in each of the two original disjoint far shores. Each completion I_j uses exactly two sites of R_i, so each third selects n_i−2 far negatives adjacent c_i; the four-negative-neighbor rule gives n_i≥4. The sets R_1,R_2 are disjoint. Define l(y)=#{j:y∈I_j} on R. It totals eight over each R_i and 64 on the remainder. Its total squared sum is 188: each I_j uses 20 of R and each pair uses nine common, since the full coclique intersection has 11 sites, two in P. The balanced square lower bounds over these three groups for unordered sizes (4,4),(4,5),(4,6),(5,5),(5,6),(6,6) are respectively 178,182,186,186,190,194. Thus the last two sizes are impossible. For (4,4),(4,5),(4,6),(5,5), the common-neighbor height count at C is at least 8,7,6,6 respectively (a group with 4,5,6 slots and sum8 has at least 4,3,2 pair contacts). In every case Σ_C lambda(c)≥6.

The equation at the roots now forces s=4, E=24 and equality throughout. All eight common private sites are ordinary, have h_x=0 (all three Y neighbors are single), hence d_R(x)=7, and they have lambda(x)=0. All singly negative sites have only l=2 or3 neighbors on R. The group sizes at C are (4,6) or (5,5) with balanced occupancies there: every site has l=1 or2, and exactly four sites altogether have l=1. The remaining 27 remote sites have sum l=64 and square sum 160, so Σ(l−2)(l−3)=2. Hence precisely one remote site has l=1 or4 and all others l=2 or3; there is no l=0 anywhere in R.

A remote l=4 site could meet no singly negative private site, and it could not meet a common private site x either: the four triples there pairwise intersect in exactly one vertex (lambda(x)=0), so a common vertex would require eight other distinct neighbors, impossible at d_R(x)=7. But every remote site has two neighbors in each private deck, a contradiction. Thus the exceptional remote site has l=1.

Every common-private site has seven R neighbors, four contact triples, and six pair intersections in total. With occurrence values in {1,2,3}, its local counts must be (3,3,1): the counts sum to seven, their weighted sum is 12, and the sum of binomial pair multiplicities is six. It therefore demands three l=1 neighbors. The eight sites demand 24 incidences. But the four l=1 sites in R_1∪R_2 have only two private neighbors each, and the one remote l=1 has four, for 12 total. This contradiction rules out four pairwise non-coeligible equilateral completions. Larger families contain four and are also impossible.

The proof treats incidences in the actual graph, not just native residue layouts. Neither any absence beyond 026 nor a negative-triangle restriction is used.