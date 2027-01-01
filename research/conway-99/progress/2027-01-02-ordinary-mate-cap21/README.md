# An ordinary mate pair has total load at most 21

Zhang, Yongxian

At station 7-rank 38 and on any palette, mark two mated active tips at any ordinary 016 star. Their through-line loads sum to **at most 21**, and to **at most 20 unless the star itself has exactly 21 lines**. In the possible 21 case, every through line uses one of the two tips. This is an upper bound, not an existence statement. In particular, for an unused physical edge uv with third triangle vertex w one has

    mᵤ+mᵥ+a(u,v)+a(v,u) ≤ 68 + [m_w=21]

when its two opposite loads are both positive, by adding the two [third-vertex transfer inequalities](../2027-01-01-ordinary-triangle-price-59-630/). No near-light exclusion is required.

Each four-tip through block avoids mate pairs, so the sum does not exceed m. There are at most 23 lines at a site. The [sum-nineteen theorem](../2027-01-01-ordinary-mate-nineteen/) rules out 23 lines once the marked sum reaches 19; its eleven-tip input forces k≥12. It remains to forbid a total of at least 21 when m=22, where the number of distinct full pairs is s≤84−2m=40.

We give the entire five-row remainder. Let a≥b be the loads at x,y, respectively, let c,d be the numbers of their full partners and r,t the numbers of their private partners. Put h=s−c−d, g=k−2−c−r, f=k−2−d−t, u=h−2a−r, v=h−2b−t and L(n)=binom(n,2)−max(0,n−6). The partners at either mate come from at most six physical mate classes. Among the three remaining tips of each x-block there are three distinct pairs, with no repetition between x-blocks. Thus 3a≤L(c+r); among full partners at least 3a−2r pairs are used, so D=L(c)−3a+2r≥0. Write E for its y analogue.

In the full graph H on the k−2 tips after deleting x,y there are h edges, 2a+r used in x-blocks, and 2b+t in y-blocks. Each tip in H has positive degree, so g≤2u and f≤2v. Using 40 in place of s only relaxes these necessary conditions and the degree tests below. Enumerate these intervals for 21≤a+b≤22, a≥b≥1. There are 3,2,0 rows at k=12,13,14; all five give (a,b)=(11,10).

The elementary elimination tests are those of the sum-nineteen proof. If g>0 and d−2−E≥3, all g nonpartners of x have degree at least two in H. For a full partner of y, at least d−2−E distinct companion pairs in y-blocks include it, so it appears in at least two such blocks; those blocks supply distinct incident H edges. Any private partner of y has both other block edges in H; any tip outside both partner sets has two full H edges in a block that uses it. The u leftover edges must therefore number at least max(2,g,2g−binom(g,2)); likewise in reverse. This eliminates three rows.

The two other rows have k=12 and r>2u or t>2v. Some private partner of one mate meets no residual H edge on its side. It has H-degree exactly two, both edges supplied by its one appearance at that mate. A block avoiding both mates and containing this tip would repeat the triple formed with its two H-neighbours. It appears with the other mate at most twice since those blocks use distinct incident H edges. Thus deleting it removes at most three lines, leaving at least 19 on at most eleven tips, contrary to the [eleven-tip bound](../2027-01-01-ordinary-eleven-four-cap-eighteen/). This eliminates the last rows.

Run `python3 -IB verify.py` with the Python standard library.
