# A triangle-free 35-site support for seven minus-four fields has at least 117 edges

Zhang, Yongxian

Let S be any 35 vertices of a hypothetical SRG(99,14,1,2) supporting seven linearly independent real eigenfields of eigenvalue −4. If B, the graph induced on S, is triangle-free, then B has at least 117 edges. No rank, residue, symmetry or Fano hypothesis is imposed. The general 35-site [edge-minus-triangle bound and its 115 endpoint](https://github.com/mxym/math/commit/8267d12a57c72d8e3e551a1b1da9f563be211a97) reduces the new assertion to excluding e=116.

## A genuine neighbourhood test on all moment and edge populations

At a vertex v of degree d write F=Σ_{w~v}d_w, let c_v be the number of squares through v, and let s_v=choose(d,2)−c_v. Because B is triangle-free and a nonedge has at most two common neighbours, s_v counts pairs in N(v) with no second common neighbour; on the set N(v) they form an ordinary simple graph. Call it the missing-pair graph at v. Write R for the graph joining distinct vertices with exactly one common B-neighbour. Its edges are nonedges of B. Then n_v:=deg_R(v)=F−d−2c_v, and c_v+n_v≤34−d since each square through v gives its own distinct opposite vertex. Globally R has r=(M−2e)/2−4c edges, where M=Σd² and c is the number of squares, and Σs_v=r.

At a B-edge vw let l_{vw} be the number of squares on the edge. In the missing-pair graph at v the degree of the neighbour w is d_v−1−l_{vw}. Define h_{vw}=min(d_v,d_w)−1−l_{vw}≥0. Thus this missing degree is (d_v−d_w)_+ + h_{vw} at v, and the analogous number at w. In particular
```
2r = Σ_edges |d_v−d_w| + 2Σ_edges h_{vw}.
```
The symmetric integer h is a physical quantity of an edge, not a separate slack chosen at each end.

Use the [integer two-sided four-walk test](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) at 35/7 and the published 35-site degree-mixing/odd-cut check linked above, now at e=116,T=0. Starting with 205 moment rows it leaves 113 candidate degree histograms counted with their moment rows, 52 passing the edge-walk range, 20 degree mixing arrays, and 14 after the odd-cut price. These are rebuilt, not assumed to be embeddings. Delete an actual vertex v. At least six independent −4 fields vanish at v and remain supported on 34 vertices. The remaining invariants are e′=116−d, M′=M−d²−2F+d, c′=c−c_v and the new degree histogram decreases each neighbour degree by one. For the degrees of the 14 rows, the 34/6 two-shore test has 3,358 permissive quadruples; retain only compatible rows and valid 34-site degree threshold and parity cuts. Enumerate the actual neighbour counts by degree, s_v, and all multiset assignments of missing degrees to those neighbours. Require a graphical missing degree sequence (Erdős–Gallai) and impose equality of the global number of directed (d_v,d_w,l_{vw}) incidences at each of the two degree classes. Also preserve the candidate exact range of ΣF² and the actual totals of each degree and edge class and of Σs_v. These are necessary graph constraints. Five of the 14 boards have strict integer prices and four lack even one necessary center class. Full sizes in order: 11,45,11,45,144,15,70,15,17,18,13,66,19,13 allowable local center types. The last nine are impossible. The first five all have thirteen low vertices L (degree six) and twenty-two high vertices H (degree seven).

Write X for the number of edges between L and H. Let r_i=# high neighbours of i∈L; a_j=# low neighbours of j∈H (not the previously defined global count r). The five surviving boards impose:
```
X       50         48         42         40         38
Σ h      0          1          0          1          2
Σ r_i²+Σ a_j²  [312,326]  [288,292]  [220,258]  [200,226]  [182,192]
```
The square range follows directly from F_i=36+r_i and F_j=49−a_j. In particular Σr_i=Σa_j=X.

## The physical defect relation

In characteristic two, B²=D+R with D the diagonal odd-degree indicator. Therefore B commutes with D+R, an exact equality examined at individual adjacent and nonadjacent pairs. The formulas above give, for low i, 2s_i=Σ_{e∋i}h_e and deg_R(i)=r_i+Σh_e; for high j, 2s_j=a_j+Σh_e and deg_R(j)=Σh_e. Call a high vertex clean if its incident h sum is zero. It has no R neighbour. In particular at a clean high w and ANY high y, commutation says w is adjacent to an even number of R-neighbours of y. At a clean high w and a low p it says
```
#(B-neighbours of w that are R-neighbours of p) ≡ B_wp (mod 2).
```
These facts are valid regardless of whether w and the other specified vertex are adjacent in B.

**No defective edge (X=50 or 42).** R lies entirely on L. Every high j has an even number a_j of low neighbours; its star's missing-pair graph is a perfect matching on those low neighbours, with high neighbours isolated. In particular the a_j=2 sites give distinct edges ij of R (the missing pair has only one common neighbour). Since all highs are clean, commutation says R(e_i+e_j)=e_i+e_j in the binary low coordinates. Thus i,j have identical closed neighbourhoods in R. Partition L by identical closed R-neighbourhood. Each class is a clique in R; two classes are wholly joined or disjoint. All members of a class of size m have the same r_i=d (their R degree). No pair among them has a common B-neighbour in L: every R-edge has its unique common neighbour in H since low missing-pair graphs are empty. In B the m vertices have disjoint low-neighbour sets, each of size 6−d, and none is a fellow member or an outside R-neighbour of the clique. Hence m≤d+1 and m(6−d)≤12−d. Between two different classes there can be at most min(m,m′) low B-edges and none if the classes are R-joined. Also the number of high sites with a_j=2 cannot exceed Σ choose(m,2). The exact tiny checker enumerates all low and even high degree populations in the displayed square interval, then all partitions of each equal-d group with the stated class bounds and all weighted quotient graphs completing degree d−m+1. Of 16 (X=50) and 759 (X=42) degree inventories, respectively zero and two proposed partitions survive the a=2 edge price; no quotient survives. No R-twin labeling assumption is imposed.

**One unit (X=48 or 40).** The only defective edge has h=1 and both ends x,y must be high because the total h at each low is even. At x the star's missing-pair graph is a perfect matching on its low neighbours together with y, with all other high neighbours isolated. Thus R-neighbour of y is a low p adjacent to x. Similarly R-neighbour of x is a low q adjacent to y. The two flags p,q are distinct, since B is triangle-free. No clean high can be adjacent to either flag by the high-high commutation equation. Consequently p has exactly one high B-neighbour x, being nonadjacent to its R-neighbour y; and deg_R(p)=r_p=1. The high-low commutation equation then prevents any clean high from being adjacent to y; similarly none neighbours x. Each of x,y has exactly one high neighbour (each other), so six low neighbours. But 2s_x=a_x+1 requires an odd number. Contradiction.

**Two units (X=38).** The displayed squared-moment interval suffices for these three elementary inventory facts, checked by direct nonnegative count sums with Σr_i=Σa_j=38:
* When all a_j are even there are at most three lows with r_i≤2.
* When exactly two a_j are odd, every a_j≤3 and at most one low has r_i=1.
* When four a_j are odd, at most two of them are ≥3.
There are just 4,9,17 such degree inventories, respectively.

If a single edge xy carries h=2, no endpoint can be low: a simple graph cannot have a single vertex of degree two and every other degree zero. At high x the missing degrees are 2 at y and 1 at every low neighbour, so y is R-related to two distinct low neighbours of x. Similarly x is R-related to two distinct low neighbours of y, disjoint from the first pair by triangle-freeness. Any clean high sees either both or neither of the two R-neighbours of y. Those two lows already share x as a B-neighbour; at most one further vertex can neighbour both. Neither is adjacent to y, so both have r_i≤2, likewise the other pair. All a_j even here: four such low vertices are forbidden.

Otherwise distinct edges each carry one unit. A low endpoint must be their common center because every low incident sum is even. If the center is low then its two high neighbours x,y form a missing pair, hence are each the other's unique R-neighbour. No clean high can be adjacent to x or y, and x,y are nonadjacent. They would have seven low neighbours, contradicting the two-odd inventory.

If both edges meet at high y, with high ends x,z, the missing-pair graph at y matches the low neighbours and x,z. If x,z are matched to each other they are unique R-neighbours of one another. No clean high is then adjacent to either; their only high B-neighbour is y, inconsistent with a_x,a_z odd. Otherwise each of x,z is matched at y to a distinct low neighbour of y, its unique R-neighbour. The two flags cannot be adjacent to any clean high, nor to x or z (both adjacent to y, triangle-free). Thus both have sole high neighbour y, contradicting the two-odd inventory.

Finally let the two h=1 edges be disjoint high edges, with four bad high endpoints. Each end x has exactly one R-neighbour p, a low vertex adjacent to x's partner. No clean high neighbours p; within either of the two bad edges p meets at most one endpoint (triangle-free). Thus r_p≤2 and deg_R(p)=r_p≤2. For each clean high w, B_wp=0, so its number of neighbours among N_R(p) is even. If p has one R-neighbour x, w cannot neighbour x. If it has two x,x′, every clean high adjacent to x must be adjacent to x′ too. At most two vertices can neighbour both. Hence each bad high x has at most two clean high neighbours. It has at most two bad high neighbours, since it cannot be adjacent to both ends of the other bad edge. All four bad highs then have a_x≥3, and all four are odd, contradicting the last inventory. These exhaust the two-unit possibilities.

This closes the 116-edge triangle-free layer for all ranks. It does not exclude 117 edges without triangles in general, any rank as a whole, or the Conway graph. Run `python3 -I -B verify.py PATH_TO_SIXMODE PATH_TO_115_MIX` with the two previously published verifier directories (six-mode link above and the 115-endpoint link above). NumPy is used only for exact small matrix pricing; no numerical solver is needed.