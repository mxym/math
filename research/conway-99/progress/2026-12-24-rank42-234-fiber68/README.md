# Packing the three-edge 234s over a single real 228

Zhang, Yongxian

Work on the selected rank-42 face [026/228/230](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c). In fact the arguments only use the physical field equations and the stated absences of raw 020, 121 and 337, and remain valid in a fixed extension with those absences. All vectors and all graph vertices below are actual, not residue averages. Write D=3I−A and d_x=D e_x. A charge-a field has sum −11a and satisfies Af=−4f−2a1. Thus D²=7D+2J and d_x·f=7f_x+2a. D_T abbreviates D1_T. Adding D columns and other eligible vectors preserves the same extension.

For every actual charge-two cost-28 field w the number of unit 234s with three positive edges and w=D_P−2g (P the six positives of g) is at most **68**. More sharply, choosing which endpoints are hit by any two of the three positive sites of w leaves **at most two** preimages. The previous packing bound for this single-w fiber was floor(C(71,3)/C(6,3))=2857. This is a necessary packing restriction, not a lower bound on this incidence and not an exclusion of the face.

The real [two-edge reflection](../2026-12-21-234-matching-reflections.md) already proves N₂≥3N₃ when there are no 337s. The [026/234 signed-edge bijection](../2026-12-24-026-fano-234-bad-six-matching.md) is also already known. We use them, not claim them anew.

## Three designated physical neighbors

For clarity, we derive the station shapes needed in the new bound. Every 234 used here has its positive set P a 3-edge matching, and each positive edge is capped by a negative. These facts also follow directly by reflecting a marked edge A₀ to the field D_{A₀}−g of norm 26. All such 026 fields are signed-unit here (a signed double forces a raw 121 or a cost below the minimum). All 234s are signed-unit here as well: a positive double translates to a raw charge-one field of cost at most 21, a negative double to charge three of cost at most 37; equality at any forbidden slot or a lower impossible cost excludes it (at cost 33 an upward-translated negative double would give a positive pivot). The real 228 w=D_P−2g has squared norm 198−42+136−264=28 and is signed-unit by the same site shift (a negative double gives cost at most 31, a positive double at most 15). Its three positives are independent: a positive edge would transfer to a raw 020.

On P, w=0. At an old negative x, w_x=2−d_P(x); at an old zero x, w_x=−d_P(x). Thus all old zeros touch at most one P site, and old negatives touch one to three. Their contact sum is 54 because a positive sees nine old negatives, and their pair contacts total 2 C(6,2)−3=27. Hence exactly one old negative touches three positives, 24 touch two, and three touch one. The last three, r₁,r₂,r₃, are precisely the positives of w. Every site touching two members of an old positive edge is its old negative cap.

Reflect in the endpoints W of any two of the three edges: g'=D_W−g has charge two and cost 34 since D_W²=88 and g·D_W=44, and it remains positive on W. Its other two positives are exactly the old negatives missing W. Since g' is unit, the triple contact cannot see three sites in W, for it would be doubled negative. The triple contact therefore meets each of the three groups once; no edge cap has a third contact. Consequently any old negative missing W is either the cap of the omitted edge E or one of the r_i touching E. There are just two such old negatives. Exactly one r_i therefore occurs per original edge. Let a_i be its unique neighbor in P, a different edge for each i. Each a_i is a zero of w, adjacent to r_i and to *neither* other r_j. The mates of a_i inside P miss all three r_j.

## The even eight and the common-pair cap

If two preimages have the same P they coincide: the other-vertices' multiplicities above force 25 of the 28 negatives from P, and only three singly incident sites may differ. A nonzero difference would be a neutral vector of squared norm at most six. This is impossible even without a shell classification: a nonzero integer −4 field of norm ≤6 has at most three unit positives (a double cannot occur by the eigen-equation or by a site shift), and at a negative vertex its negative neighbors minus positive neighbors must equal −4. Equivalently one may use the established universal minimum 14 for a nonzero neutral field. More directly, given *w* and P, g=(D_P−w)/2 is already unique.

For two distinct preimages P,Q of the same w, D(1_P−1_Q)=2(g−h). On S=P△Q this forces even outside degrees and odd inside degrees, modulo two. Write s=|S|, e=e(S). Counting common-neighbor slots of pairs from S yields
```
 7s−e ≤ sum_out C(d_S,2)
      = s(s−1)−e−sum_in C(d_S,2).
```
Indeed C(h,2)≥h/2 for each even outside h, while the total outside degree is 14s−2e. Thus s≥8, or |P∩Q|≤2. In the equality s=8 all internal degrees are at most one and odd, hence S induces exactly four disjoint edges; every outside contact is 0 or 2.

