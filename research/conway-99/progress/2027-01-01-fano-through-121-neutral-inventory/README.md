# Centered 121 directions on Fano edges force three neutral inventories

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2), take a Fano axis f and a genuine centered 121 direction z on an edge of its support. **The absolute ordinary inner product is 1, 2 or 3**, at every rank. At station rank 38 write F for the number of Fano axes, Q for the unused 121 direction capacity in the [ordinary matching inequality](../2027-01-01-ordinary-far-matching-662/), and L₂₀,L₂₂,L₂₄ for the genuine unoriented neutral counts of squared norms 20,22,24. Define

    U = L₂₄ − b₄ − binom(F,2) + h − M₃ − 2H,

where b₄ counts ordinary 016 pairs at absolute product four, h strong Fano pairs, M₃ mixed Fano/ordinary pairs at absolute product three and H edges carrying two centered 121 directions. Then

    28F − 2Q ≤ 12 L₂₀ + 4 L₂₂ + 6 U.

This holds on every palette. In particular, with T,N counting unoriented genuine 026,018 axes:

| condition | necessary lower bound on 3 L₂₀ + L₂₂ |
|---|---:|
| T+13N=663 | 170 |
| F≤25 and T+13N=665 | 171 |
| T=0 and N=61 | 17 |

No endpoint is asserted attainable. In U we have deliberately **not** subtracted the Fano/018 payments A₄. They may be bounded below in parallel, not added to this new count.

## The wing majority determines the sign

Use d_x=(3I−A)e_x. Orient f to be +1 at p, −1 at q on the specified edge. Put a=(d_p−d_q)/2. The two genuine reflected markings are (d_p+d_q)/2 ± z. Use the [121 reflection geometry](../2026-12-20-cost21-six-exceptional-dark-witnesses.md) and [wing signs](../2026-12-24-121-triangle-dark-nine/). The centered vector z vanishes at p,q and their common neighbor; it is ±1/2 on the two twelve-point exclusive wings and ±1 on the six dark points, zero elsewhere. Every wing site sees exactly one dark, of opposite sign to its centered sign. Along a matched edge between wings the centered signs are opposite: equal signs would make adjacent negatives in one of the reflected markings.

On the Fano core let X,Y be its three exclusive neighbors of p,q respectively. Points of X have f-sign − and those of Y sign +. The two triples are matched across: any point of X has exactly two common neighbors with q on the [Fano core](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), one of them p, and similarly in reverse. The remaining six Fano points, three of each sign, form a six-cycle. Each remaining positive sees two X points (the two common neighbors with p) and two remaining negatives, and conversely for the Y side.

Choose the sign of z for majority agreement on X. The number of agreeing matched pairs is two or three; their total contribution to f·z is respectively 1 or 3, after the disagreeing pair if any. Every common Fano/dark point must be one of the remaining six. A common positive sees two X sites, both opposite in centered sign to it, so they must be the majority in X. Its own centered sign is therefore positive. The same argument holds for common negatives and Y. There is at most one of each: two two-subsets of a three-set meet, and no wing point sees two darks. Thus

    j=f·z = 1+r or 3+r,    r=number of common dark points, 0≤r≤2.

The sign of this inner product is now forced, not a choice made separately at a dark point.

## The actual transferred field

Let V=f−a−z. It is an integral neutral −4 field: a+z is one reflected marking minus d_q. Since a²=14, z²=12, a·z=0 and f·a=7,

    V²=26−2j,    f·V=7−j,    V(p)=−1,    V(q)=+1.

All five possible costs are at most 24, hence V is signed-unit: a double would shift by its signed station column to charge ±1 with cost at most 24+23−28=19, below 21. Also f−V has exactly two doubles at p,q. Indeed on either wing a and z have magnitude one half, and at all further sites a vanishes. Now j=5 would give an ordinary 016 at product two with f, contradicting the [unit difference theorem](../2026-12-27-allrank-mixed-angle2/). Likewise j=4 would give a genuine 018 at product three with f, contradicting the [Fano/018 unit difference theorem](../2026-12-29-fano-018-angle3-forces-unit026/). Thus only 1,2,3 remain.

Fix an orientation of a target V. Every contributing Fano line has a unique orientation f with f·V=7−j; the sign of V can be changed together with f,z and the ordering of p,q. The two doubles of f−V identify this ordered edge and then z is recovered. **No Fano axis contributes twice at the same unoriented V.**

