# Real intersection-five triangles: a generalized-quadrangle or windmill in every pure signed sector

Zhang, Yongxian

On the [selected rank-42 determinant-49 three-type face](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd), distinct actual equitable 333 sets in one signed residue sector intersect in 5, 12 or 19 points. Call these edges low, middle and high. No assumption on a hypothetical graph outside this selected face is made. A **pure** family has no middle edges. The main bounds apply to a pure family maximal by inclusion within its signed sector (including a whole pure sector).

| Size of maximal pure family | 48 | 49 | 50 | 51 | 52 | 53 |
|---|---:|---:|---:|---:|---:|---:|
| Maximum permitted number of low pairs (upper bound) | 588 | 612 | 637 | 663 | 689 | 715 |

For a 52-mark sector with 0, 1, 2, 3 middle edges the respective low-pair bounds are 689, 713, 736, 759; for 51 marks they are 663, 686, 709, 732. In particular the aggregate test table with four sectors of size 52 having (low,middle,high)=(771,0,555) and two of size 51 having (741,1,533) cannot represent actual sets. This rejects that pair-count example, not all possible inventories, the entire N=412 endpoint or a whole rank.

## True charge-3 closure and a unit 030

Write r_i=1/3−1_{T_i}; the constant means a multiple of the all-ones vector. These centred fields have norm squared 22; a pair's product is its intersection minus 11. In a pure family all products, *including diagonals*, are 8 modulo 14. Any integer affine combination R of its vectors (sum of coefficients 1) of norm squared 22 is another actual mark vector: R−1/3 is an integral native charge-three representative of sum −33 and norm squared 33, hence all entries are 0 or −1. It has the same signed residue. Its product with every initial vector is 8 modulo 14, excluding the middle product 1. Thus any **maximal** pure family contains all such R. This step matters: an arbitrary subfamily cannot be assumed closed.

Let A,B,C form a low triangle of actual marks. The native integral neutral vector q=r_A+r_B+r_C=1−1_A−1_B−1_C has square 30. At any triple intersection it has coordinate −2, so adding the physical station d_x=3e_x−1_{N(x)} produces a charge-one cost 30+23+14(−2)=25, forbidden here. Thus q is a unit 030 with 15 positive, 15 negative and 69 zero sites. For **any other** mark in the same signed sector let Δ be the number of middle contacts to A,B,C plus twice the number of high ones. The identity q·r=−18+7Δ and |q·r|=|−sum_{x∈T}q(x)|≤15 give 1≤Δ≤4. In particular a low K4 and three-high or two-high-one-middle contacts to that line are all impossible. A high common neighbour of a low pair is low to *every* common low neighbour of that pair. Moreover if r_X,r_Y are low and r_Z high to both then r_X+r_Y−r_Z has square 22 and supplies the complementary actual mark; this is the (14,14,5) rectangle of the prior disjoint-switch classification. The new restriction is on its common-low vertices and the simultaneous whole family.

## Complete real q-parent geometry

Fix a low triangle inside a maximal pure family S, |S|=n. Let P be the members with q·r=10, in particular all three initial marks. Every remaining member has q·r=−4: for a point outside the original line in a pure family the preceding inequality says it is high to exactly one or two original points. A line is a triple of members summing to q. Two members X,Y of P with a low edge have a **unique** third q−r_X−r_Y of square 22 (affine combination of S) completing their line. It too is in P, distinct from both. Every point of P lies on a line: off the original line it is low to exactly one point of that line. For any line, any P-point off it is low to exactly one of its three members. Any point of S outside P is high to exactly one member of every line. We call the selected high members its ovoid (one per line, with no low pair).

If the high graph on P is disconnected, every line meets at least two components: a point in a different component from an entire line would have three low contacts. A line meeting three components admits no external P-point (it would have to be high to two members). Otherwise a line has one point 0 in one component and two in a second. All other P-points must be high to the latter two. Hence 0 is low to every other P-point, and all lines run through 0 (a triangle avoiding it gives a low K4). P is exactly a windmill: one hub and h opposite pairs of tips, low within each pair and high across pairs. This includes a single line h=1.

If the high graph of P is connected, take two high points. Counting their common low neighbours by the lines through either of them shows their numbers of lines agree. Thus every point lies on r=t+1 lines. The number of P-points is 3+6t, by partition off any line. The low graph on P has degree 2(t+1); adjacent pairs have one common neighbour and nonadjacent pairs t+1. In particular this is a generalized quadrangle of order (2,t); no classification theorem is used. For u_i=r_i−q/3 the Gram matrix is 14(I−A_low+J/3), with diagonals 56/3 and off-diagonals −28/3 or 14/3. The common-neighbour identities give the nonconstant adjacency eigenvalues 1 and −(t+1). The Gram kills the constant and is tight on its range, with sole positive eigenvalue 14(t+2). Its rank is d=8−12/(t+2). Hence t+2 divides 12, and t=10 is excluded by the two-distance absolute bound 3+6t≤d(d+3)/2. Indeed quadratic polynomials vanishing at the two off-diagonal products give independent evaluations, and the fixed squared norm removes one quadratic dimension. This leaves t=1,2,4.

