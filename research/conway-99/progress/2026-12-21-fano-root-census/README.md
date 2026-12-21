# Rooted Fano incidence variance: unconditional rank-38 G337 at most 162164

Zhang, Yongxian

The finite per-vertex Fano incidence census below and the two-source inverse proof hold at every rank. Their combination with the existing unrestricted 138-coordinate physical chart and six ordered Fano types gives the exact global ceiling **G337≤162164 at rank 38**, without any absence, symmetry or negative-triangle premise. This improves the preceding 162777, not a construction or exclusion of a graph.

Use the actual Fano intersections and nonedge occupancies from the [Fano nonedge occupancies](../2026-12-21-fano-nonedge-337/README.md). Ordinary Fano representatives have norm squared 14, eigenvalue −4 and opposite independent shores of seven; supported same-sign pairs have exactly two common neighbors on the opposite shore. Global z variables count ordered line pairs of type (0,4,0),(0,4,2),(1,1,3),(2,2,2),(4,4,0),(4,4,2), where the middle coordinate is the number of common support sites. The (0,4,2) type is already known impossible. Do not divide actual populations by a number of marked extensions.

## Local signatures

Pin one physical vertex x. Let t count Fano lines through it and orient them with x positive. Products across these representatives are then **0,1,2,4**: nonzero pairings have only aligned common sites, hence positive sign at x fixes the sign of the product. Let o,k,b denote the counts of unordered pairs through x of products 0,2,4, respectively. The residual number of product-one pairs is C(t,2)−o−k−b. Put h for those k whose second (opposite-sign) shared site is nonadjacent to x.

For each of the 84 nonneighbors y record a=#lines containing y positively, c=#containing it negatively. Let v_ac count this type. The previous square bound gives a≤3, and the preceding nonedge lemma gives c≤2. Their first and second counts are
    Σv=84, Σa v=6t, Σc v=3t, Σac v=2o, ΣC(a,2)v=b, ΣC(c,2)v≤o+h.
Indeed an orthogonal pair has just the four sign cells each of size one. Relative to x exactly two other sites are sign-incompatible across the two lines, both nonadjacent, and the remaining common site is opposite to x on both lines, not necessarily nonadjacent. An angle-four pair shares exactly one square with x and one additional positive; the two shared negatives are adjacent to x. These are the only ways to duplicate a positive at a nonneighbor or an opposite pair's aligned negative there. In particular t≤42 from a≤3.

For each y adjacent to x let d be its number of incident Fano lines through x, all negative at y, and count the 14 neighbors by e_d. The SRG edge xy lies on twelve squares: each of the twelve neighbors of x other than y and their triangle cap defines one, by the second common neighbor. Each Fano using xy occupies exactly three of these squares (its three other negative neighbors of x), with multiplicity at most three for each square. Hence 0≤d≤12. In particular
    Σe=14, Σd e=4t,
    ΣC(d,2)e+ΣC(c,2)v=2b+k+o.
The last left side counts all common negative sites relative to x: every product-four pair gives two, every product-two or orthogonal pair exactly one. If d lines use a fixed xy, their number of mutual angle-four pairs is the sum of C(s,2) over its twelve squares, with 0≤s≤3 and Σs=3d. It is at least max(0,3d−12,6d−36) by the integer inequalities C(s,2)≥s−1 and ≥2s−3. Summing over the neighbors gives the further inequality
    2b≥Σ max(0,3d−12,6d−36)e_d.
Each angle-four pair containing x has been counted at its two common neighbors of x on the square.

One also has 52t−5t²+8k+24b−8o≥0. To see this, sum the oriented t fields in a vector F. It has norm squared 14t+2(C(t,2)−o+k+3b). Project onto the centered station d_x+1/9 at x, with d_x=3e_x−Ae_x. Its squared length is 23−121/99=196/9 and F·d_x=7t. Cauchy–Schwarz proves the claim. Only the displayed elementary local restrictions and nonnegativity receive positive or signed weights in the certificates; in particular the optional clique bounds present in the common row generator receive zero weights.

## Exact dual for the rooted integer t, and global chart

There are 43 cases t=0,…,42. At every root the following scalar product is nonnegative, in the order (1,t,C(t,2),o,k,b,h):
    (5094423,1996692,−635626,2650336,0,590332,1631484).
The verifier uses the same row multiplied by 500000. In each case fvar-cut.json stores signed integer multipliers on equalities and nonnegative integer multipliers on inequalities. The parser subtracts their exact linear combination from the row. For any residual negative coefficient use bounds 0≤o,k,b,h≤C(t,2), v≤84, e≤14. The remaining rational/integer lower bound is nonnegative in all 43 cases; the minimum is exactly zero. No integrality of the v or e histograms beyond these derived counts is imposed in the dual.

Sum over x. The count of sites is 99; Σt=7G014; ΣC(t,2) is half the sum of the ordered z's weighted by their physical intersection sizes; Σo=2(z01+z02), Σk=z2, Σb=2(z40+z42). The two-source proof included in `replay.tar.gz` as `reciprocal-two.md` gives Σh≤2N018 (each unordered source has two sites, but at most two sources above each oriented actual 018, and each unordered source induces both signs). The coefficient of h is nonnegative, so this substitution gives a necessary rank-free inequality. Unlike an aggregate first-moment estimate, the cut uses the integer t separately at each physical site.

Finally, run python3 verify.py public-rank38-atlas.json.gz published-unrestricted-colored-cover/replay.tar.gz published-six-type-convex/replay.tar.gz (the last two may instead be the unmodified certificates.json.gz inputs). Python standard library only, no separate solver or private inputs. 87 nonnegative and 63 equality coefficients yield the unrestricted rank38 inequality
    G337 ≤ 352184238747194751105221151463 / 2171772910566587306925738 < 162165.
Earlier public row names and canonical file digests are checked in the script; the unrestricted proof uses only the unrestricted entries of the colored-cover pool. The other nonedge inequality in the global certificate is the older count 63n≤4158+2m4+6m0+3N018/2 (unordered pair counts m), from a−C(a,2)+c−C(c,2)−ac≤1 summed over nonedges. Keeping its earlier weaker inverse price is harmless.

Extract `replay.tar.gz`, SHA-256 `738230209aeab7cf2c4f1dbef44cd41674b64acb89a7d0f22af4aa7656dc433a`, and run its checker in `fano-root-census/`.