## Multiplicities on a fixed V

Write n=V²/2. Let e count the edges on either shore; the two counts are equal since each support point has opposite degree four plus its own-shore degree. Write W for the sum of the two within-shore wedge counts, and k for the common number of neighbors in either shore at a zero. Counting edges and common neighbors of pairs on one shore gives

    Σ k=10n−4e,         Σ binom(k,2)=n(n−7)−9e−W,
    0≤Σ (k−1)(k−2)/2=n²−19n+99−5e−W,

with all sums over zeros. In the second identity subtract from 2 binom(n,2)−e the wedges on that shore and the common-neighbor contributions of the opposite shore, namely 6n+8e plus its own wedge count. Hence e≤1,2,3 for n=10,11,12 respectively.

In the two-agreement case the minority point x in X has f(x)=−1, a(x)=−1/2, z(x)=+1/2. Thus px is an actual edge on the **negative** shore of V lying in f. The analogous edge on Y lies on the positive shore. Each physical edge is in [at most two Fano axes](../2027-01-01-fano-coedge-at-most-two/). Charging only the negative shore therefore gives at most 2e preimages of this kind. Both j=1 and j=2 require this case, giving caps 6 and 4.

For n=10 let b be the number of these minority preimages and c the number with three agreeing pairs. Here b≤2e≤2. In the latter case j=3 forces r=0; on the six remaining Fano points V equals f. These six cross-edges of V and the distinct edge pq are all in f. In the former case r=2: at least two of the six cycle edges remain after deleting the two dark sites. These, pq, and the edge between the two minority wing sites are four distinct cross-edges of V in f. Thus

    7c+4b ≤ 2(40+2e) ≤ 84,     b+c≤12.

This proves all three asserted multiplicities.

## Why V of cost 24 uses only U

Use the [four separate 024 sources](../2026-12-31-global-024-four-banks/) and [separate double-edge companions](../2026-12-31-double-121-hoffman-separation-346/). The difference of two Hoffman sets has independent shores; so do the [two double-edge companions](../2026-12-21-orth121-independent024-price-one/). Neither can be V since the minority edge px is present.

Each remaining old source is a sum of two signed axes, each Fano or ordinary 016: a 4-contact ordinary difference, a 2-contact Fano difference or a mixed 3-contact difference. If f is itself one of the Fano parents, its absolute product with that output is 12 or 11, not 6. Otherwise both summands have absolute product at most four with f, using the Fano angle list and [mixed angle list](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md) with [angle six excluded](../2026-12-24-fano-mixed-class-excluded/). Their products with f sum to six, so each is at least two. At such an acute product neither summand has any opposite overlap with f: for Fanos use [the physical support table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md); for ordinary axes use the cited product-two unit difference, or the same cost-at-most-24 argument for larger products. Their sum cannot disagree with f at p,q. This proves the separation.

## Summation and endpoints

Count an incidence once per (Fano axis, support edge, projective centered direction). Every Fano contributes 28 edges. Each edge without a direction costs at least one unit of Q and can occur on at most two Fanos. Therefore the number of incidences is at least 28F−2Q, proving the inequality by the three multiplicity bounds.

In the [matching price](../2027-01-01-ordinary-matching-price-663/) one can retain U **in place of** A₄: the step using L₂₄ is simply the substitution L₂₄=b₄+binom(F,2)−h+M₃+2H+U before dropping surplus. At 663 we have F=26 and a slack of 2366; at 665 with F≤25 we have F=25 and a slack of 1120. At T=0 and N=61 use instead the [unadjusted K bound](../2027-01-01-ordinary-wider-sources-664/) with the [exact recovered terms](../2027-01-01-ordinary-far-matching-662/), F=8, h=0 and slack 7703. Each slack is below the cost 9506 of a missing direction, so Q=0. Dividing by 292 gives upper bounds 8,3,26 for U respectively. Substituting yields the table.

Run `python3 -IB verify.py` for the elementary core, wing, multiplicity and endpoint arithmetic. An alternate check, `python3 -IB direct.py`, enumerates centered sign assignments on all 28 rooted core edges with the dark entries scaled by two, including all possible restricted patterns at angles one through three. It obtains (j, internal negative edges, cross edges) inside the Fano core equal to (1,1,12), (2,1,10), (3,0,7) or (3,1,8); the weaker elementary counts in the proof suffice. The input theorems are cited above. No graph search or existence inference is made.