For t=4 an external point would give an ovoid of size 1+2t=9 (counting incidence with lines). Its nine u-vectors, all with positive off-diagonal 14/3 and diagonal 56/3, are independent, impossible in dimension 6. Thus n=27 in that case. For each t an external point X projects onto q and span(u_i) with total squared length
```
16/30 + [(1+2t)(28/3)^2 + 2(1+2t)(14/3)^2]/[14(t+2)] .
```
This follows from tightness and r_X·u_i=28/3 for an ovoid contact, −14/3 otherwise. Equal ovoids give equal projections and their external points must be high to one another (the two unselected members on any line and a low pair of these external points would form a low K4). If the squared projection is p>8, summing their perpendicular components gives the integer bound floor(14/(p−8)) on the number with that ovoid.

For t=1 the geometry is the 3 by 3 grid: the line graph on the six lines joining intersecting lines is 3-regular and triangle-free (there are no low non-line triangles and a point has only two lines), hence K_{3,3}: the three neighbours of one vertex must each join both non-neighbours. Thus its six ovoids are permutation matrices. Each has at most 7 external points (p=148/15), so n≤51. Different ovoids of opposite permutation parity intersect; their external points are high (use a common selected point and its line's other two points). Consequently external low pairs occur only between different ovoids in one parity class, at most 6·7² pairs and also at most floor((n−9)²/3) by two disjoint complete tripartite upper graphs. The grid contributes 18 internal low edges, each external point 6 to the grid.

For t=2, if an external ovoid exists its five u-vectors form a basis (rank 5). Each of the ten other P-points is low to three of the five (one per line through it), and these 3-subsets are distinct since their inner products with that basis determine the vector. They exhaust all ten. The checker reconstructs the Gram matrix using the inverse (I−J/8)/14 of the ovoid Gram. It enumerates all six ovoids and confirms every two meet. Each ovoid has at most 3 external representatives (p=61/5), so n≤33 and there are no external low pairs. If no external point exists, there is simply the original 15-point block.

## The windmill, including its degeneracies

For a single line, S partitions into three high cliques, a line point and all outsiders selecting it. Low within one group is forbidden by the other two line points. If X,Y in two different groups were high, with X selecting i, the mark r_i+r_Y−r_X would be a new P-point (equal norm, value 10 against q); it is high to i, whereas all other points of this P are low to i. Thus all cross pairs are low. For group sizes m1,m2,m3 the full Gram is 14I+14 blockdiag(J_i)−6J. Its positive semidefiniteness requires Σ m_i/(m_i+1)≤7/3, by testing against (I+blockdiag(J_i))^{-1}1. This leaves only the tripartite counts enumerated in the checker.

For h≥2, let a external points of type A select the hub. They are low to all tips and pairwise high by the low-K4 rule. The b others select exactly one signed tip at each of the h pairs and are low to the hub. Two of these B-points with a coincident selection must be high: they share a low edge from the hub to the unselected tip. Every A–B pair is low: otherwise r_hub+r_B−r_A is a P-point high to the hub, impossible.

The mutually orthogonal directions q, r_hub−q/3, and the h signed tip differences have squares 30,56/3,56 respectively. The last h are orthogonal since cross tips are all high. An external point has products −4 with q; with the second direction A has 28/3, B has −14/3. On each difference A has 0 and B has ±14 (its selection). Thus A's squared projection onto these axes is 26/5, while B's is (17+35h)/10; their projection inner product is −9/5. The perpendicular pieces of the a type-A vectors have Gram 14I+(14/5)J. Their products with B's perpendicular piece are all −21/5. Projecting onto their span therefore adds 63a/[10(a+5)] to B's squared projection (also correct when a=0). For B with fixed selection all these projections coincide. Thus B is possible only for h≤5 and
```
p=(17+35h)/10 + 63a/[10(a+5)] ≤22.
m(selection) ≤ c=floor(14/(p−8)).
```
For h=4 at most eight of the sixteen selection types can occur: two at distance three must be high (they agree in one pair). Choose a disagreement i, let U be the tip selected there by X but not Y. The mark r_U+r_Y−r_X has square 22 and is in P. For each of the two other differing pairs it has product 8+8−(−6)=22 with the tip selected by Y, so equals **two different tips**, impossible. A perfect matching pairing selections by flipping the first three choices proves the bound 8.

Every low B–B pair must use complementary selectors; those pairs are at most min(floor(b²/4),floor(cb/2)). Including the windmill and the other exact cross counts gives the following complete upper bound, with n=1+2h+a+b:
```
E_low ≤ (a+1)(2h+b) + h + hb + min(floor(b²/4), floor(cb/2)).
```
When b=0 the selector and projection restrictions are unnecessary. When b>0 use b≤2^h c (8c at h=4). The last case is a pure family with **no low triangle**, for which Mantel's bound floor(n²/4) applies. The accompanying exact checker evaluates the complete disjunction.

## Middle-edge perturbation

Take an inclusion-minimal vertex cover of the graph of the m middle edges, of cardinality t≤m. The remaining n−t vertices form a maximal pure family in the **full sector**: every removed vertex has a middle neighbour in the remainder by minimality. If its verified bound is F(n−t), at most binom(n,2)−binom(n−t,2)−m further low edges were discarded. Maximizing over the allowed t yields the stated 51/52 bounds. No middle contact is silently removed while supposing an unsaturated subfamily closed.

Run `python3 -I -B verify.py` from this directory. All small classifications and aggregate bounds use exact integer or rational arithmetic and Python's standard library.
