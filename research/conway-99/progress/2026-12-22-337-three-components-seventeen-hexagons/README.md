# At least 17 induced hexagons in the three-component no-shorter-cycle branch

Zhang, Yongxian.

Assume no actual unit026 and a true337 whose negative shore has three components and girth at least six. In the hat-free 8–10 auxiliary references the terminal no-121 assumption is unnecessary for the n10 argument below; it suffices that far paths have at most four sites (no unit026). No rank hypothesis is used. The two root-deck contacts and the old negative density caps are from the [component geometry](../2026-12-20-conway-337-negative-density/COMPONENTS.md) and [component defect argument](../2026-12-22-337-negative-components-excess-two.md). The Moore inequalities used below are proved in the [short-cycle theorem](../2026-12-21-negative337-component-girth/README.md).

## Size and excess types

A girth-six component of order n and edge excess rho has mean degree 2+2rho/n, giving
    n ≥ 2[1+(d−1)+(d−1)^2].
This is the existing average-degree edge-root Moore inequality. Every component has rho≥2, so n≥10. For orders 10,11,12 it gives excess caps 2,3,4, respectively. At orders 13,14,15 the old exact density caps give 4,4,5. Since three component orders sum to 35 and total excess is 10, only these orders and excesses remain:
    (10,12,13) : (2,4,4);
    (11,11,13) : (3,3,4);
    (11,12,12) : (2,4,4) or (3,3,4) up to the equal-size swap.
(The only other size splits, 10+10+15 and 10+11+14, have cap 9.)

## Any (12,4) component is hat-free and has 12 hexagons

Write h for the number of degree-four vertices (the shared negative hats). There are 4+h degree-two, 8−2h degree-three, and h degree-four vertices. At any edge, the two inward-disjoint depth-two trees rooted at its endpoints with that edge forbidden use no repeated vertex (girth ≥6). An edge 4–4 would need at least 14 sites, so none occurs. An edge 4–3 needs at least 12; equality forces all five other neighbors degree two, so such an edge is a whole K2 in the high-vertex graph. An edge 3–3 needs at least 10 and allows at most two other high neighbors among the four other neighbors of its ends. Thus, on the remaining degree-three high vertices, adjacent high degrees sum to at most four. The components of that induced high graph are paths, cycles, isolated vertices or three-stars with leaf ends, yielding total high degrees at most twice its number of vertices.

Let k be the number of hats with a high mate. The k hat–mate K2s contribute 2k high degrees, and the remaining degree-three vertices at most 2(8−2h−k). Thus all high degrees sum to at most 16−4h. On the other hand the ordinary degree sum over high vertices is 24−2h, with at most 8+2h incidences to the low vertices. Equality holds; there are no low-low edges and every remaining degree-three high vertex lies in a cycle of order at least six. For h=2 their number 4−k is between two and four, impossible. For h=1, the hat must have no high mate, and the six degree-three highs form C6. Its four low spoke intermediates reach four distinct vertices of that cycle (each high has one low neighbor). Two of the four tips on C6 are adjacent, creating a five-cycle with the two spokes, impossible. So h=0.

The eight highs form C8, and the four lows pair them in a perfect matching by length-two paths. Each pair must be antipodal, since either shorter arc plus the length-two path would give length<6. This unique subdivision has 12 distinct induced hexagons: each of four paths joined to either of its two arcs (eight), and pairs of parallel antipodal paths at adjacent tips joined by the two opposite high edges (four). The two original roots split the high labels. Each run of the same label on C8 has length at most two (each physical root's neighbor graph is a matching). Hence the eight one-path hexagons, each using five consecutive highs, meet both roots. Among four two-path hexagons, any two with overlapping consecutive-tip indices cannot both be monochromatic, because their shared high label would continue for three in a row. At most two are monochromatic. Thus at least ten of the 12 meet both roots.

## The remaining small even-girth ingredients

A (11,3) component is also hat-free. A 4–3 edge would require at least 12 vertices, too many, so hats are isolated from the other high vertices. In the remaining degree-three high graph, every edge allows at most one other high neighbor over its ends (the minimum 10-site edge tree with only one extra allowed). Each edge has high-degree sum ≤3, so its components are K1,K2 or P3. For h=1 there are four degree-three highs and their total high degrees are at most four. Ordinary high-degree balance gives a lower bound four, so all lows are independent and each hat-to-low spoke goes through a low to an ordinary high. The hat needs four distinct tips (otherwise two length-two spokes make a square), hence touches all degree-three highs by such paths. There is an edge among them, giving a five-cycle through the hat. For h=2, both hats require four low neighbors; they cannot share one because they already share the two original positives. Seven lows are insufficient for eight distinct neighbors. Therefore h=0. The [earlier hand proof](../2026-12-22-337-small-component-cycle-cores.md) for the resulting cubic K3,3 core gives exactly eight hexagons among the nine rectangles, at most one not meeting both roots.

For a (10,2) component, h=0 gives the four hexagons from the four K4 triangle cycles, all meeting both roots. Indeed suppress four branch vertices of degree three and six far sites; an actual loop would require at least five far sites in a chain, and a double-pair core would need total weight≥14>12. Thus K4, whose four triangles use every edge twice and all four lengths are exactly six by girth. If h=1 the core has degrees (3,3,4), with one edge between the two threes and two parallel edges from each to the hat; the two parallel circuits require length≥6 each and the last edge length≥1, too much for budget12. If h=2 there are only the two hats as branch vertices, and four parallel paths; the total weight12 and each pair sum≥6 force all lengths3. Their six hexagons all meet both roots. Similarly a (11,2) with h=2 (used only in excess split (2,4,4) above) has path lengths (3,3,3,4): total 13, all pair sums≥6 rule out a length≤2, giving three actual hexagons.

A (13,4) component cannot have girth at least seven, since the existing vertex-root Moore bound at d=34/13 gives 1+d(1+(d−1)+(d−1)^2)>13. Likewise a (12,3) has at least one hexagon (its d=5/2 gives bound>12 for girth seven).

## Combined counts and signed transport

In the (10,12,13) order pattern the counts are at least 4+12+1=17. In (11,11,13) they are at least 8+8+1=17. In (11,12,12) with excess split (3,3,4) they are at least 8+1+12=21. In its (2,4,4) split, both order-12 components are hat-free, so both hats lie in the order-11 component; the counts are at least 3+12+12=27. Thus the uniform lower bound in this whole girth≥6 three-component case is **17 distinct induced negative hexagons**, at least **14** of which meet both original positives. Together with the general case: if a three-component field has no negative triangle, it has a negative square or pentagon, or it has this 17-hexagon population.

For each negative induced hexagon C, b+D_C+1 is charge zero and norm 40:
    D_C^2=114, b·D_C=−6, 37+114−12+99−198=40.
Its six marked C sites are positive; in the exterior its value is b+1−d_C. If both original positives meet C, there is no positive double. The inverse b=u−D_C−1 recovers the same b as a true337 by norm37, so this is an exact physical mark transition. It does not yet bound the number of underlying raw040 outputs without marks, and it does not assert the girth≥6 branch is mandatory.


Run `python3 verify_antipodal_core.py` for the 12-site cycle and contact count. An independent check of the four size/excess profiles and the 46 admissible 8-cycle colorings gave the same counts.
