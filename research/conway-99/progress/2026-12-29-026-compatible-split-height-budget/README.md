# True norm-26 owners: five private sites, two measured shores, and an exceptional-height budget

Zhang, Yongxian

Let h be an oriented signed-unit neutral field of squared norm 26 in an SRG(99,14,1,2); there are thirteen sites on each shore P and M. Let e count edges on **one** shore, W the sum of binomial(degree,2) over *both* shore graphs. A splitting is an unordered pair of actual signed 018 fields h/2 ± p. For a set of such splits whose two companions p_i+p_j and p_i−p_j are both signed-unit at every pair, its size n is at most **21−5e−W**. This assertion needs no angle bound or rank hypothesis. If also |p_i·p_j| is 1/2 or 3/2 at every pair, one has the stronger table:

|e|0|1|2|3|4|
|---|---:|---:|---:|---:|---:|
|all ranks, every palette|9|9|9|6|1|
|both shores matchings, every internal edge capped on the other shore|9|8|8|6|1|

On the second row an e=0 owner actually admitting nine retained splits has **at least 24 unordered V pairs** (absolute midpoint product 3/2); eight splits on an e=1 or 2 owner cost at least 4 or 13 V pairs. These are ceilings and debits, not realizations. The second row applies in particular in the absence of genuine 337, by [the physical cap transport](../2026-12-20-unit-26-37-transport.md).

**Private sites and height.** For each split, both daughters have different signs on exactly five sites off supp(h), and their support on h consists of singleton ownership. Of the five private sites two have one sign and three the other. To see the 2:3 split without a palette assumption, put w=2p, cost 46. Four same-sign doubles P' of w would be independent, lying in one daughter shore. With station columns d_i the charge-four field Σd_i−w has cost 50 but equals +1 at these four vertices; its defect 50−44=6 cannot pay the eight units there. This is the [all-rank five-exterior-site argument](../2026-12-26-all-rank-empty-double-026/README.md). Two private pools are disjoint under the unit-companion assumption. At each external point z the height j(z) is the number of neighbors on either shore of h; 0≤j≤7 and the two counts agree. Within a private pool G of one split, independence of each daughter's shores assigns all j neighbors on P to the daughter with opposite private sign, and likewise on M. Each private point has exactly four neighbors on its opposite daughter shore, hence j(z)=4−deg_G(z). Thus G is a subgraph of K2,3, not the complete graph (codegree two). At least one vertex on its three-point side has degree at most one, so each pool pays for a distinct j≥3.

The cross graph from P to M has 52+2e edges, a site of internal degree d having cross degree 4+d. Count P-neighbor incidences on the 73 exterior sites, then common neighbors of P-pairs, subtracting the contributions inside each shore. This gives Σj=130−4e and Σbinom(j,2)=78−9e−W. Since j is integral,
```
Σ (j−1)(j−2)/2 = 21−5e−W.
```
Each j≥3 pays at least one, proving both e≤4 and the first claim. The tables below count the actual five-site possibilities more finely.

**Two-shore energy.** Fix each private orientation with two private positives in the first daughter. Mark a positive h-site +1 in its U row when the first daughter owns it, −1 otherwise; do the same in the V row for negative h-sites. The two 13-sign row sums are +1 and −1. Put w=UᵀV on the 13×13 shores and C=Σw². Every entry has the parity of n and lies between −n and n. Its total sum is −n. For one row with ℓ internal private edges, Σ_G j=20−2ℓ. Across both daughters there are 72 edges linking positive and negative. Subtract twice each of the ℓ private edges and all 2Σ_G j mixed contacts. Thus 32+2ℓ cross-shore edges have equal ownership bits. Summed over rows, the sum of w on the actual cross edges is S=(12−2e)n+4Σℓ.

For distinct splits i,j, let z=U_i·U_j and z′=V_i·V_j. Since the chosen shores have seven (resp. six) positive bits in each row, both products are 1 modulo 4. All private overlaps vanish, so z+z′=4p_i·p_j ∈ {−6,−2,2,6}. For each of these sums the maximum integer zz′ is, in that order, 9,−3,1,5. In particular
```
C = Σ_ij (U_i·U_j)(V_i·V_j) ≤ 169n+9n(n−1);
C ≤ 169n+n(n−1)+16m_V ;
39 C ≤ 39[169n+7n(n−1)] +338n−2n² .
```
Here m_V is the number of actual product-3/2 unordered pairs. For the last line use zz′≤7−(z+z′)/3, and Σ_ij(z+z′)≥2n²/13 by Cauchy on the thirteen column sums of each sign array. The repeated-index terms in C are 169.

