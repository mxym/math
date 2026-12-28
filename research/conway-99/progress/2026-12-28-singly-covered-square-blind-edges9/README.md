# A singly covered square has at most nine totally blind edges, in every rank

Zhang, Yongxian

Let S be an induced square in an SRG(99,14,1,2). Let its four edge caps be the third points of the four edge triangles. Suppose exactly one opposite pair of caps is adjacent; call that pair L and the other pair U. Let W miss all eight pinned sites, excluding the sites themselves. Then **e(W) ≤ 9**. No sign-support, nativity or rank hypothesis is required. The former Schur bound was ten. We do not assert that nine occurs.

## Pinned facts and the short list

Write D=3I−A, d_i=D e_i, D_T=D 1_T. These are integral fields satisfying AX=−4X−2q 1 at charge q, with sum −11q. The ones vector has charge −9; d_i has charge 1 and norm 23. Distinct stations have dot 2−7A_ij and d_i·X=7X_i+2q. A nonzero neutral integral field of norm fourteen is a unit Fano; the unit charge-one, norm-23 (true 123) fields have at most one positive edge. A nonunit raw 123 needs separate treatment, supplied below. These are the [short-shell rigidity facts](../2026-12-22-physical-nongrid-square-and-339-residual-stock.md), not hypotheses on a list of allowable field types. We recall the small verifications needed for the charge-one statement below.

Write n=|W| and e=e(W). The [eight-site Schur and cap-count bounds](../2026-12-22-native125-square-inverses/) imply n≤16 and 2e≤3n−2n²/19. Thus the only layers permitting e≥10 are e=10 and n=11,…,16.

For n=11,…,14 consider Y=D_W−4D_S−3D_L−2D_U−2 1. The charges are respectively 3,4,5,6 and the squared norms are respectively 25,32,43,58, all strictly below 11q. For n=15 use Y=D_W−4D_S−4D_L−2D_U−2 1. It has charge 5, norm 57, and takes value −2 on both members of L. Those two values already give four units in ΣY_i(Y_i+1)=57−55=2. Contradiction in each case.

## The last layer forces a third negative edge

For n=16,e=10 define
~~~
F = D_W − 5 D_S − 4 D_L − 3 D_U − 2 1,
H = −D_W + 4 D_S + 3 D_L + 2 D_U + 1.
~~~
They have (charge, squared norm) (0,14) and (1,23). On S each field is zero; F takes 0 on L and −1 on U, and H takes −1 on all four caps.

In the sixteen-site equality case no site sees all four caps. To see this directly, B comprises the 51 sites missing S, outside the eight anchors. Four caps have a total of 42 incidences with B, and at most seven B-witnesses to unordered cap pairs counted with multiplicity: for adjacent *sides* subtract their shared corner from each of the four codegrees of two, and opposite cap pairs have codegrees one and two. Since |B outside W|=35, the excess from multiple hits is exactly 42−35=7. It equals its maximal pair budget. Therefore all seven cap-pair slots left after the four corners are used in B, and no member of B hits three or more caps (a triple would contribute three pairs but excess only two). No private site can see even two caps since no cap-pair slots remain. A corner sees two caps and a cap sees at most one. This proves the claim and rules out H=d_z: that station would have to see all four caps.

No coordinate of H is less than −1. In fact at a value h≤−2, H+d_i has charge 2 and norm 50+14h≤22, below the mass 22 unless h=−2. At equality it must be a negative indicator, but its value at i is 1. At a value h≥2, H−d_i is neutral of norm 42−14h. Thus h=3 is the station case already excluded; h=2 gives H=d_i+F' for a genuine signed Fano F' taking −1 at i. F and F' are indeed unit at norm 14: any coordinate of magnitude at least two translates by its signed station to absolute charge one of norm at most 9, below mass 11. Their two shores have seven sites apiece, both independent, and in each shore any pair has both its physical common neighbors in the opposite shore. This follows by counting: each of seven negatives must see at least four positives; their pairs of positive neighbors already use 7·6=42, the entire 2·binom(7,2) budget. The same argument reverses signs.

On W we have F(w)=1−deg_W(w) and H(w)=deg_W(w)−2. Thus every degree is one or two, and the total of 20 over 16 sites gives twelve leaves and four degree-two sites. At most eight leaves attach to a degree-two site, leaving at least two separate K2 components made of leaves. Each leaf takes H=−1. Together with the edge on L this already supplies three distinct negative edges of H. A genuine unit 123 cannot do so: its positive-edge count is at most one ([elementary proof](../2026-12-22-physical-nongrid-square-and-339-residual-stock.md)), and its negative-edge count is one more, by summing the signed eigen-equation over its six positives and seventeen negatives.

Finally H=d_i+F' is also impossible. Since i is negative in F', four of its fourteen neighbors are positive in F', ten are zero and none is negative. In the seven-pair link of i the four positives must be paired to zeros, giving exactly three zero-zero edges. The H-negative sites are precisely the ten zero neighbors and the other six F'-negatives; no zero neighbor of i is adjacent to one of those six. Indeed every exterior Fano station sees at most one negative (pairs already have their two common neighbors in the Fano). The six are independent. Hence **every H-negative edge has i as cap**. In particular i is the unique common neighbor of the two linked caps L. By the equality accounting above i is a B point seeing exactly L and neither member of U, and it is not in W. Writing t=|N(i)∩W| gives H_i=t−5=2, F_i=6−t=−1.

Now F+H=−D_(S∪L∪U)−1 has norm 37, from the thirteen edges on the eight anchors. Thus F·H=0, forcing F·F'=7. This is impossible for two signed Fanos: F−F' would be a neutral field of norm fourteen, hence a unit Fano as well. All contacts of F,F' have aligned signs, and there are exactly seven such sites. At least four are on one common shore and at most three on the other. For each pair of the four vertices, both its physical common neighbors must be on the opposite common shore, by the Fano pair property for each field. This gives four subsets of at most three elements with pairwise intersection size two. At most one subset can have size three, and the remaining at least three two-element sets must be identical. Their pair would have at least three common neighbors. This last contradiction completes the all-rank proof.

**Independent rank-38 shortcut.** F is an integral combination of the native stations and the ones vector, and is a neutral norm-fourteen field. This already contradicts the identically zero original-221 coefficient C014 in rank 38, as cold-reconstructed in the [native cross-125 proof](https://github.com/mxym/math/commit/17efb8e54aedee6148b2af3b88ddc12cd8e59095).

**Actual full-graph prices.** With the notation of the [nineteen-edge bound](https://github.com/mxym/math/commit/a0f9ed16868b50e7336e280ed7590a6f748454b2), for all ranks we have R≤19 S0+9 S1+5 S2=39501−30Π+6 S2, or R≤37422−27Π+5 S2+X19. Each non-grid c=2 square may still save one. Neither bound presumes that every possible edge admits a reflection. Run `python3 -IB verify.py` for the five strict exclusions, short-field Gram replay, and Fano contact audit.
