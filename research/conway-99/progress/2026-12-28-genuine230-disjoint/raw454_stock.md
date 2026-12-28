# The complete raw 454 supply prices all genuine 230s

Zhang, Yongxian

Let V be the total number of genuine positive-charge 230s and J their total number of positive edges, regardless of whether these fields have any 016 root. Let n_i be the number of unoriented true 022 axes with i internal edges in each shore, i=0,1,2. The existing two-edge maximum for 022 is used here (see the [published opposite-axis price](https://github.com/mxym/math/commit/019a5d6b) or the rank-free 022 internal-edge bound). For raw charge-4 norm-54 fields write R for the **whole** raw population, B for those having an entry +2, and A for those with a positive edge. A positive edge here has both entries equal to +1.

    A=16V+J-2n_2=16V+J/2+n_1,       R-B >= A,       B=33 G333.

Here G333 denotes the whole positive-charge norm-33 population (all entries zero or -1), not a count of projective axes. Further, in the original rank-38 physical atlas,

    R=344(a268+2a269+2a270+a271+2a272+a341+4a342+3a343+2a368+2a369+2a370),
    B=34056(a270+a272+a370),     16V+J=693·344 a636,     a2266=0.

These give new whole-population receipts without restricting the support family; the indexed coordinates use rank 38. They do not assert a numerical solution of either fourth support. No missing W or C row is simply assumed zero.

**All physical shells and pair cells.** For any raw field Z of charge 4 and norm 54, its entries sum to -44. A station of value <=-3 would yield charge 5 and norm at most 51 on adding its station vector: less than 55. A station of value >=2 gives on subtracting its station vector charge 3 and norm at most 33, with a value >2 giving less than 33. Hence an entry 2 at x implies Z-d_x is a genuine flat 333 (all 0/-1); its value at x is -1. In particular there is no other positive entry in Z, and a negative double of Z is always adjacent to x. Conversely adding d_x at any of the 33 negatives of any flat 333 gives such a raw 454 with unique +2. This proves B=33G333 and B disjoint from A. The possible nonedge endpoint values are therefore contained in {-2,-1,0,1,2}² minus (2,2),(2,-2),(-2,2). In the pinned atlas all 22 remaining ordered pair values have real W entries; the three missing entries are precisely those just eliminated. Summing the 344W-343C normalized entries in one ordered nonedge chart gives R; weighting the rows whose first value is +2 by 99 gives B. The coefficients are reproduced by the script.

**Marked edge equality.** At each genuine 230 w with j positive edges, negative internal degrees equal positive-neighbor counts, while the four positives have negative-neighbor counts 8 plus their positive degrees. Thus it has 16+j negative edges. For any such edge e, Z=w+D_e has charge four and square 30+36+2(-6)=54, positive at both ends. Conversely a positive edge e of any raw 454 gives w=Z-D_e with charge two, norm 54+36-2(30)=30; every such raw 230 is genuine. This is a bijection on marked edges. The marked population E=16V+J is 693 times the physical adjacent (++ ) chart, giving the displayed a636 equality.

Every positive edge of Z is isolated in its positive graph: in its inverse w an additional positive neighbor of e would give w>=2 at that site. With no double positive, writing m for its number of negative doubles shows from the sum and norm that Z has 5-m positive sites; so at most two positive edges. When there are two, e and f, the four ends induce exactly 2K2. Put L=D_e+D_f-Z: the four-station sum has norm 88 and dot product 60 with Z, giving L of charge 0 and norm 22, hence unit. Its values at all four ends are +1. Conversely if an oriented unit 022 has two positive edges e,f, their graph is 2K2, and Z=D_e+D_f-L has norm 88+22-56=54 and is positive at all four ends. This is a bijection of *fields*, not additional choices of edges. An oriented 022 has the same number of edges in its two shores by summing the field equation on each shore. Therefore 2n_2 of the raw fields are counted twice in E, and A=E-2n_2. The [one-edge transfer](two_edge_stock.md) gives J=2n_1+4n_2.

**Independent negative doubles.** If two negative doubles form an edge uv, Z+D_uv has charge six and cost 54+36+2(-12)=66: all entries are 0 or -1. At a third negative double outside uv the entry could only decrease from -2, impossible. Thus every triple of negative doubles is independent, and the T1 physical triple (-2,-2,-2) on a single-edge graph is zero. Its normalized W cell is 344a2266, with no C partner. The same three values in topology T0 give 344a1292. Writing M_k=Σ_Z binom(m(Z),k) over all raw fields, this gives

    M2=344(4158 a343+693 a699),    M3=98406·344 a1292.

The 98,406 unordered independent triples follow by subtracting 693·72 one-edge triples, 8,316 induced paths, and 231 triangles from binom(99,3). Each +2 field has exactly two negative doubles by the defect. On the remaining fields the number of positive sites is 5-m, so positive-edge carriers have m<=3 and those carrying two edges have m<=1. For example these moments may be used without treating all fields without +2 as eligible edge suppliers.

Reproduce with `python3 -IB raw454_stock_check.py [path/to/replay.tar.gz]` using the pinned six-type-convex archive. The proof of the incidence identities is graph-theoretic. The script checks all pair and triple normalizations cited here, all costs, and that the physical impossible pair cells are exactly the missing ones.
