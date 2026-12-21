# An exchange-25 pair has at most three equilateral completions

Zhang, Yongxian

In any candidate SRG(99,14,1,2), fix genuine 337s b1,b2 on one positive pair P={p,q}, whose exchange is 25. At most **three** other genuine 337s on P have exchange 25 from both. This is unconditional, with no rank, marking absence, or common-extension hypothesis. It does not exclude an individual equilateral r25 triangle.

## Literal root geometry and the cocliques

The positive pair P of a genuine 337 is nonadjacent: if adjacent, b−d_p−d_q would have charge one and norm21, with p,q adjacent negatives, impossible in the genuine 121 shell. Write C={c1,c2} for the two common neighbors of p,q, and Y for the union of their two 12-site private decks. C is independent because its vertices already have p,q as common neighbors. For any given original exchange-25 pair, write a_i≤2 for the two old common-root negative counts. Each old field selects 10−a_i negatives per private deck. Pair overlap is at least 8−a1−a2 per deck and at least a1+a2−2 on C, so 35−r≥14−(a1+a2). At r25 both a_i equal two. Every equilateral completion likewise has both C sites negative. No global absence of 026 is needed. Each c∈C has two private mates (one per deck), since a root neighborhood is paired by its triangles. The four private mates are distinct and will be called special. A private nonspecial has three neighbors within Y (one own-deck mate and two cross-deck neighbors), no C neighbor and ten far neighbors. A special has one cross-deck neighbor in Y, one C neighbor and eleven far neighbors; it has no other Y neighbor. Indeed a site in one private deck has exactly two common neighbors with the opposite root, one of these being its C mate exactly in the special case. Each c in C has ten far neighbors, and the two such far neighborhoods are disjoint because c1,c2 already have p,q as common neighbors.

Each old 337 selects eight negatives per private deck and 17 far. Exchange 25 forces the two old private negative sets to intersect in exactly four per deck and its two far negative sets to be disjoint. Thus among Y there are eight common negative sites and sixteen singly negative sites of b1,b2. Let R be the 37 far sites used by neither. Each equilateral third b_j must select the same eight private sites in each deck (the complements of its two earlier disjoint four-site omission sets) and choose 17 sites D_j of R negatively. The ternary companion
```
(d_p+d_q)−b1−b2−b_j−1
```
is charge two, norm 172−2·75=22, hence exactly minus the indicator of a Hoffman 22-coclique I_j=P∪(R\D_j), as also read off from the literal cells in the [ternary companion theorem](2026-12-21-equilateral-337-companions.md).

