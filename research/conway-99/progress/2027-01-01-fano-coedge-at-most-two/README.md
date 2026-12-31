# At most two Fano axes on any physical edge; at most forty in the graph

Zhang, Yongxian

In any putative SRG(99,14,1,2) of station rank 38, a physical graph edge belongs to **at most two** genuine Fano axes. This is independent of the palette. Consequently, for any selected family of F axes, with b unordered product-two pairs and h unordered product-four pairs (absolute products),
~~~
b+4h ≤ 14F.
~~~
In particular **F≤40** in the whole graph. This is an upper bound, not a claim that forty can be realized.

## The remaining common-edge case

Orient fields through pq positive at p. The three pair contacts of three such fields can only be two or four in absolute value. All-two is excluded by the rooted Fano triangle rule; all-four is excluded by the global four-contact triangle theorem. The case with two fours is excluded by the [edge-disjoint contact squares theorem](../2027-01-01-fano-coedge-square-pair/). This leaves one four: F,G meet on a square containing pq and H meets each only in pq. No other sites of H are in the 24-site F-G chart, so the three signed supports have union of size 36. We exhaust this case using the independently replayable chart, canonicalization, and double-neighbourhood algorithms of that theorem. Here are the case-specific details; the numerical final test in the two-four case is not assumed to apply to this one.

Take the F-G square in the first square position on both F and G, as in the [four-axis common-edge proof](../2027-01-01-fano-coedge-four/). On each of F and G independently try all three choices for H's weak private blind pair. Their traces agree on the shared square. Conversely, on H try the weak blind pairs for F and G, again independently; label the shared, sign-distinguished p and q consistently. In the single 24-site chart one may exchange F and G, the ends of the four-contact, as well as reverse all signs. The equal third-trace copy in the relabeling routine adds neither an actual field nor a constraint. Exactly 318 anchored charts and 2,862 nonempty labelled domains remain. For the twelve sites of H outside the original 24, enumerate all complete graph rows on the first chart, with H's own internal adjacency fixed. The same exact degree/color and common-neighbour conditions as in the two-four case apply. The node budget is now 100,000 per domain; a stopped prefix would be reported and would fail the proof. All 2,862 finish; there are 848,106 labelled complete 36-site matrices.

Canonicalize the entire colored support graph up to vertex-isomorphism, global sign reversal and exchange of F,G; the canonical strings include every field state and every physical edge. This leaves 101,773 representatives. A representative is not assumed to extend to the larger graph.

Let r be the unique cap of pq, and X,Y the twelve non-cap private tips on each side. As in the cited double-neighbourhood construction, X and Y cross-match bijectively, preserving each field's tip incidence with sign reversed. On each side the three private triples now have just **one** pair intersection, of size one, so eight of the twelve tips are named. Add the cap and four previously unnamed tips on each side: 36+1+4+4=45 physical sites. There are six unsupported-by-the-double-star sites per field, three of each sign; altogether eighteen distinct far sites. On each side, the three far sites of sign opposite its root see three nonmate pairs matching exactly the six tips outside the field's triple and its mates. The other three far sites already have their two neighbours on the named triple. Complete all these matchings, unite both sides by **all 4! matchings** of the blank cross tips, and require the exact mod-seven rank bound 38. The Schur/rank check allows singular intermediate matrices; it is the general border algorithm in the preceding proof.

For each of the twelve X tips there must exist an external wing adjacent to r that sees that tip, one of the twelve Y tips, and zero or one of each sign for all three fields. Such a wing cannot see p or q. Its sign-neighbours not among its known terminal tips are on the eighteen far supports. For each wing candidate enumerate those choices, apply common-neighbour/degree bounds, then apply its individual finite border check when the 45-site core has rank 37 or 38. Choices for different ports need not be simultaneous; absence at even one port rules out the core. In natural prefix order, the two single-side filters terminate on 29,359 and 19,140 representatives respectively; 53,274 enter the joint test. There are 2,853,741 compatible blank-tip assignments before the final rank/graph checks. Exactly 5,692 pass both the rank and the necessary graph conditions, and zero supply all twelve ports. All complete candidates fail already at this stage. No full 54-slot or projective-line argument is needed in this case.

## Counting consequences

A four-contact contributes the four actual edges of its square; a two-contact contributes one common physical edge; a one-contact contributes none. On a fixed Fano's 28 edges there is room for at most one other Fano per edge. Thus d₂(f)+4d₄(f)≤28, and summing over the selected axes gives the stated b+4h≤14F. This counts each unordered pair twice in the degree sum, not twice on a single physical edge.

If there were 41 Fanos, select exactly F=41. Let k_x count those through vertex x and a the number of their one-contacts. Each support has 14 sites, hence Σk_x=574. The pair support masses give
~~~
Σ binom(k_x,2) = a+2b+4h = binom(41,2)+b+3h.
~~~
For every nonnegative integer k, binom(k,2)≥5k−15 because (k−5)(k−6)≥0. Therefore the left side is at least 5·574−15·99=1385, and b+3h≥565. But b+4h≤574, so h≤9 and b≥538. The [six-axis station bound](../2027-01-01-fano-six-eleven-447/) applies to every selected family and gives b≤floor(77·41/6)=526, a contradiction. This does not require a separate exclusion of seven co-rooted axes.

## Reproduction

Run `python3 -IBu replay.py` with both cited coedge directories as siblings; alternative arguments are the square-pair directory and then the four-axis directory. Python 3.10+ and a GNU-compatible C++17 compiler suffice. The exact SHA-256 of each reused source is pinned. Every host, row domain and gluing is generated anew; no file containing precomputed candidate boards or prices is used.
