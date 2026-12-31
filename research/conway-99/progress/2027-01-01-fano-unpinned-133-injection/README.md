# Each unpinned positive two-angle Fano triple uses six distinct marked 133 fields

Zhang, Yongxian

Let P count unordered triples of distinct genuine Fano axes, all three absolute products two, with positive product of the three signed entries and no common support site. This is a triple of axes, not a triangle of physical vertices. On every palette and at **all station ranks**, there are six globally distinct receipts per triple: a raw charge-one, norm-squared-33 field b and an unordered physical edge on which both values equal +1. Distinct means distinct **marked fields**, not necessarily distinct unmarked fields.

Over every raw 133 field let E count unordered (+1,+1) edges, W count unordered pairs of distinct +1-neighbors of a +1 center (all-plus wedges, not necessarily induced), A count these edges marked with an additional +2 anywhere, and B count these edges marked with a −2 nonadjacent to both endpoints. These are at most three-site counts. Then
~~~
6P ≤ E−A,       6P ≤ E−B,       3P ≤ E−W−A.
~~~
The first two subtractions are separate; no disjointness of their exceptional sets is assumed. The actual fields counted by the receipts have no positive double; if one is nonunit, it has exactly one negative double and that site neighbors its emitting endpoint. These conclusions do not presume that any positive unpinned triple exists.

## Three marked axes of cost 38

Use the [unrestricted intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), the [all-rank edge and square geometry](../2026-12-24-fano-k2-common-edge.md), and the [all-rank nonorthogonality theorem](../2026-12-24-no-orthogonal-fano/README.md). Distinct Fanos meet coherently in one site, a two-site edge, or a four-site square according to absolute product 1,2,4. Each Fano core is bipartite on the nonzero binary vectors and functionals of dimension three, with adjacency at pairing one. An outside station sees zero or exactly one site in each shore.

Orient a triple f,g,h so all products are +2. For one of its three choices of base pair f,g put U=f+g−h. Its cost is 38. Its only doubled sites are the common physical edge pq of the bases: U(p)=+2, U(q)=−2. Indeed h avoids both sites, and on its separate contacts with f and g the two contributions cancel. Simultaneously reversing the three signs reverses U and exchanges p,q. The oriented U uniquely recovers its two base Fanos as the Fanos with product 14 with U: the remaining owner h has product −10, and any other Fano has absolute product at most 4+4+4. It then recovers h=f+g−U. Thus the three base choices yield three different unoriented 038 axes per triple, globally without reuse.

Write d_x=(3I−Adj)e_x; it has sum −11 and cost 23. For a field of charge c, (Adj+4I)b=−2c·1 and d_x·b=7b(x)+2c. Adjacent distinct columns have product −5; nonadjacent ones have product +2. The two parents are
~~~
b=d_p−U,       c=d_q+U.
~~~
Both have charge 1, cost 33, and value +1 at both p,q. The unordered pair is independent of the initial sign. They are distinct since 2U=d_p−d_q would give 152=56. In b no positive double is possible: apart from p,q, U is unit-valued or zero and d_p is zero or negative. A negative double can occur only at a neighbor x of p with U(x)=+1. On either base this cannot happen: the two base shores at p are positive and independent; a negative base site has U≤0 unless a different positive base contributes there, and that would be a doubled common site (already excluded). Off both bases, U(x)=+1 forces h(x)=−1, of which p sees at most one. Reversing signs proves the same for c, with q its emitter.

## No reflected reuse of the same unordered edge

Fix a marked b and its ++ edge pq. If the emitting endpoint is known, d_p−b gives the oriented U and the preceding inverse is unique. If the *other* endpoint could also emit an eligible receipt, let both base pencils be oriented positive at p. Then the second oriented field is V=b−d_q=D−U, D=d_p−d_q. Write V=f′+g′−h′. Any base through p+,q− has product 14 with D. Thus f′,g′ have zero product with U and are distinct from f,g, whose products with U are 14. They differ from h since it misses pq. For a new base x=f′ or g′, its common edge with f and with g forces both products ≥2, with the positive orientation fixed by p. Since U·x=0 and h·x≤4, both products equal 2 and h·x=4. Reversing the argument gives h′·f=h′·g=4. All four bases therefore intersect one another exactly on pq. Both h and h′ avoid pq. Wherever a base meets either of h,h′, their signs agree with the base; this holds both for the product-two and the product-four contacts.

Now h+h′=f+g+f′+g′−D. At each site of a base other than p,q which neighbors p or q, only this single base is present, and its sign equals D there. (A positive site can neighbor q only and a negative site can neighbor p only.) The sum h+h′ thus vanishes there; h and h′ cannot cancel there by the sign agreement. In particular the square of h with f′ must lie entirely in the six sites of f′ outside pq and their neighborhoods. But after naming p=e₁ and q=e₁* at pairing one, the three remaining positive sites are the nonzero points in ker(q), and the three remaining negative sites the nonzero functionals annihilating p. Their adjacency is the nonzero two-dimensional binary evaluation graph: it is a 6-cycle with no square. Contradiction. This argument is rank-free and does **not** invoke the rank-38 coedge bound. Thus each of the six marked parents per triple owns its receipt uniquely.

## Three-site subtractions

Raw neutral 038 coordinates have magnitude ≤2 (a triple shifts by one station to charge magnitude 1, cost at most 19, below the universal cost 21). There are at most two same-sign double sites. Two adjacent equal doubles shift by their two columns to charge magnitude 2 and cost 18, below absolute mass 22. Three nonadjacent positive doubles shift down to charge −3 and cost 35 while keeping a negative unit at all three centers; absolute mass is then at least 39, impossible. Reverse signs for negative doubles.

For every raw 133, magnitude-three sites are impossible: shifting +3 down gives neutral cost at most 10, below 14 (and nonzero unless the field is a literal column of cost 23); shifting −3 up gives charge 2 cost at most 18, below 22. Two positive doubles shifted down give charge −1, cost 5 or 19. Two negative doubles shifted up give charge 3, cost 21 if adjacent, or 35 if nonadjacent, but in the latter case both centers now have value +1 and force absolute mass at least 37. Thus each signed double count is at most one. A and B count their respective forbidden edges without multiplicity, and the first two inequalities follow.

At a +1 station x of b, every +1 neighbor supplies a negative double in d_x−b, a raw 038. Thus the induced graph on +1 sites has maximum degree two. For an actual receipt emitted at x its ++ degree is exactly one, since the corresponding U has just one negative double, its other endpoint. If b has a +2 at z, then z cannot neighbor x (otherwise d_x−b has a −3), so z contributes a negative double in addition to all +1 neighbors. Every +1 station of such b has degree at most one. Consequently the total number of degree-one incidences in the ++ graphs is 2E−2W; exactly 2A of them are on fields with a +2. The six different receipts inject into the remaining incidences, as asserted. No optimizer or rank assumption enters any of these counts.

Run `python3 -IB verify.py`. The checker verifies the Gram, signed shifts, all 28 possible Fano marked edges and all degree-two graphs through six vertices for the incidence accounting; the unrestricted proof is the argument above.
