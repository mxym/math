# Fivefold ordinary squares are edge-disjoint

Zhang, Yongxian.

Assume station rank 38 and **no ordinary light pair**: two ordinary 016 axes sharing an actual alternating square cannot have absolute product two. No marked field is required to be absent. Then distinct squares on five ordinary axes **never share a physical edge**, even when their five axes are disjoint. On any given ordinary axis there are at most **six** fivefold squares and at most **66** ordinary axes of absolute product four.

Use the [rank-38 same-shore rule and signed C8 core](../2026-12-28-rank38-ordinary-016-cap142/README.md): after orienting any two ordinary axes, two common positive sites force both of their actual common neighbors to be negative in both. Apply the same fact with signs reversed as necessary. The [four-contact theorem](../2026-12-28-all-rank-016-four-contacts-must-be-a-square/) and [fivefold theorem](../2026-12-31-ordinary-fivefold-square-all-dark/) give the following facts. A heavy pair (absolute product four) intersects on exactly one alternating square, with all its four products of the same sign. No square has more than five occupants; orient those five alike on it. Distinct occupants then agree only on the square, are disjoint off it, and exhaust the singly attached wings of the square. The target space for neutral integer fields modulo seven is nondegenerate of dimension six and square determinant. All vector signs in what follows are physical field orientations, not arbitrary new choices of residue coordinates.

**Cross terms on a common edge.** Suppose two different fivefold squares S,R contain the same edge pq. Orient every occupant positively at p and negatively at q. Given one occupant from each side, if they are different and heavy their product is +4, and their unique square must contain p,q. Otherwise their only agreements are p,q: a third agreement provides two on one shore and hence a common square, which must be heavy by the no-light hypothesis. Each of the two opposed sign classes likewise has size at most one, as two such agreements after reversing one axis would force a square of opposition. Thus each nonheavy cross product is **0,1, or 2**. In particular this argument is not valid with only a bound on the number of light pairs. Two distinct squares cannot share two occupants, since these occupants already determine their unique heavy square.

At p let a be its other S-neighbor and b its other R-neighbor; a,b are distinct. Indeed the nonedge qa already has p and S's opposite corner as its only common neighbors. The 14 neighbors of p are paired into seven mate edges. For S, its five occupants each contain q,a as negative tips and exactly two further negative tips. Their ten further tips are pairwise disjoint and are all the neighbors of p except q,a and the two mates of q,a. The R statement replaces a by b.

*One common axis f.* Its four neighbors at p are all distinct and independent, and include q,a,b. In particular the mates of q,a,b are distinct and outside f. Each side's four remaining axes use eight of the ten p-neighbors outside f, omitting exactly the mate of q and respectively the mate of a or b. The pools overlap in exactly **seven** tips. Every shared tip x belongs to a unique pair of these four-by-four axes: they share the negatives q,x, so the same-shore rule and no-light force a heavy (positive) square. Conversely every cross-heavy pair contributes precisely its second negative tip at p. No cross pair can contribute twice, since its unique square has degree two at p. The cross matrix consequently has seven entries +4, with row and column degrees (2,2,2,1); all remaining entries are 0,1,2.

*Disjoint axis sets.* If a were a permitted extra R-tip, one R-axis would contain both q,a. Against any of S's five occupants it would have to contain the full S, exhausting or exceeding the cap: a sixth distinct occupant is not possible. Hence a is excluded from the R-tip pool. It is neither q, the mate of q, nor b, so a,b must be mates. The two extra pools now coincide (the same ten tips). Each of the ten gives exactly one +4 cross entry as before, and each row and column contains two. This is a five-by-five matrix; no assumption is made about how the two squares meet at the other endpoint.

**The finite test, with signs retained.** The five axes of S have Gram G=5I+4J modulo seven, determinant a square and inverse 3I+4J. The perpendicular line has a basis of norm one. An R-axis is determined in the residue space by its five products v with S and a scalar z in F7. It must satisfy
~~~
3 v·v + 4 (Σv)² + z² = 2 mod 7.
~~~
Two R-axes must satisfy 3 v·w+4(Σv)(Σw)+zt=4 mod 7. In the common-axis case v begins with the fixed +4 product with f; its other four coordinates contain one or two fours, all others in {0,1,2}. Select four compatible different columns and require the seven marks and row degrees above. Exhaustive counts: 138 lifted columns, 1,194 compatible pairs passing the row caps, 356 triples, eight four-column sets before testing the total/row minima, **zero** after them. In the disjoint case each of the five-coordinate columns contains exactly two fours, with the same alphabet elsewhere. The counts at depths 0 to 5 are **1, 270, 5,445, 8,720, 860, 0**. Equal lifted columns cannot occur because their mutual product would be their norm 2, not 4 modulo seven. As a domain check, allowing −2 in the four-by-four case gives 266 columns and **eight** final necessary tests passing; those are not examples of actual graphs.

**Incidences.** The twenty alternating squares on a single ordinary axis are obtained from its fixed 8-by-8 support graph. Among them the numbers of edge-disjoint subfamilies by size 0,...,6 are
~~~
1, 20, 126, 288, 227, 72, 14.
~~~
Larger sizes never occur. Thus at most six squares on any given axis are fivefold. Each other square contributes at most three further occupants; a fivefold contributes four. Every heavy neighbor occurs exactly once, so its heavy degree is at most 3·20+6=66.

Let D be the number of ordinary axes, b4 their unordered absolute-four pairs, n5 the number of physical fivefold squares, L the number of physical edges used by ordinary axes. Since every fivefold uses four distinct active edges, **4n5≤L**. Counting at each ordinary axis and summing gives
~~~
2b4 ≤ 60D+5n5,     b4≤33D,     8b4 ≤ 240D+5L.
~~~
The upper bound [n5≤L20](../2027-01-01-ordinary-fivefold-owner-unique/README.md) can still be applied independently; these are upper limits on the same n5, not separate payments. At a real station x with k active incident edges and m through axes, at most floor(k/2) fivefold squares meet x. Each axis has five squares containing x. Put P=Σ_{S contains x} binom(n_S,2) with n_S actual square occupancy. As every occupied pair on a square is heavy here,
~~~
2P ≤ 15m + 5 n5(x) ≤ 15m + 5 floor(k/2).
~~~
All prices in this paragraph retain the no-light hypothesis.

Run `python3 -IB verify.py` (Python standard library, no external input). This proof is finite modulo seven; it does not assert that the corresponding unrestricted real-rank statements follow without the station-rank hypothesis.
