# Actual high components in equal-residue 337 boxes

Zhang, Yongxian

**Scope and units.** At original rank 38 write B for the number of actual positive-charge 337 fields. Each has coordinate sum −33, squared norm 37, two positive stations, and 35 negative stations. Split by its corrected directed residue u of norm 5 in the original minus six-space over F7; there are K=16,856 bins. Inside a bin two distinct fields have half squared distance r in {14,21,28,35} (fcf4fe8f). Fix ANY maximal vertex-disjoint matching of physical pairs with r=14 or 21 inside the bins, of size L. Delete its endpoints; it suffices that the remaining N=B−2L fields have no such pairs. All counts below refer to this remaining set unless explicitly stated otherwise. The residual vertices in any bin form a complete graph with edges colored by r=28 (count E) or r=35 (count H). These are unordered **actual pairs**, not shell cardinalities. In particular E+H≥β(N,K), where β(n,k)=k C(floor(n/k),2)+(n mod k)floor(n/k).

**Subsets, not just whole bins.** For m vertices in a bin and e of their r=35 edges, put S=Σ(b+1/3). The m equal norms are 26 and the off-diagonal inner products are −2 and −9, so

    ||S||² = 2m(14−m)−14e.

If 3 does not divide m, shifting every coordinate by ±1/3 makes an integral field of charge ±3 and adds exactly 11 to the norm, hence ||S||²≥22 by its absolute sum 33. If m is 3,6,9 or 12, S is neutral integral of nonzero corrected residue mu, so ||S||²≥14. Here the scalar correction 1+9d_s lies in the radical for this class, as in e1f60724. Use also e≤C(m,2). The resulting bounds are:

    m     0 1 2 3 4 5 6 7 8 9 10 11 12 13
    e ≤   0 0 1 3 4 4 5 5 5 5  4  3  2  0 .

No subset of size 14 is possible (zero maximum squared norm before the positive charge integrality correction), so no larger subset is possible. These are upper bounds, not claims of attainability. In particular H≤5K=84,280 in the residual set. Every connected component of the r=35 graph has at most six vertices (a connected seven-vertex subtree would require six edges). A component with a cycle has at most four: in a connected component of size at least five, extend a shortest cycle to five vertices if it is shorter than five; if its length is at least five use the cycle itself, whose size is at most six. Either violates the table. The cyclic possibilities are therefore precisely a triangle, triangle with one pendant, or square as necessary shapes; a diamond is excluded already on four vertices. At most one component per bin contains a cycle: select two short disjoint cycles, giving 6,7 or 8 vertices and at least as many high edges. At most one component in a bin is a six-vertex tree, since two such trees would have at least ten high edges.

In fact every vertex has degree at most four. Five high neighbors would induce a six-vertex star with exactly five edges and mutually r=28 leaves. Its S=Σb+2 has norm 26; for the center b0, b0·S=−66+37+5·2=−19. Thus S+b0 would be an integral charge-three field of norm 25, below its absolute sum 33. This also excludes the five-leaf star in bins containing additional fields.

**Cycle and tree payments.** Each triangle of high edges gives g=1+Σb, a signed true neutral 024: its squared norm is 24, and a double station shift would give charge-one cost at most 19. Its residue is 3u, identifying the bin. On the triangle b·g=8, while at any other remaining field x in that bin one has x·g≤−33+3·9=−6. Thus distinct high triangles use distinct signed 024 fields, even in bins not originally empty of low pairs. Write T for the number of isolated triangle components, A for triangles with a pendant and C for square components, so T+A≤N024.

For any four vertices carrying four high edges (an entire square or a triangle with a pendant), f=1+Σb is integral of charge 3 and norm 35. It is a true 335: if a coordinate is at least +2, subtract its station field to obtain charge 2 of norm at most 18; if at most −2, add the station field to obtain charge 4 of norm at most 42. Both contradict the established general charge minima. Its corrected residue is 4u, again identifying the source bin. At a source vertex whose internal high degree is j, b·f=31−7j≥10; at every external remaining vertex of that same bin, x·f≤−33+4·9=3. This recovers the four original fields uniquely, with no multiplicity for cycle orientation or roots. Hence A+C≤B335 where B335 is the graph-wide actual positive-charge true-335 count. Every distinct C4 of the high graph is exactly one of these square components.

For any six-tree, the neutral integral S=2+Σb has squared norm 26 and corrected residue 6u=−u. If unit it pays one signed 026; if nonunit, translating either choice of double sign gives a charge-one norm-21 field, necessarily a true 121, whose corrected residue identifies u up to sign. See e1f60724 for the station-shift proof. There is at most one such tree per bin, so their number D≤N026+2V121, with V121 the whole-graph positive-charge actual count (not a per-sector average). All these injections use entire connected components or distinguished outputs, not arbitrary overlapping six-subsets.

**Whole-graph inequalities.** By exact forest component counting, a tree of size s≤5 satisfies 5e≤4s, a six-tree 5e=4s+1, and the three cyclic shapes contribute excess 3,4,4 respectively. Thus

    5H ≤ 4N + D + 3T + 4A + 4C
       ≤ 4N + N026 + 2V121 + 3N024 + 4B335.
    E ≥ β(N,K)−min(5K, floor((4N+N026+2V121+3N024+4B335)/5)).

An independent useful integer cut is E≥3N−9K−B335. Indeed in each bin of size m the table gives E_bin≥3m−9, except at m=4,e=4 (shortfall one), which pays the distinct 335 established above. One also has E≥2N−5K−N024−B335: the only exceptions are m=3,e=3 and m=4,e=4. The two cuts apply to the original weighted F=3E28+2E42+E56 at N=B even before deletion: use the general energy bound e1f60724 for other m; at m=4,F=2 the charge-three sum still has norm 35 and its residue identifies its entire four-element bin, regardless of which edges were low. At m=3,F=0 the triangle proof applies. These are additional rows, not additive bounds.

For an explicit nonasymptotic threshold, if B=100,000 and L≤15,000, then N≥70,000 and at least 58,296−B335 distinct native r=28 residual pairs are forced by the first cut. With B335=0 this is larger than the unrestricted 4N−235,984 bound (44,016 at N=70,000). If L is larger, there already exist more than 15,000 **disjoint actual** original r=14/21 pairs; no stock is assumed absent for this dichotomy. At the different control L=0,N=B=100,000 the earlier energy/026/121 bound can be stronger than the component estimate: take their maximum, never their sum. These restrictions are not a whole-rank contradiction.

Alternatively, writing d_x for high degree and counting two-step paths gives

    β(2H,N) ≤ Σ_x C(d_x,2) ≤ 3(T+A)+E+2C ≤ 3N024+E+2B335 .

A high adjacent pair has at most one shared high neighbor and its total wedge charge is three per triangle. For a low (r=28) pair with c shared high neighbors, c≤1+C(c,2); the sum of the C(c,2) over low pairs counts each true square twice and nothing else. For N=0 interpret the left-hand side as zero.
