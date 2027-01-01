# One far ordinary pair per Fano axis; the joint lower bound 667

Zhang, Yongxian

In a hypothetical station-rank-38 SRG(99,14,1,2), let D count ordinary 016 axes, F the Fano axes, and Bₙ the unordered light ordinary pairs sharing a square whose two opposed sites are **not** adjacent. The map from these pairs to their companion Fano axes is injective:

    Bₙ ≤ F.

This is a bound on the Fano side, different from the [matching on the ordinary side](../2027-01-01-ordinary-far-matching-662/). Both apply at once. In particular for the unoriented genuine 026 and 018 counts T and N,

    T + 13N ≥ 667,   or ≥ 670 if F ≤ 25,   or ≥ 673 if F ≤ 24.

At 667 there is no genuine 018. The proof makes no palette assumption. It does not exclude a single far pair, a whole remaining entrance or the graph.

## 1. A simultaneous board rather than separate endpoint counts

Use the [whole-palette square theorem](../2026-12-31-ordinary-square-palette/), including its justification of the [opposite nonedge calculation, §3](../2026-12-28-rank38-full-230-123-fano-inventory/). Put d_v=(3I−A)e_v. A far pair has signs x,y chosen so that

    x+y = d_p−d_q−w,       w(p)=1,   w(q)=−1,   p not adjacent to q,

where w is an actual Fano field. The two ordinary fields agree just at p,q, with signs +,− there, and are opposite on their common alternating square, with no other overlaps. The change of sign on y from the square-aligned convention is important. Fix the sign of w; reverse the two fields and exchange p,q if needed. This marked nonedge (p,q) is a ticket. A second distinct pair giving w needs another ticket: the sum determines its two ordinary summands by Sidon. By the same §3 proof, two tickets are disjoint and each positive endpoint is adjacent to the other ticket's negative endpoint.

Use the [Fano geometry](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). Name the two shores of w by the nonzero binary triples, with adjacency between a positive a and negative b precisely when their binary dot product is 1 (write a~b). On the positive shore take the two ticket points as the first two basis vectors and the common kernel of the two negative forms as the third. This is a basis since the two forms restrict to the invertible off-diagonal matrix on the first two vectors. Thus **all** ordered ticket pairs are represented by (1,2) and (2,1) in integer bit notation, not merely all pairs in a selected orbit. No automorphism of the 99-vertex graph is assumed.

The 15 blind sites of w are independent. Each of the remaining 70 exterior sites is bright, with a unique pair of neighbours (a,b) on w, one on each shore. The slot (a,b) has exactly 2−[a~b] copies by the common-neighbour condition. These 14+70 named sites are shared by both tickets.

## 2. All placements of one ticket

For a single ticket let A₀ be the four positive neighbours of q on w and B₀ the four negative neighbours of p. The other positives of w are p,R,r and the other negatives q,S,s. The signs of the labels R,r,S,s are those of **w**, not x.

Here is a small core check used by the proof. On the [ordinary nucleus](../2026-12-28-rank38-fourth-entry-exclusion/nucleus_audit.py), take every square and every nonadjacent opposite-shore pair p,q outside and blind to it. This gives 32 signed placements. On x the values of y are fixed: it agrees on p,q, reverses on the square and is zero elsewhere. Compute w=d_p−d_q−x−y on the sixteen sites. Besides p,q there is precisely one positive R of w (negative on x) and one negative S (positive on x); R~S. Each sees exactly one square vertex, of the opposite x-sign. The remaining eight sites are the four x-tips of p and the four x-tips of q. Two of the latter see R and two of the former see S. All these assertions are checked directly in core(), including the equivalence upon exchanging the two shores. Apply the same facts to y. Its extra contacts are r,s, distinct from R,S by the overlap rule. R,r are nonadjacent to q and S,s to p by independence of the corresponding ordinary shore. Interchange the names x,y to put R before r; try both orders of S,s.

The eight ordinary tips of q (four per field) lie outside w. They occupy exactly the two copies of (R,q), the two of (r,q), and the four singleton slots (a,q) for a in A₀. Indeed none can also see p since it has the same ordinary sign as p. Similarly the eight tips of p occupy (p,S),(p,s) twice each, and (p,b) once for each b in B₀. On x the double slots are (R,q),(p,S); try every choice of two of each set of four singletons, giving the rest to y.

### The square uses four singleton slots

Call its two x-positive sites U and its two x-negative sites V. Among U, one sees R and one sees s. None sees r or S by ordinary shore independence. If both incidences were on the same U site, the other would be blind to w: its four x-neighbours are the two V and two tips at p, and its four y-neighbours are the two V and two tips at q. These already fill its common-neighbour capacities with p and q, forbidding any additional neighbour in B₀ or A₀ respectively. It sees neither p nor q. But the [signed mass identity](../2026-12-23-fano-support-and-016-signed-mass.md) gives zero sum of x on the blind set of w, since x sums to zero on the support of w. A blind positive would require a blind negative, necessarily on V. This is impossible as U is completely joined to V and the blind set is independent. By symmetry the same argument applies on V.

Consequently the four square slots, in order, are

    U: (R,b), (a,s)          V: (c,S), (r,d)
    a,c in A₀; b,d in B₀.

