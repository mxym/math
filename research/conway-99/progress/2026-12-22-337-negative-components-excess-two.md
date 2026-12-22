# Each negative component of a 337 has at least four positive-root incidences

Zhang, Yongxian.

Let b be a genuine 337 on a hypothetical SRG(99,14,1,2), with original two positives p,q. Assume there is no actual signed-unit 026 (globally, or for the same eligible extension throughout). The [unit transfers](2026-12-20-unit-26-37-transport.md) make the four near-zero decks Z_p,Z_q disjoint and both common root neighbors negative. The [negative component theorem](2026-12-20-conway-337-negative-density/COMPONENTS.md) says each negative component contacts both roots at distinct sites; the [seven-site closure](2026-12-20-conway-337-negative-density/COMPONENT-HEIGHTS.md) gives size at least eight. Neither of those inputs needs a negative triangle.

Fix one component S of n negative sites. Write x=|S∩N(p)|, y=|S∩N(q)|, a=x+y, and h=|S∩N(p)∩N(q)|. At each negative site the full negative degree is 2 plus its number of positive neighbors, so e(S)=n+a/2, and a is even. Put g=b+D_S+1. Its charge is n−6, norm 70−3n+2n²−14e(S), and signed defect
    ∑ g(v)(g(v)+1)=136−28n+2n²−7a.
On S the sites with zero, one, or two positive-root contacts take values +1,0,−1 respectively; thus these spend 2(n−a+h). The old roots take values 2−x and 2−y, spending x²+y²−5a+12.

The respective zero-deck contact sums are exactly
    D_p=∑_{z∈Z_p}d_S(z)=2n−4x−h,  D_q=2n−4y−h.
Indeed the total common-neighbor slots of p with S are 2n−x; the old negative witnesses in N(p) consist of the S negative-neighbors of p, whose internal degrees sum to 3x+h (there are no edges from S to a different negative component). The other common-neighbor witnesses are precisely the near zeros of p. The argument at q is the same. On a near zero with contact count d, g=1−d and its defect contribution is (1−d)(2−d). For a four-site deck of sum D this contributes at least D²/4−3D+8, and the exact integer minimum is obtained by the four contact counts differing by at most one. The two decks, S and the two old positives are all disjoint, so these expenditures can be added.

Subtracting the defect allowance gives the following necessary scalar inequality:
    (18−4a−2h)n + 5(x²+y²)+12a+2ha+8h+h²/2−108 ≤ 0.
It is valid without a triangle or rank hypothesis. If a=2 then x=y=1, h=0 by the distinct-contact property, and the left side is 10n−74>0. Thus **every component has a≥4, equivalently edge excess e−n≥2**. In particular the possible excess multisets of three components are only (2,2,6), (2,3,5), (2,4,4), (3,3,4), since the total excess is ten.

## The low excess-two component

For a=4, x,y must be (2,2): in the (1,3) case h=0 gives 2n−10>0 (h=1 is already excluded by the unique-shared-contact rule and the displayed defect would also give 13/2>0). If h=0 the defect margin requires n≤10. Thus a hat-free excess-two component is of order 8,9,10. For orders nine and ten, the exact integer deck minima exhaust the whole defect: (2,2,3,3) on each four-zero deck at order nine, and (3,3,3,3) at order ten. At order nine integer convexity adds one per deck to the continuous lower bound, which had margin two; at order ten the continuous bound is already exact. Thus all far zeros have d_S∈{1,2}, since they occur outside all marked expenditures and g=1−d_S there. There are 54 far zeros. The total of their d_S is 8n+8, obtained from ∑_{v∈S}d_Z(v)=12n−8 by removing the two near deck totals. Therefore the d_S=2 far-zero pool is of size 26 or 34 respectively. This exhibits the corresponding actual short-cost fields: at order nine g is raw351 with five marked positive singles and four negative doubles; at order ten it has charge four, norm 72, six marked positive singles and eight negative doubles. At order eight it is raw234 and the integer defect margin is four.

Two different hat-free excess-two components of orders at least nine cannot include one of order ten. Indeed all pairs across two negative components are nonadjacent and have no common negative witness; their two common-neighbor slots can only be charged to p,q and to the zeros. The two roots use exactly eight slots. For orders 9+10, the two near-zero decks use exactly 60 slots (one deck has contact sum 10, the other all 3, per sign). The 54 far sites have 26 and 34 double-touch flags respectively, at least six coinciding, so use at least 54+26+34+6=120 slots. This exceeds the 180 total slots when adding the eight root slots and 60 near ones. For 10+10, the minima are 72 near and 54+34+34+14=136 far, plus eight root, giving 216>200. For 9+9, equality is necessary throughout: the two near-deck sets of degree-three sites are complementary in each deck, and the two far double-touch pools are disjoint (the lower bound is 8+48+106=162).

The result places no required lower bound on the population of such small components. It is a physical defect argument, not a numerical bound on the overall 337 count.
