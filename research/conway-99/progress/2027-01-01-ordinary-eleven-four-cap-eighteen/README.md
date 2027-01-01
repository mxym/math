# Eleven active tips with four mate pairs support at most eighteen ordinary lines

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), let the ordinary 016 lines through a vertex use eleven active tips. If their induced mate matching has four edges, then there are **at most 18 lines**. For 17 and 18 lines the number of distinct full pairs is at least 29 and 31, respectively. Together with the independent [five-mate-pair theorem](../2027-01-01-ordinary-eleven-five-cap-seventeen/README.md), every eleven-tip star has at most 18 ordinary lines. This covers every palette; it does not exclude 18 in the four-mate-pair case.

It suffices to exclude exactly 19 blocks: from any larger family retain a line covering each one of the eleven tips (at most eleven choices), then add lines to make 19. Its active set and mate matching do not change. In the neighborhood of a physical point the fourteen tips are in seven mate pairs. Thus an eleven-subset has either four or five complete pairs.

## Geometric data

Use the [ordinary full-pair theorem](../2027-01-01-ordinary-star-full-edge-23/README.md) and the [same-shore theorem](../2026-12-28-rank38-ordinary-016-cap142/README.md). Each through-line gives a four-subset of mutually nonmate negative tips. Of its six pairs five are full and one is private. No private pair is used by another block; no triple repeats. The full graph has s edges, of respective loads n and total load 5m. Its pair slots and the 2m extra positive slots are all distinct. There are 51 possible active nonmate pairs. At least s+2m−51 extra slots therefore have their receiver among the three unused tips. At a tip let e=1 if its mate is active, else 0. If it appears b times as a private endpoint it can supply at most min(b,2+e) such slots: each is a distinct receiver, and the inactive mate (if present) is not available. Hence s−Σ min(b,2+e) ≤ 51−2m. There are three unmatched and eight paired active tips. Loads are at most four: the 2n other corners are distinct and avoid both endpoints and their active mates. In particular an edge of load four has at least one unmatched end.

At each tip let a be its line count, b its private count, g its number of gaps (nonmate pairs neither full nor private), c its full degree, and h_n the count of full neighbors at load n. We have c+b+g=10−e, b≤a, Σh_n=c, 3a=b+Σn h_n. In the link at that tip there are a triples, one per block. Of them b have one private partner and two full partners, the others three full partners. No pair is used twice. The partners lie in at most six mate groups. With L(v)=binom(v,2)−max(0,v−6), this gives 3a≤L(c+b), 3a−2b≤L(c). Each nonempty through block has at least two full partners, so c≥2.

## Exact entrance price, including 17 and 18

For a neighbor at load n write x for the number of its occurrences in a block whose fixed tip is private. This uses x full partners and x private partners in the two other positions; the other n−x occurrences use two full partners each. Necessarily

    max(0,2n+1−c,n−(a−b)) ≤ x ≤ min(n,b),     Σ x=2b.

If that full neighbor's mate also belongs to the c neighbors, the bound 2n+1−c increases by one. At least 2 max(0,c−6) full neighbors are in this position. The generator charges the smallest eligible increases; it need not postulate which partners actually are mates.

There are further graphical conditions on the complete list (n_i,x_i) around this one tip. On its c full partners, the b private-marked link triples supply a simple graph, degrees x_i. The other triples give edge-disjoint triangles with degrees 2(n_i−x_i). Their disjoint union is simple of degrees 2n_i−x_i. All link triples together give a simple graph on c+b partners with degrees 2n_i at each full one and 2 at each private one. The code tests all four degree sequences by the elementary Erdős–Gallai inequalities. It enumerates every multiset of x within each equal-load class; no global identification is presumed.

Group tips by t=(e,c,indicator(a=b)). A tip column contributes its counts for each socket (t,n,x), and a residual count a−b. A full edge between types t,u at load n uses sockets (t,n,x),(u,n,y) and r=n−x−y residuals at each end. Here x,y count private uses at the two ends, r the uses with both nonprivate. At one fixed tip every nonprivate block has just one other nonprivate tip, so the residual sockets balance exactly. Edges between two unmatched tips total at most 3. The remaining total rows are eleven tips, Σe=8, Σa=4m, Σb=2m, and the receiver inequality above.

The checker takes integer weights Y (zero on missing rows). If K is the multiplier for s, every tip/edge column contributes at least v_t/v_e respectively to K·edge-count minus its weighted rows. Since the only nonequality weights are nonpositive on the two upper bounds, the actual weighted sum is at least the displayed L0, obtained by substituting their upper bounds. Thus K s ≥ L0+11v_t+s v_e:

