# Global tariff for the two largest true zero-arc layers

Zhang, Yongxian

Fix actual unoriented true neutral directions δ,g with disjoint supports, squared norms 2r,2t, in the equal-positive forest and its zero-arc stars (1644c669, 341a5dbc). Here r=17 or 18 and s=r+t is 29 or 30. Each selected occurrence at a root z gives four true 337 corners μ±δ/2±g/2; reversing the arbitrary orientation of one axis just permutes the four corners. Fix the orientation of δ in counting its positive-end differences. The two secondary positives x,y are opposite-sign sites of g and never lie on δ. Set U=supp(δ)⊔supp(g) and S={x,y,z}. The mean equals

    μ=−1_U/2+Y,   Y=1_S−1_W,   |W|=w=36−s.

At x,y the mean equals +1/2 instead of −1/2; z is a common positive; away from U and z the common negatives are W. The norm of the mean is 37−s/2, giving the asserted w. Outside the fixed δ shore the two positive-end 337 fields have precisely W as their common negatives; at least six are near z. In detail, if z sees j neighbors of each δ sign, the two fields' near negative zero-δ sets have sizes 10−j+[z~x] and 10−j+[z~y] in a pool of 14−2j, so |W∩N(z)|≥6+[z~x]+[z~y]. For fixed δ,g,Y all four fields and the physical choice of z,x,y are recovered: z is the unique positive of Y outside U, and x,y are opposite g-sign positives. Thus different unordered zero-arc tickets anywhere in all the stars of this δ give different Y.

All the vectors Y have squared norm 3+w and have the very same integral image

    D_U=(A+4I)1_U/2−6·1=(A+4I)Y.