Fix r₁,r₂ and their two choices a,b. Suppose three distinct preimages share these choices. Their other selected edges cannot share *any* further vertex. In preimage i write A_i and B_i for the occupied mates of a and b, respectively, and C_i={c_i,d_i} for the remaining positive edge, with c_i adjacent to r₃. Each pair of preimages shares precisely a,b. In its 8-point difference, C_i and C_j are already two whole matched edges. The other four points A_i,B_i,A_j,B_j must form a perfect matching across the two indices: either the two like labels are joined (parallel), or the two opposite labels are (crossed). There are no other edges between the exclusive sets. The graph on the A_i sits in the neighborhood matching of a, and the graph on the B_i in the matching of b; hence the parallel index pairs form a matching. If i,j were parallel and k a third index, their incidences with k must both be crossed. The adjacent A_i,A_j would then have common neighbors a and B_k, impossible. Thus all three index pairs are crossed.

It follows that C={a,b,A₁,B₁,A₂,B₂,A₃,B₃} is exactly a cubic eight-vertex graph (the cube); it is anticomplete to R=C₁∪C₂∪C₃, which consists of three separate edges. The positive w-site r=r₃ misses C and meets R three times. The integer field
```
 f=g₁+g₂+g₃+2w−D_{ {a,b} }−D_R−d_r
   =(D_C−D_R−2d_r+w)/2
```
has charge one. The identity follows by summing 2g_i=D_{P_i}−w; it does not divide an arbitrary residue by two. The exact products are D_C²=128, D_R²=156, D_C·D_R=96, (D_C−D_R)·d_r=25, (D_C−D_R)·w=8 and d_r·w=11. Hence
```
            4f²=92+92+28−100+16−44=84,
```
a forbidden raw 121. This proves the claimed per-pair cap two. The cubic obstruction specifically uses actual site vectors, not merely a ternary distance code.

## The price per 228

Let A_i be the six zero neighbors and Q_i the eight negative neighbors of r_i, from the row at an independent positive 228 site. Use only choices in A_i not adjacent to another r_j. If the A_i overlap then some coordinate has at most five choices. Together with a second coordinate's six choices and the cap two this gives at most 60 preimages.

Otherwise the A_i are pairwise disjoint. The two common neighbors for each r_i,r_j must both be negative. For i≠j put u_ij=e(A_i,A_j), and count e(Q_i,Q_j) as ordered from the first set to the second if the sets overlap. Every member of A_i has two common neighbors with r_j, so e(A_i,Q_j)=12−u_ij. Since A³=13A−12I+26J, the 26 three-step walks between r_i and r_j give
```
             e(Q_i,Q_j)=2+u_ij.
```
A negative site x of w has induced negative degree k_x, its number of positive neighbors. There are 12 negative edges since sum k_x=24. All six positive-pair witnesses are negative, so sum_x C(k_x,2)=6. On each negative edge xy, k_x,k_y≥1, and their common positive labels number at most one by λ=1. Consequently
```
 sum_edges k_x k_y
    = 12 + sum_x k_x(k_x−1) + sum_edges(k_x−1)(k_y−1) ≥24;
 sum_(i<j) e(Q_i,Q_j) ≥24−12=12.
```
Thus sum u_ij≥6. Endpoints selected for two distinct r_i,r_j lie on different matched edges of P and cannot be adjacent. Summing the two-preimage bound over all three coordinate pairs gives 3N≤2(3·36−6)=204, so N≤68.

## Local 026 forest and the 230 comparison

For a real 026, form the uncolored bipartite graph whose two parts are the induced matching edges of its two 13-site sign shores. Join two edges if all four cross adjacencies are absent. Distinguished positive edge E transfers via g=D_E−u; its other four positives are precisely old negatives missing E, so degree j of E is equivalent to 1+j positive edges of g. If degree j=2, the two opposite edges F,G and E are its matching. Transfer at F in the *opposite* signed field gives g'=D_F+u=D_{F∪E}−g. Its two positives beyond E,F are G's cap and the single r_i incident with G. These are nonadjacent: their common endpoint p on G already uses the other endpoint of G as the unique common neighbor on the edge from p to the cap. Thus g' has exactly two edges, i.e. F has degree one. The same is true for G, for either sign. Each real bipartite graph is therefore a union of isolated sites, isolated edges and three-vertex paths. Summing this known reflection at the field level alone would give only N₂≥3N₃, not the per-026 structure or the per-228 inverse cap above.

As an independent mass comparison on this face, the known 022/230 edge transfer gives at least G230−2G022 genuinely independent four-positive 230s (every 022 orientation has at most two positive edges). The 80-row native ledger expresses this difference as 1300+48B+4S−20M+2A+D, using the [literal mass conventions](https://github.com/mxym/math/commit/fc837b07ca5922ebd80070b1415256c9a86db73e). This is 1304/1280 for (M,S)=(0,1)/(1,0) at N=412 and 1360/1336 for (2,1)/(3,0) at N=524. These are lower bounds, not a geometric contradiction; the new cap 68 is also not claimed to bind the aggregate capacity at these four endpoints.

Run `python3 -I verify.py` for the physical arithmetic and `python3 -I verify.py rank42-one-fano-rich.tar.gz` for the additional literal harmonic mass replay on the [pinned source archive](https://github.com/mxym/math/tree/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich).
