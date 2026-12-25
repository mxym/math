# The true 226 leaf set removes three tight 337 matching placements

Zhang, Yongxian

Assume rank 38, no genuine unit 026 or 024, and a co-positive family of 21 genuine 337 fields with weighted short count exactly four. The [tight-fan theorem](https://github.com/mxym/math/commit/48f6494d2fca4a2bcd46e8db0ca96440145503f4) gives six groups of sizes 3,3,3;4,4,4, with the four short pairs a matching inside these groups. This note strictly excludes the three placements **(001;012), (011;011), (001;111)** in addition to the two already ruled out. Thus only **(000;022) and (000;112)** remain up to the stated group symmetries. In either, all four short pairs belong to four-member groups. This concerns a tight family, not every 21-family, not the entire seven-marker case, and not rank 38.

## The physical marked 226 square

Use the predecessor’s P (positive pair), H (opposite square pair), and g (genuine 226 positive on H and negative on P). The 95 exterior vertices split into M (the four edge caps), A (20 meeting P alone), B (20 meeting H alone), D (51 meeting neither). At any negative vertex v of g, the row equation gives precisely as many g-negative neighbors as H-neighbors. At each vertex of P there are two such neighbors. They must be caps: any other neighbor of P which is g-negative and misses H has no g-negative neighbors at all. Each cap meets just one P, so **all four caps are g-negative**, each having its unique negative neighbor in P.

In the predecessor g=9D_P+D_H−5·1−Σb_i, with D_X=(3I−A_graph)1_X. On exterior parts M,A,B,D this gives g=number of incident b-negatives minus respectively 15,14,6,5. Since every cap is negative, its occupancy is exactly 14, and the sum over M is 56. The whole 21-field populations are then (56,280,112,245) on the four parts. Thus g is negative on no A, on eight B and on ten D. Call those subsets B₋,D₋. The B₋ sites each have one negative neighbor, necessarily another B₋ vertex: caps have already used their single neighbor and D₋ vertices have none. Thus B₋ is a matching of four edges.

Put L=M∪B₋, a 12-site set with precisely four edges. In L each cap has internal degree zero and each B₋ site degree one. Each P sees two L-sites; each H sees six, because its eight g-negative neighbors comprise both P, the two adjacent caps and four B₋. In particular the four caps must be independent. The complete six exterior classes M,A,B₋,B₀,D₋,D₀ have sizes 4,20,8,12,10,41 and respective negative occupancies 14,14,5,6,4,5 at each site.

## Exact leaf search

Write n_i for the native group size of source i, m_i=1 if matched and 0 otherwise, and ℓ_i=|N_i∩L|. The opposite 226 yields K_i=|N_i∩N_g|=2n_i+2−7m_i, and 0≤ℓ_i≤K_i, Σℓ_i=96. Let Π=(3I−A_graph+J/9)/7 be the orthogonal projection to the −4 eigenspace. Project Π1_L off the two centered vectors D_P+(2/9)1 and D_H+(2/9)1. Their Gram is [[406,−224],[−224,406]]/9; the vector of products is (−4+24/9,−12+24/9). The remaining squared length is exactly 196/65. Individual differences of opposite corner coordinates contribute zero by the corner counts above.

From the predecessor the corresponding residual 337 Gram on all 21 fields is K=21I+7M_match−2 diag(J_n)−(49/65)J. Their products with this residual leaf vector are u_i=316/65−ℓ_i. Thus uᵀK⁻¹u≤196/65. The verifier imposes the exact total and then the 21 individual integer observations by successive rational Gram projections (LDL, no rounding). For reducing permutations it orders the two endpoints of each matched pair and the free members of a group. The first two indicated placements have no integer solution. In (001;111) there is only
~~~
5 6 6 | 5 6 6 | 1 1 6 | 3 3 6 6 | 3 3 6 6 | 3 3 6 6 .
~~~
Here the first two in each indicated group form a matched pair if the group has one. After conditioning on all 21 fields the remaining squared norm is 620/70119.

## Actual 99-coordinate check, not a numerical infeasibility assertion

Let β be the exact two corner coefficients above and z=K⁻¹u. At an exterior site y let p,h in {0,1} indicate contact with P,H, let I be the set of source indices negative there, and d be its integer number of neighbors in L. The leaf residual at this site equals
~~~
(3·1_L(y)−d+12/9)/7
− β_P(2/9−p) − β_H(2/9−h)
− ((28p+2h+15)/65) Σ z_i + Σ_{i in I} z_i .
~~~
The square of this expression is at most (4/9)(620/70119) by Cauchy and Π_yy=4/9. The bound is less than (1/14)²: for any full incidence I, at most one integer d can pass. On M,B₋,D₋ the actual values of d are already 0,1,0. The checker enumerates all incidence subsets of the required sizes at all six exterior types and tests this inequality exactly. There are respectively 40260,100641,3185,45757,2000,18450 admissible full masks. No graph automorphism or orbit deduplication is assumed here.

The integer coefficients in price.json score these masks using their class, negative source incidences, negative source pair incidences, d times each source or class, and d². The following give their exact graph-side totals. Each b marks 16 exterior negatives meeting P and eight meeting H; it marks K_i in M∪B₋∪D₋ and ℓ_i in L. A source pair of exchange r shares 33−r exterior negatives. For each source,
~~~
Σ_{exterior negatives of b_i} d = 64−4ℓ_i ,
~~~
since A_graph 1_N =6·1+A_graph 1_P+4b_i, while the two negative hats contribute 12. Using A_graph²=12I−A_graph+2J, the sums of d over the exterior classes are (0,20,8,20,0,104): sum first on neighborhoods of P and H with multiplicity, then remove the four corners. In total d² over the exterior is 424−(2·2²+2·6²)=344. These counts and the published integer price require an exact score **7,114**. But the maximum per site in the respective six classes is **13,30,3,11,0,12**, allowing at most **1,300**. This excludes the third placement. A numerical optimizer was used for discovery only; neither a solver nor any external input is required to replay.

Run `python -I verify.py` with Python 3.10 or newer. The two remaining placements are not claimed realizable or impossible.