Their differences lie in the integral −4 eigenspace. Two such Y can have opposite signs only at the two possible z-crosses, since x,y always belong to U while all W avoid U. Thus each difference has squared norm at most 2(3+w)+4≤24. Nonzero neutral fields of cost ≤24 are signed-unit (otherwise a site translate has charge one and cost ≤19). In fact opposite hits never occur. We may use unsigned intersections: cost(Y−Y')=2(3+w)−2|suppY∩suppY'|. The minimum cost is 14. Prescribing δ,g,x,y leaves at most one Y, by applying the six/seven-negative rooted decoder to D_U−(A+4I)(1_x+1_y), as proved in the accompanying three-axis readback note. The following bounds need no prior choice of x,y or z.

All Y have a common orthogonal projection onto the complement of the −4 eigenspace, with squared norm [Y·(A+4I)Y−(sumY)²/9]/7 by the real eigenvalues 14,3,−4. Write e(S),e(W) for actual internal edges and e(S,W) for the cut. For w=6 all W lie near z, each other root sees at most two W, and e(S,W)≤10. Hence the residual Y lie on a sphere of squared radius at most 9−(36−20−1)/7=48/7. For w=7 all W near gives e(S,W)≤11, and six near plus one far gives e(S,W)≤6+2·3=12. Thus the squared radius is at most 10−(40−24−16/9)/7=502/63. In either case the sum of unordered squared distances for m receipts is at most m² times this bound (subtract the nonnegative squared norm of the residual sum).

Small angular inputs are all rank-free: the nonzero distinct Fano angles are 1,2,4; two genuine 016 cannot differ by cost 14 and cannot have product 7 (unpublished-neighbor-sieve/norm16-packing.md). Four points all of whose differences cost 16 cannot occur: for f=a−b and its two dot-eight partners a−c,a−d, each shared half is an induced cube, and the C8 deck has a unique two-cube partition. If the two halves coincide, no fourth matched cube in this shadow forces c=d; if opposite halves, write f=C1−C2 and a−c=C1−C3 with equally oriented cube shadows. The only allowed partner with common half −C2 is C3−C2; its dot with C1−C3 is −8 rather than the required +8. See 758d486f18b6dc9a991c330d1f0d7b5e72b7654d and 2026-12-20-rank-free-44/README.md.

For w=6 all distances have cost 14,16 or 18. The 14-edges form a matching: two incident Fanos would have dot at least 5. Two incident 16-edges force the third to be 16 (otherwise their difference has cost 14, or their dot is 7). Hence the 16-edges are disjoint cliques of size at most three. For m=7 the total distance is at least 18·21−4·3−2·6=354>49·48/7. A larger family would have a seven-member subfamily. For m=6, the maximum total distance allowed is 36·48/7<247, while its lower bound is 18·15−4·3−2·6=246; all 3 matching and all 6 clique edges are necessary. Thus there are two 16-triangles with a perfect 14-matching between them and all other cross distances 18. Order them as A1,A2,A3,B1,B2,B3, with matching Ai,Bi. The ordinary Gram of their differences from A1, in this order with A1 omitted, is
```
16  8  6 10  8
 8 16  6  8 10
 6  6 14  8  8
10  8  8 18 10
 8 10  8 10 18
```
Its determinant is 194400 ≡3 (mod 7). At Seidel rank 38 the original mod-7 Gram has rank ≤6 (6e6352fb); δ and g are orthogonal nonsingular vectors, since at s=30 their costs are (34,26) or (36,24). Every displayed difference is orthogonal to both: each Y has fixed ordinary pairings zero with δ and zero with g. The residual Gram rank is therefore at most 4, contradicting determinant 3. This proves at most **five** global receipts per physically usable (δ,g) at rank 38 (at most six without the rank condition).

For w=7 the possible costs are 14,16,18,20. Two incident 14-edges force the third to cost 20 (Fano angle ≤4), so two distinct Fano neighbors V,V' of Y have disjoint supports. Their intersections with Y each consist of three sites. The common support of Y−V and Y−V' is exactly the other four sites of Y and has angle four, hence is a signed Fano square with two positives and two negatives. Since Y has three positives, these two disjoint triples together contain one positive. Three neighbors would make the pairwise sum of three integer triple-positive counts always one, which is impossible. Thus degree in 14-edges is at most two.

At the 16-neighbors of Y, the mutual distances can only be 16 or 20 (14 and dot7 are excluded). Two mutual 16-edges inside this neighbor set do not automatically give a third 16-edge, so we justify the claimed group structure explicitly: if V1,V2 and V2,V3 are each at distance cost 16, the triples (Y,V1,V2) and (Y,V2,V3) give two matched-cube partners of f=Y−V2. The partners Y−V1 and Y−V3 must use opposite halves of f (same half forces V1=V3). Their only possible forms, up to common cube signs, are C1−C3 and C3−C2, with dot −8. This would make V1,V3 have squared distance 48, whereas it is ≤20. Hence every 16-neighbor has at most one 16-partner within this set. They split into singletons and pairs, with distinct groups having disjoint supports (cost 20). A singleton occupies two sites of Y. A paired group occupies at least three: if its two neighbors share the same two sites of Y, those are also all their mutual overlap (cost16), and the entire common eight-site cube of the two difference fields lies in the other eight sites of Y, with signs of Y. Such a cube has four positive sites, whereas Y has only three. Each paired group thus uses ≥3 sites; occupancies of different groups are disjoint. Ten sites cannot support seven neighbors, as even grouping seven as 2+2+2+1 requires ≥11 sites. So degree in 16-edges is at most six. Consequently
```
(502/63)m² ≥ sum of unordered squared distances ≥ 9m(m−1)−4m−6m.
```
It follows that m≤floor(1197/65)=18, with no rank or missing-type assumption.

These are prices on *actual* candidate pairs, not cumulative counts on unrelated shells. A cheap extra filter uses D_U. In the w=6 case every v outside U with deg_U(v)≤6 must lie in W (or z, but z has eight U neighbors); these vertices all belong to a common open neighborhood. An outside vertex of degree eight that is not one of z,W must see exactly two W and no S, so at most C(6,2)−e(W) such sites occur. For w=7, deg_U≤4 outside U forces membership in W (z sees at least six U). At a secondary positive x the exact equality is −2+a_g(x)+j_δ(x)=4+d_S(x)−d_W(x), where a_g is its same-shore degree and j_δ is its number of neighbors on either δ shore. Thus a_g+j_δ≥4 or ≥3 in the two layers. Both g signs need an actual eligible secondary positive. Summing the rank-38 bounds gives M30≤5·(# physical disjoint pairs passing the w=6 tests) and M29≤18·(# passing the w=7 tests), also taking the minimum with the actual number of eligible opposite signed (x,y) for each pair. No graph-wide shortage is asserted without a supply bound for these restricted axes.

Independent direct determinant evaluation: 194400 (residue 3 modulo 7).