Two thirds have the same private selections, and their mutual exchange, all on the far sites, equals the associated Hoffman coclique exchange. The general coclique [gap is seven or at least eleven](2026-12-21-337-fano-switch-fibres.md#global-coclique-consequences). Exchange seven cannot occur for these 337s: both p,q have height zero to any far-only difference, while the physical Fano same-pair midpoint requires both at height one. Thus all completion exchanges are at least eleven.

## Suppose there are four completions

Write r_jk for their six mutual exchanges and L=Σ(r_jk−11)≥0. Write l(y) for the number of their four cocliques containing y∈R. Its total is 80 and its squared sum is 188−2L: each pair's far intersection has size 20−r_jk. The unconstrained balanced square minimum for 80 memberships in 37 slots is178, so L≤5. In particular at least one distance is eleven. For a given site in any of the following counts, integer occurrence sums are balanced by putting in any two coordinates values differing by at most one, which minimizes the squared sum.

For private x let d_R(x) be its number of neighbors in R, h_x its number of neighbors among the eight common-private sites, and S_x the sum of the six pairwise intersection sizes of its four far coclique neighbor sets (each a triple). For c∈C let its analogous four sets be the far neighbor pairs; let C0 be the sum of their pairwise intersection counts over both c. These neighbor set sizes follow from the Hoffman exterior four-contact property.

The counts d_R are 3+h_x for ordinary singles, 4+h_x for special singles, 7+h_x for ordinary commons, and 8+h_x for special commons. Indeed singly negative private x has 3+7=10 old negative incidences, common-negative x has 3+3=6, and in each case the near contact weight is 3+h_x (at a special, its C mate counts twice). The remaining incidences are disjoint far-shore contacts, subtracted from the far degree 10 or11. If s of the four specials are single, the number E of singly-to-common edges within Y is at most 16+2s, charging each common ordinary degree three and each common special degree one.

At least one pair of completions has exchange eleven; the exterior height-one-or-two result for 22-cocliques at that distance ([distance-eleven theorem](2026-12-21-222-fano-slice-and-eleven.md)) ensures that private x has at least two distinct neighbor triples and hence d_R(x)≥4. At a singly negative site d_R is 4,5 or6; its four triples have 12 memberships, so S_x is at least 12,9 or6 respectively. Thus
```
Σ_singles S_x ≥ 240−3E−3s.
```
At the eight common-private sites the total residual degree is 76+s−E: a common contributes baseline seven, one extra for each of the 4−s special commons, and two per edge among common privates. Balancing 12 memberships in 7..10 slots gives intersection sum at least 12−d_R, hence
```
Σ_common S_x ≥ 20−s+E.
```

Let R_i=R∩N(c_i), n_i=|R_i|. These are disjoint. Each c_i has four negatives in any 337 on P, so at least two of these are far, and each completion coclique uses precisely two sites of R_i. It follows that 4≤n_i≤6. More exactly n_i is 2 plus the total number of old negatives (multiplicities in b1,b2) on the two private mates of c_i: subtract from its ten far sites the two original disjoint far negative quotas, each four minus the selected mates. Therefore
```
n1+n2 = 12−s.
```
There are eight memberships over each R_i and 64 on the remainder of R. For unordered sizes (4,4),(4,5),(4,6),(5,5),(5,6),(6,6), balanced squared minima over the three groups are 178,182,186,186,190,194 respectively. The last two sizes cannot occur, and C0 is at least 6 (a group with 4,5,6 slots and sum8 has at least 4,3,2 pair-contact counts).

At each root p, and for any pair of I_j,I_k, the sum of exterior heights over N(p) is 2r_jk: each exclusive far site has two common neighbors with p. The sum over N(p) of a coclique's far contact counts is 12·3+2·2=40, so the pair's intersection count summed on N(p) equals 40−2r_jk. Adding both roots and six pairs gives
```
216−4L = Σ_(x∈Y) S_x + 2C0 ≥ 260−2E−4s+2C0 ≥196+2C0.
```
If L≥2, the group-square table allows only (4,4),(4,5), so C0≥7 gives 210 on the right but at most 208 on the left. Thus L=0 or1.

**Case L=0.** All coclique pairs have distance eleven. For each private x their four triples have pair intersections one or two; the count of pairs with exterior height one is S_x−6. At each root p or q, every pair of distance-eleven cocliques has exactly six of its neighbors at height one ([distance-eleven theorem](2026-12-21-222-fano-slice-and-eleven.md)), giving total 72 over both roots and six pairs. Singly negative privates alone require at least 144−3E−3s≥96−9s of this budget, and C requires 2C0 since its contact sets are pairs. If s≤3 this is at least 69+12=81. If s=4, then n1=n2=4, so C0≥8 and the total is at least 60+16=76. Both exceed 72.

**Case L=1.** There is one distance-twelve coclique pair and the other five have distance eleven. If s≤3 the fuller lower bound 260−2E−4s+2C0≥228−8s+2C0 is at least216, exceeding the now required 212. Hence s=4, n1=n2=4, C0≥8 and E≤24, so the displayed bound is tight and E=24. All eight common-private vertices are ordinary and have no common-private neighbor: all their three Y-neighbors were used in the 24 single-to-common incidences. They each have d_R=7 and, by equality in the common-site lower bound, total contact intersection S_x=5. The five good distance-eleven pairs each have at least one common far neighbor at such x, so the exceptional distance-twelve pair has zero in its intersection of far neighbor triples at x. Thus each of these eight private vertices has exterior height three for the distance-twelve pair.

For two Hoffman 22-cocliques at distance r, the basic exterior [height moments](2026-12-21-337-fano-switch-fibres.md#global-coclique-consequences) give Σ(h−1)(h−2)=2(r−7)(r−11) over all exterior vertices. At r=12 it is 10. Every height-three vertex contributes two, all other contributions are nonnegative, and there can be at most five height-three vertices. Our eight yield a contradiction. This completes the unconditional cap three.

## If there are three completions, at least two of their distances are eleven

For three completions let L=Σ(r_jk−11), and l(y) be the occurrence count in the three cocliques at y∈R. Then Σl=60, Σl²=114−2L. As l∈{0,1,2,3}, evaluating Σ(l−1)(l−2) gives
```
   #{l=0} + #{l=3} = 4−L.
```
There must be a site with l=3. Otherwise every private x has nine total far memberships in its three coclique contact triples, each site counted at most twice; thus d_R(x)≥5 for all private sites. At singly negative ordinary sites this requires at least two common-private neighbors, and at singly negative specials at least one. With s≤4 specials single, the required single-to-common edges are ≥2(16−s)+s≥28, against E≤24.

A site z with l=3 is in every coclique, so all its R-neighbors have l=0. There are at least two such neighbors. For z C-remote the four private-root contacts contribute at least four old negative incidences, and the two old zero rows require six negative neighbors each. Thus at most eight of its ten far neighbors are in the two disjoint original negative far shores. For z C-near there are two private contacts and one C contact counted twice, still totaling at least four old negative incidences, and it has eleven far neighbors, at least three of them in R. Consequently n0+n3≥3 and L≤1. This proves that at least two of the three completion pairs have distance eleven, and any exceptional pair has distance twelve. Such a distance-eleven pair of the genuine Hoffman cocliques produces genuine 333 and 133 fields by the [distance-eleven transfer](2026-12-21-222-fano-slice-and-eleven.md). In particular, absence of either 333 or 133 limits the original pair to at most two equilateral completions. No such completions are asserted to exist.