| m | K | L0 | v_t | v_e | forced s |
|---|---:|---:|---:|---:|---:|
|17|1000|28982|−5|−3|≥29|
|18|10000|300814|−5|−2|≥31|
|19|1000|31250|−7|−4|≥32|

Every weight is evaluated on all 1213 tip and 1262 edge columns with ordinary integers. At m=19 the private slots also imply s≤51−19=32. Consequently g=0 at every tip.

## Integral terminal at 19 lines

Enumerate all four nonnegative load counts H with ΣH_n=32, ΣnH_n=95. Writing P=Σbinom(n,2)H_n, convexity gives P≥94 and binom(n,2)≤2(n−1) gives P≤126; all 107 spectra between these limits are checked. Types now inherit their global load bounds. In particular h_4≤3 at a paired tip. The three unmatched tips together receive between H_4 and H_4+3 incidences of load four, because every such edge uses at least one unmatched and only three pairs have both ends unmatched. Enumerate the unordered three and eight types separately, matching all totals. A tip of (c,a,b)=(4,6,6) is rigid: its four full neighbors form a four-clique and the six pairs occur once each. Each of the four neighbors serves nonprivately in three blocks on the edge to that rigid tip, so needs at least seven full neighbors (the rigid tip plus six distinct other full corners). With l rigid tips at most 19−6l+binom(l,2) blocks avoid all of them: each pair of rigid tips meets at most once and then on the private pair. At any nonrigid tip of degree below 7, every nonprivate incidence must be in the blocks avoiding all rigid tips. The maximum and the sum of these incidences cannot exceed the number of such blocks and twice this number.

Color every pair mate, private, or full of a specified load. Both endpoints must permit the color. At each end use all prescribed row counts and all Hall subset tests on the remaining colors. A private edge needs two possible common full neighbors joined by a full edge. A full edge of load n needs 2n distinct other corners, at least n of them common full neighbors. The possible private-to-one-end corners must cover the two necessary x,y minima. The two copies of these tests are deliberately conservative; an orientation or a mate need not have been realized.

For each possible full-neighbor set S at t, there must be at least 2a−b possible full pairs in S and at least a−b possible nonfull pairs, by the two types of link triples. At equality those incident pair statuses are forced. Rigid tips use different private partners outside S for each of their six internal pairs, tested by matching. If q members of S are rigid, at least 3q−min(binom(q,2),floor(3q/2)) nonprivate occurrences at t are spent with them: a repeated block uses two rigid tips, each rigid pair is unique, and no block uses three.

The new row-diamond filter tests more than the two totals, always using possible colors. A full pair ij in S used in a private occurrence at t needs a common full neighbor outside S private to t. In a nonprivate occurrence at t the other three corners in S have two full pairs and one private pair between them. We only count possible full pairs and possible opposite private pairs supported by such triples. The b private-at-t occurrences require b different full pairs and b different private partners; a bipartite matching tests this. For each i in S, try all allowed loads n, all x private-at-t occurrences and r nonprivate-at-both occurrences, with y=n−x−r private at i. The x occurrences require x possible distinct outside supports; the r require r possible opposite private pairs in S. Across these n blocks the number of required full partners of i inside S is n+r, while y distinct opposite private partners of i in S are required. Require y≤b_i and x+r≤a_i−b_i. Sum the minima and maxima across i against Σx=2b_t and Σr=a_t−b_t. These comparisons only use upper bounds on unchosen supports, never a rejection from a failed heuristic completion.

Propagate row requirements, branching when necessary on the complete full-neighbor set of a tip. Within one equal-type class, tips still undecided with the same incidences to all previously selected complete rows are interchangeable under the original constraints fixing those rows. One subset per vector of class multiplicities suffices. The frozen row search has no node cutoff; an accepted incomplete host would be a failure of the claimed exclusion. There are no surviving complete full graphs even without completing their mate/slot geometry.

## Replay

Use Python 3 and GNU C++17:

    python3 -IBu verify.py
    python3 -IBu verify.py --workdir /path/to/new/workdir

Neither an optimizer nor SAT is used. The first command compiles with undefined-behavior/bounds checks, reconstructs every spectrum and type from zero, and verifies counts and strict exits. The 13,046 populations passed from the first pair-color propagation to the terminal are all eliminated in 91,642 row-search visits. No timeout or UNKNOWN is counted.