The checker enumerates the 63 proper bipartite graphs on the distinguished two plus three private vertices. It sums their two height moments and independently allows every height 0…7 at the other 73−5n vertices. In each surviving total L=(20n−Σ_G j)/2 is fixed. For fixed sum on a set of equal-parity entries the minimum square sum uses the two neighboring allowed values bracketing the mean. Applying this on the edges and their complement with sums S and −n−S already proves the first row except possible n=10,e=1 or 2,W=0: these are matched shores, but their caps need not lie on the other shore. n>14 is impossible by disjoint pools.

**Use both matched shores together.** For e=1 or 2 with W=0, group rows and columns into e matched pairs and 13−2e singletons. Endpoint columns of U, or of V, on each graph edge are exact opposites, by independence of both daughter shores. Therefore w on a paired×paired block has values x,−x,−x,x. On a strip of two entries it has x,−x. A 2×2 block has zero, one or two edges: three would cause two triangles on a single actual cross edge, forbidden by λ=1. With two edges distinguish diagonal versus both in a column or both in a row; the latter two use the sole cap of one matched pair. Thus the block's magnitude of signed edge coefficient is 0,1,2,0,0 for the five alternatives. Enumerate all such labeled blocks, allowing arbitrary corner orientations (sign of x is free) and rejecting only repeated use of a matched pair's cap.

Writing k for their total cross edges and u,v for the counts of P-pair and M-pair caps already used there, let r,s be the total numbers of those pairs whose cap lies on the opposite shore. Allow u≤r≤e and v≤s≤e, or impose r=s=e on the second table row. The number of one-edge strips across both axes is 20e−2k−2(r+s)+2(u+v). Indeed each set of paired endpoints has total cross degree 10e, k edges met the double-pair blocks, and its r−u (or s−v) two-edge strips subtract twice. All other strips have zero signed edge coefficient. On the remaining singleton×singleton board the number of edges is 52−18e+k. Only singleton blocks contribute to the unweighted sum −n.

For each resulting layout obtain a lower bound for 2C by subtracting L′ times the prescribed edge sum and M′ times the total sum before minimizing each block independently over integer x=−n,−n+2,…,n. Restore L′S−M′n afterward. Enumerating L′=0,…,40 and M′=−25,…,5 is only an integer search for sufficient lower bounds: any one choice is valid. Since L′≥0, the smallest of the surviving S values suffices. The minimum is taken over *all* combinatorially permitted block types. General W=0 matched panels at n=10 have S≥288/280 for e=1/2, giving lower bounds for 2C of 5,064/4,936, both exceeding the displayed upper bound. In the opposite-cap case at n=9, S≥250/244 gives 2C≥4,242/4,498, again impossible. The lower bound on C together with the second upper bound gives the stated V debits; full integer lists appear in verify.py. One may select a subfamily of the forbidden size, so larger sets cannot escape.

**Accounting on all rank-38 palettes.** In [the 13-box atlas](../2026-12-24-rank38-thirteen-physical-boxes/README.md) the possible companion pairs at cost 26 are (16,30) called R, (22,24) called Y, and (20,26) called V. Y's 026 position is true, and at most one 026 position of a V can be nonunit. Let X be the number of V boxes having a one-double companion. On each *true* owner remove at most one splitter per R or such defective V, to leave the two proved angle types with both companions unit. At most R+X incidences are removed globally, where R and V are physical boxes, not independent counts for each owner. The 3g one-double 026 axes supply at most 12g splittings and all g two-double axes supply none. In particular on all palettes,
```
a5 ≤ 9T + R + X + 12g,
a5 ≤ 21T − 5E − Wtotal + R + X + 12g.
```
T counts the true unoriented 026 axes, E sums their one-shore internal edge counts, g counts positive-charge 121s; Wtotal sums both-shore wedge counts. X≤V and X≤18g, as each of 3g one-double axes has ≤4 splits. With no 337 additionally a5≤8T+V/12+R+X+12g: only an e=0 nine-split retained axis can exceed eight, and it pays 24 V pairs there; all V boxes have at most two true 026 positions. If D016=g=0, all 026 owners are true and R=X=0. If D016=0 and there is no 020 instead, V=R=0, a nonunit 026 cannot own a Y pair and hence contributes at most one, totaling ≤3g. These distinctions avoid applying the compatible-subfamily table to undeleted nonunit receipts.

Run `python3 -IB verify.py`; it uses only the standard library and the sibling physical.py. The package proves necessary constraints, not impossibility of a marking branch.