We have a ≠ c. Otherwise the adjacent vertices (a,s),(a,S) share the w-neighbour a. Neither s nor S could then be adjacent to a, by uniqueness of the triangle on each edge to a. But their only common nonneighbour on the positive shore of w is p. Similarly b ≠ d. Further, a~s and c~S: at a, the positive x-neighbour (a,s) already balances the negative q, and there is no other possible negative x-neighbour (the slot (c,S) is elsewhere). Thus a is not adjacent to S, so is adjacent to s since S xor s = q. At c, the negatives q and (c,S) require both S and the unique possible positive tip (c,q). The dual count gives R~b and r~d. All four slots are therefore singletons. The code tries every such choice and checks the signed equations on all fourteen w-sites, leaving 32 layouts per ticket.

### Joining two ordinary nuclei

For x order its positive sites by p, S, the U attached to R, the other U, the two tips in (R,q), then the other two tips at q. Order its negatives by q, R, the V attached to S, the other V, the two tips in (p,S), then the other two at p. Use the analogous order on y, exchanging U and V. From the 32 signed core placements above keep every order of the two singleton tips on each side. Up to swapping the two copies of each double slot this gives 16 distinct adjacency matrices. The double-slot swaps are legitimate *simultaneously*: neither ticket uses any double slot of the other, since the only possible cross slots (p₁,q₂),(p₂,q₁) are singletons. No assumption is made that the remaining graph is symmetric under the swaps.

The 16-by-16 choices for the two nuclei must respect the w edges and the common-neighbour upper bounds with w. The resulting 512 boards per ticket are further reduced to 128 using only degree, common-neighbour and height tests below. No one-ticket impossibility is inferred.

## 3. Finite two-ticket obstruction

Work on 84 named vertices. All edges touching the fourteen w sites are known, as are all pairs inside each individual ordinary support. Merge the prescribed edges; any extra internal edge is impossible by the exact internal valency four. In pre() each support-exterior site with two known neighbours of either sign is already forced to be height two. Such sites are [independent and number eight](../2026-12-20-independent-height-two/). No height exceeds two, and the two sign counts are equal by the eigenvector equation. Also any two vertices have at most 2 minus their known adjacency in known common neighbours. These initial tests leave 416 joint boards from 128². No cross-ticket product test is needed.

For each bright vertex impose the following on the still free edges, maintaining symmetric yes/no assignments.

* It has nine bright neighbours: two other neighbours are on w, and three are blind by the Fano role counts. Equivalently sum its common-neighbour equations with the seven positive sites of w: the right sum is 13 and the negative w-neighbour supplies four.
* Its overlap with the fixed neighbourhood of each w vertex i is exactly 2 minus its adjacency to i. No common blind neighbour can occur.
* At each exterior site of each ordinary axis, the two neighbour counts into its signed shores agree in the range 0 through 2. The ordinary supports are entirely in this board. For every pair of forced height-two sites of that axis forbid their joining edge.
* Whenever a pair's common-neighbour capacity is filled, forbid any new common neighbour. At two known common neighbours forbid adjacency too. Unknown neighbours off the board cannot invalidate these upper tests.

For any count interval, reject a missed interval, freeze the remaining entries to zero at the upper bound, or require them all at the lower bound if every available entry is needed. At a fixed point branch in both ways on one remaining undecided pair within the union of the supports, taking a site with the smallest positive number of such choices. If no such pair remains without contradiction, **the verifier fails**. There is no node cutoff or numerical tolerance.

    python3 -IBu verify.py

The full run visits 992 nodes: 288 binary splits and 704 contradictions from the 416 roots. An alternate highest-index-first search gave 6,682 nodes and 3,549 contradictions; an independent compiled implementation, with a different chart generator and earlier joint propagation, also left zero boards. This excludes two tickets on the same Fano, as claimed.

## 4. Global price

Return to the exact upper and lower accounting of the [ordinary matching calculation](../2027-01-01-ordinary-far-matching-662/#recovering-the-unused-terms-in-the-integer-bound). Use the **unshifted** [K ≥ 1,976,524](../2027-01-01-ordinary-wider-sources-664/), not a bound for K−146D. Writing h for the number of strong Fano pairs, M₃,A₄ for the mixed counts there and Q for unused 121 direction capacity gives, after dropping other nonnegative terms,

    2399(T+13N) ≥ 1976524 + 292(binom(F,2)−h+2F) − 18600F
                    + 964N + 292(M₃+A₄+F−Bₙ) + 9506Q.

This just splits the old 3F−Bₙ into 2F and F−Bₙ. We do not charge the ordinary-side matching slack again. With [h ≤ 13 for F=26](../2027-01-01-fano-four-at-a-point-26-total/), [h ≤ 28 for F=25](../2027-01-01-f25-strong-pairs-28/) and [h ≤ floor(3F/2)](../2027-01-01-fano-strong-degree-three/) below, the minimum base numerators for F≤26,25,24 are respectively 1,599,212, 1,605,548, 1,614,220. The rounded lower bounds are 667,670,673, with residual budgets 921,1782,307. In particular at 667 necessarily F=26, N=Q=0, h≥10 and Bₙ≥23. If F≤25 and the value is 670, necessarily F=25, N≤1, Q=0 and 28−h+M₃+A₄+25−Bₙ≤6 (at most 2 if N=1).

With T=0 the [first-entrance bound](../2026-12-31-fano-two-clique-cap-eight/) gives F≤8 and h=0. At N=61 we need F=8 and M₃+A₄+8−Bₙ≤10, Q=0, by the remaining budget 3,031. These are necessary conditions only.
