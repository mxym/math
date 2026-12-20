# Universal near-disconnection bound m≤7 in a Conway–99 norm-14 Fano field

Research progress, 2026-12-20. Zhang, Yongxian. A hand-checkable assertion independent of mod-seven ranks, assumptions on the automorphism group, and computations. Refer to [the earlier m=9 note](2026-12-20-rank-free-m9.md) for the elementary derivation of the signed Fano field, cubic diagram, and previous weaker bound. No historical priority claim is made.

**Theorem.** In any hypothetical SRG(99,14,1,2), given a norm-14 (−4)-eigenvector, split the degree-three graph D of a positive centre p into its six double-fiber positions F and four singleton positions C in Yp. With m=e_D(F), necessarily 3≤m≤7. Thus the cross cut (F,C) has at least four edges. The same holds after exchanging signs, at any signed centre. This is a necessary condition on a local Fano configuration, not nonexistence of a 99-graph.

**Geometry.** P,N are disjoint independent seven-sets and each signed site sees four of the other sign. Of the unsigned sites Y (70) have one contact in each sign and exactly three distinct Z neighbors; Z (15) only see Y. Yp contains ten sites. Each z has two Yp neighbors, represented by its edge of D. A site in F has a negative neighbor missing p and a matching neighbor within F; a site in C has a negative neighbor adjacent to p, and no neighbor within Yp. There is no F-C edge in the actual induced graph on Yp (D-edges are the quite different Z incidences). Let Z_i be those D edges with i endpoints in F. Cubic degrees give |Z_2|=m, |Z_1|=k=18−2m, |Z_0|=m−3 and m≤9.

For y∈Y−Yp, write a=|N(y)∩Z_0|, b=|N(y)∩Z_2|, f=|N(y)∩F|, c=|N(y)∩C|, o=1 if y's negative neighbor sees p (otherwise 0). Since y and p are distinct nonneighbors, their two common neighbors belong to p's four negative and ten unsigned neighbors, so f+c+o=2. Then

 (a−f)(2−f−b) = ao −ab −fo +fb +ca −cf.

**Sum identity.** Summing over the 60 exterior y's, the six unweighted terms (before signs) are:

* Σao = 6|Z0|: for each z∈Z0 and each of the four negatives seeing p, two common neighbors are required. Its two old C-endpoints each account for one across those negatives; none others old can contribute.
* Σab = 2|Z0||Z2|: endpoints of internal C and F edges cannot coincide. Every cross pair of these z vertices needs two common neighbors, all external.
* Σfo = 24: for each (x,n)∈F×the four negatives seeing p, x is nonadjacent to n and p is their sole common neighbor in the 39 old sites. An old F-mate belongs to a double negative fiber and does not see n; Z sees no signed points.
* Σfb = 8|Z2|: for z∈Z2 sum target 2−adjacency to six F; two endpoints give 10. The old common-neighbor contribution equals two: each endpoint of z has one mate in F. Thus the external remainder is 8.
* Σca = 6|Z0|: similarly for z∈Z0 and four C points the target sum is 8−2=6. Neither C endpoint has a neighbor in C, so there is no old contribution.
* Σcf = 24−k: every one of 24 F–C pairs consists of two nonneighbors already sharing p; distinct-sign negative labels cannot be shared. A cross D edge gives exactly one additional old common Z neighbor for its endpoint pair, for total k. No old Yp neighbor can be common since C has none in Yp.

Substitution gives Σ(a−f)(2−f−b)=12(m−3)−2m(m−3)−24+8m−24+(18−2m)=6−2(m−6)^2.

If m≥8 then |Z_1|≤2. Each exterior y has three distinct Z neighbors, hence 1≤a+b≤3. The two integer factors differ by a+b−2, of absolute value ≤1; their product is nonnegative. The RHS is −2 at m=8 and −12 at m=9. Contradiction. At m=3 or 4 the same identity forces ≥12 or ≥2 exterior y, respectively, with all three Z neighbors in Z_1 and f=1 (the only negative product case), a potential useful lower-cut constraint, not a contradiction yet.

As a discovery check only, the exact old-pair census LP used the eight old classes (P−p, even n≁p, odd n∼p, Z0,Z1,Z2,F,C). In all five m=8 diagram orbits the same integer dual combination gives min column 0 and rhs −2. The argument above supersedes this enumeration and applies to every labeling. Among the 33508 center-normalized cubic diagrams, exact degree/matching enumeration gives multiplicities by m=3…9: 2647,13371,13723,3519,242,5,1. All six m≥8 are therefore inadmissible independently of global rank. This does not imply all remaining diagrams extend.
