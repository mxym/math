# Packing actual long 337 difference realizations

Zhang, Yongxian

Assume no unit026, so each genuine 337 has a nonadjacent positive pair P={p,q}, both common neighbors of p,q are negative, eight of each of their 12 exclusive neighbors are negative, and there are 17 far negatives. Write f=1_S−1_R for a signed-unit neutral difference of two 337 fields on one P and r=|S|=|R|. This section is rank-free. For a given orientation f the 337 endpoints are determined by P and their common negative set T, with |T|=35−r.

## Fixed pair injectivity

Since Af=−4f and p,q are off S∪R, the numbers of neighbors of either p or q in S and R are the same, h_p and h_q. The two common neighbors of p and q are already in T; neither S nor R uses them. Thus in each corresponding private deck, a realization T must choose 8−h sites from the 12−2h sites left after the fixed S and R exclusive sites. Any two realizations T,T′ overlap in at least four sites per deck, by inclusion–exclusion, and on the two fixed common neighbors. Consequently |T∩T′|≥10.

For r≥19, distinct T,T′ would give the signed-unit neutral difference of the corresponding 337 endpoints using the same S. Its norm is at most 2(25−r)≤12, below the neutral minimum 14. Thus each actual difference line (f up to sign) is realized on P by at most one unordered pair of 337s. This statement concerns actual difference vectors, not their modular native lines, and applies even if those native lines collide.

For r18 there are at most two realizations. Any two distinct T must have overlap exactly ten and exchange seven; three would give two distinct norm-14 Fano differences of dot product seven, contrary to the known global Fano dot cap. If two occur then in each private deck the two realizations share exactly four members. Their exchange-seven Fano shores meet each of p and q in exactly one neighbor by the [distance-seven Fano transfer](../2026-12-21-337-fano-switch-fibres.md), so 4−h_p=4−h_q=1. The two far common five-sets are then disjoint. For r17 under extra absence of 016 the same at-most-two conclusion applies: distinct T exchange at most eight, hence exactly seven.

## Coarse cross-pair reuse bound

Fix an actual f with W=S∪R and Z=V\W, n=99−2r. Put m=e(S)=e(R) (equal by the neutral equation), d_x the degree of x within its own sign shore on W, D=Σ_{x∈W}d_x², and t the number of physical triangles in W. Each x in W has 4+d_x neighbors in the opposite shore and 10−2d_x in Z, so e(W)=4r+4m, e(Z)=7n−10r+4m and
```
Q = Σ_{x∈W} binom(d_Z(x),2) = 90r−76m+2D.
```
Q counts support common-neighbor witnesses to unordered Z pairs. Among these, L witness adjacent Z pairs; such a pair has a unique common neighbor. At each W site its neighbors are perfectly paired by the triangles through it. The number of W–Z mixed mate pairs there equals the number of incident edges of W with cap in Z. Thus
```
L = 10r−4m−(e(W)−3t) = 6r−8m+3t.
```
Let M count the Z pairs with two W witnesses. Sending such a pair to its two W witnesses bijects these pairs with the nonadjacent W pairs having no W common neighbor; the reverse uses the two ambient common neighbors in Z. Also
```
Σ(nonadjacent W pairs) number of W witnesses = 12r+28m+2D−3t.
```
Each pair counted as nonzero contributes at most two, so
```
M ≤ binom(2r,2)−4r−4m−ceil((12r+28m+2D−3t)/2).
```
Any candidate P is a nonadjacent Z pair having no W witness, because both ambient common neighbors lie in T. The number of such P is exactly binom(n,2)−e(Z)−Q+L+M, hence is at most
```
binom(n,2)+binom(2r,2)−7n−84r+46m−3D+3t+floor(3t/2).
```
Moreover t≤2m because each triangle in W has an own-shore edge and each edge is in one triangle only. The balanced-square lower bound for D with 2r slots and sum 4m is D≥4m for 4m≤2r and D≥12m−4r for 2r≤4m≤4r. The entire upper bound is increasing in m after substituting these two estimates. A realized r20 has m≤13: the common-pair midpoint shifted by 1 has charge five and norm 241−14m≥55. Thus for r20, we have n=59, D≥76 at the maximizing m=13, t≤26, and at most 885 P. Combined with fixed-pair injectivity, a single actual neutral norm40 line accounts for at most 885 unordered co-positive r20 pairs anywhere. For comparison the same formula gives at most 679 P at r24 using m≤19, and at most 676 P at r25 using m≤22, from the earlier union-mass bound. No sharpness claim is made. Counting possible positions alone does not exclude any graph.

## Two opposite r24 doublings: extreme cross exchanges

Suppose two doubled lines are distinct and not coeligible, and both same-line pairs have opposite orientation and exchange 24. Label them (1,2),(3,4). Across lines exactly one diagonal of the rectangle has native products −1, forcing both its physical exchanges to be 20 in the absence of 026. The other two have products +1, and exchanges 11,18 or25. Label the latter edges 13 and 24. If they are both 25, put X=d_p+d_q and g13=b1+b3−X, g24=b2+b4−X, where d_x=(3I−A)e_x. These have charge four and norm 44, hence are −1_D and −1_E for two 44-sets. Their exact dot product is 148−(24+24+20+20)−104+50=6. Thus −(g13+g24+1)=1_D+1_E−1 is a true charge-one unit norm23 (type 123), with six positives D∩E and 17 negatives outside D∪E, including p,q on its positive side.

For any unit123 with positive graph edge count e, its 17 negatives have positive degrees 2+d_N where d_N is internal negative degree; counting cross edges gives e(N)=1+e. These negative sites alone contribute 21+4e+Σ_N binom(d_N,2) positive-pair codegree witnesses, while all pairs of the six positives have budget 30−e. Therefore e≤1. In the rectangle the positive neighbors of p and q in the 123 are exactly their private sites negative in all four original 337 fields. Hence there is at most one such site altogether. The extremal rectangle implies 123, but neither exchange 25 is forced by the modular matching.

## Exact switch projection for the all-nondoubling 3K2

Under rank38 and no026, suppose the actual 12-fiber coeligibility graph has exactly three edges, all disjoint, and all six endpoints occupy distinct native lines (none of the edges is a same-line doubling). Use the two A-phantom replacements of the [ten-anchor spectrum theorem](../2026-12-21-rank38-ten-anchor-spectrum/README.md). Over the two exact modular replacements and all 2^11 physical sign switches of each, there are 20..45 pairs of native product −1. A jointly eligible pair cannot have that product, and it forces physical exchange r20: the only r≡6 mod7 with 7≤r≤25 and r≠13 is 20. There are never any native collisions among the norm-five difference lines of these pairs, and there are at least two r20 equilateral triples. The two minima are achieved by six physical switches in each modular replacement. No r20 triangle through a replacement is forced; the minimum number meeting a replacement is zero. These are only necessary geometry, not existence or exclusion of the branch.

Run the standalone `python3 verify.py` to check all 4,096 switches.

The r20 edge count m≤13 above uses the [shifted midpoint](../2026-12-21-high-exchange-midpoint-union.md): take r=20,j=1 in a=r−6−9j and norm 2r²−21r+70−14m+99j²−22j(r−6), giving a=5, norm 241−14m. For r24 and r25, insert r=24 and r=25 in that paper's union bound 10m≤2r²−76r+870−4A, A≥0.
