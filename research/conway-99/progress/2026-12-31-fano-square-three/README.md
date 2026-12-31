# A physical alternating square belongs to at most three Fano axes

Zhang, Yongxian

In any SRG(99,14,1,2), **at most three distinct unoriented genuine Fano axes can contain a fixed alternating square**. This is rank-free; genuine 018, 026 and all other marker families may be present. If F counts the axes and m4 their unordered pairs of absolute product four, then m4≤21F. More precisely, writing h_i for the number of physical squares on exactly i axes, 21F=h1+2h2+3h3 and m4=h2+3h3. This does not exclude every triple of axes or an entire rank.

**Normalizations and prior geometry.** A Fano has two independent 7-shores with cross incidence the complement of the order-two projective plane; in binary coordinates this means x·y=1 for nonzero x,y in the two copies of F2^3. The other 15 blind sites K are independent and avoid the two shores. Each of the other 70 sites has one neighbor in either shore and three in K. These facts and the two endpoint cocliques are detailed in the [Fano/Hoffman pair proof](../2026-12-29-hoffman-fano-pair/). The [older square argument](../../unpublished-neighbor-sieve/shared-norm-18/rank36-four-types.md) proves that two distinct axes on a square, oriented alike there, share exactly these four sites and have product four (in particular, no conflict elsewhere). Conversely any absolute-four pair meets in two positive and two negative sites, necessarily the complete square since the two common neighbors of the positives are negatives in both axes. Each Fano contains 21 squares. These observations prove the two stated identities once fourfold occupancy is excluded.

**The four arms.** Suppose that four axes share the fixed square, with center roots x,y positive and u,v negative. Each arm has five other roots per sign, disjoint from all other arms. On each such five-shore two roots touch one specified opposite center, two the other, and one neither; no residual root can touch both, as their two common neighbors are already the two central roots. Call the lone root on each shore private. The two private roots of one arm do not neighbor: in the binary model the private positive is x+y, the private negative u+v, and (x+y)·(u+v)=0. In particular there are eight distinct named private sites.

For each pair of arms, the [rank-free endpoint table and derivation](../2026-12-30-fano-anypair-native/README.md) give two possibilities at product four. Their blind sets meet in zero and no roots are blind for the other arm; or their blind sets meet in five, and **one root per shore** of either is blind to the other. In the latter case it must be the private one: each other root touches the other arm's central square or belongs to that square. Join the pair in a four-label graph in the five case. Its adjacency is b. For the eight private sites this gives their status relative to every arm, independently of unknown adjacencies elsewhere.

A site outside the square touches at most one of its positives and one of its negatives. Exactly four sites touch one of each, the four distinct triangle caps. At each center two neighbors are central, two are caps, eight are residual roots of the arms, and exactly two other sites touch only that center. This leaves 43 non-root sites touching no center: 99−4−40−4−8=43. Every blind set is contained in these 43 sites and the eight private sites. Its part in the 43 has size 15−2deg(i). Two such parts meet in 5b_ij−2c_ij where c_ij counts common neighbors of labels i,j in b. All these sizes are nonnegative; the sum of the four sizes minus the sum of their six pair intersections is at most 43. Up to label permutation they leave just **a triangle and isolate, two disjoint edges, or a complete graph**. The checker derives this from all 64 possibilities.

**All single-station columns, including the eight private bits.** Use 24 actual sets Q: the four singleton centers, the eight five-root signed arms, the four blind sets, and the eight singleton private sites. Write w for the membership row of a physical site and v for its numbers of neighbors in those sets. The sets may overlap: their individual incidence vectors, not a fictitious partition, are used in the moments.

First give the site its coarse class: center; named-arm/sign root touching a specified center (two sites) or the private root (one); single exterior contact at a specified center (two); named cap (one); or one of the 43 remaining sites. Only the last case has free bright/blind choice for each of four arms. A non-root touching the square is bright with respect to every arm; a non-private root is bright for the other arms. In each whole Fano shore the neighbor count is 0/4 for a same/opposite root, 1 for a bright, 0 for a blind. Subtract the contacts at the central roots of that sign to obtain the count in the signed five-set. The blind-neighbor count is three for a bright, zero for a root or blind. This fixes the first 16 entries of v. Exactly one coarse class identifies each named private singleton, so its membership in w is known as well.

Choose any 0/1 incidence into the eight private singletons. A central root sees none of them; a private root sees neither itself nor its same-arm opposite private root. For every one of the first 16 sets, the selected private neighbors that belong to it cannot exceed the already fixed total v. These are the only filters on the private bits. They deliberately allow extra algebraic columns. No completeness assumption about realizability or graph automorphisms of a named configuration is made.

**Exact test.** For nonnegative column populations use the total 99 and all specified class and set sizes. Symmetry gives sum(v_i w_j−v_j w_i)=0. The graph identity A²+A−12I=2J gives, for all i,j,
~~~
sum(v_i v_j + v_i w_j − 12w_i w_j) = 2 |Q_i| |Q_j|.
~~~
Signed integer row combinations in prices.json yield a nonpositive coefficient on every generated column but a strictly positive right side:

| pair graph | columns | nonzero multipliers | right side |
|---|---:|---:|---:|
| triangle and isolate |621|103|8920|
| two edges |689|111|182|
| complete |236|73|8616|

This proves the exclusion even with real nonnegative populations in these necessary models. Run `python3 -IBu verify.py` with standard Python; it regenerates the graph types, physical columns and all 637 rows per type before testing the exact certificates. No LP solver or downloaded files are required.
