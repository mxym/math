# Square neighbors inside a coherent ordinary 016 family, and two native price tables

Zhang, Yongxian

In a station-rank-38 putative SRG(99,14,1,2), let a family of distinct real ordinary 016 axes be oriented with every mutual product **+2**. Then each axis has at most **eight** other members sharing an alternating square. This includes both adjacent and nonadjacent opposition sites, allows several partners on a single square and needs **no missing markers**. Without this coherence assumption this is not a general eight-partner theorem. 

## The local bound

Use the actual 16-site ordinary bipartite core and the [unconditional positive same-shore and square rules](../2026-12-31-ordinary-square-palette/). Fix the oriented central member f. At a shared square with another coherent member g there are exactly four agreements (the two square diagonals) and exactly two oppositions, one at each sign of f. These two sites on f are blind to the square, by shore independence. No other member of the core is in g. Indeed if two agreeing sites are on the same shore, their two common neighbors are also in both lines; there are never three equal sites of one sign. Off a whole square the only possible pattern at +2 is two agreements of different signs and no opposition: with any opposition there must be at least three agreements and hence a whole square. On the 16-core the four-sign patterns reconstruct the established 20 squares and four choices of opposed sites per square. Two partners with the identical signed restriction have six agreements and are impossible. We do **not** assume distinct square labels.

For two proposed partners g,h restrict their agreements A and oppositions B to these 16 sites. Either B is empty and A has at most one site of each sign, or A is contained in a complete alternating square (shore sizes at most two and exactly the cross-sign pairs adjacent), B has at most one site per sign, and no B-site sees any A-site. The last condition holds on the whole board: the equal signs of g,h at a member of A prevent an edge to either opposing sign by one or the other shore independence. If g,h themselves pay an *adjacent*-opposition ticket, only the square case applies and, when both opposing sites are already visible, their edge is mandatory. These are necessary tests, not sufficient extensions.

Enumerate all compatible subsets by recursively adjoining the least unused next index. For adjacent-opposition partners of f the populations from size zero through eight are 1,48,740,4424,10752,10976,5096,1216,144; for all partners they are 1,80,1988,19064,73576,112872,69232,17256,1592. Neither list extends to nine. For d adjacent-opposition neighbors, the number of *possible* adjacent-opposition edges among the d is bounded by
~~~
d     0 1 2 3 4  5  6  7  8
u(d)  0 0 1 3 6 10 15 19 24.
~~~
In particular, the adjacent-opposition graph inside the coherent family has no clique of eight. The enumeration uses only integer signs and the named 16-station core. It is not the earlier cap on all partners under four absence conditions.

## How many actual native square tickets can be used?

Use the ordinary-signature grouping and stocks D,F,J,N,T,V,I,b4,S of the [native ordinary-square cost theorem](../2026-12-31-rank38-native-ordinary-square-cost/). Its groups are real coherent +2 families. With l members let E(l) bound the internal adjacent-opposition edges. Every degree d is at most min(8,l−1). Three times the triangle count is both at most Σu(d) and at least Σd²−le for e edges (each edge xy has ≥deg(x)+deg(y)−l common neighbors). Our exact relaxation E(l) is the largest e for which a list of l degrees of sum 2e satisfies Σ(d²−u(d))≤le. We compute the minimum of the left side over all such lists by integer dynamic programming. For q nonsingleton groups and r the sum of their sizes minus q, define Z(r,q) by maximizing ΣE(l) over l≥2, Σ(l−1)=r. Even ignoring the induced-edge test one has the simple bound Z≤floor(9r/2), since each group pays ≤min(binomial(l,2),4l).

In rank 38 the two genuine positive-charge 123 receipts of an adjacent-opposition pair are d_u−(f−g) and d_v+(f−g), where u,v are the opposed neighboring stations. They are either both original-native or both nonnative since their sum is d_u+d_v. A native receipt forces f,g into the same ordinary signature group. Each marked receipt is unique as a field/positive-edge by the published square theorem, and each true 123 has at most one positive edge: if its six positives induce e edges they send 36+2e incidences to its 17 negatives, which require ≥2(36+2e)−3·17 common-neighbor slots, at most 30−e. Thus B_e≤Z+floor(V/2); the native part is also ≤floor(S0/2) if S0 is the genuine native 123 count. Neither this last bound nor an assumption on S0 is used in the table. B_n, the nonadjacent-opposition stock, is still charged separately at ≤3F, even when its contributors need not belong to the same groups. In particular b4≥S−Z−3F−V/2.

## Residual dimension and the joint price

Every ordinary field is orthogonal to every original-native Hoffman center: its integral pairing is divisible by 7 and its absolute value is ≤6 by the [actual Hoffman/ordinary bound](../2026-12-31-global-024-four-banks/). For j selected native labels, their real span has dimension at least d₀=j if F≥3, also if F=2 and T=0 (then the pair has angle two), by the [native independence theorem](../2026-12-31-fano-native-independence-forest/). Otherwise take d₀=ceil(484j/(484+25(j−1))); the centered native Gram scaled by 9/7 has diagonal 22 and magnitudes at most 5 elsewhere. All ordinary lines fit in 44−d₀, before subtracting r group-difference dimensions. Put R=44−d₀−r, and s=D−r−q. If D>0 then R≥1. As in the cited signature theorem, 16s≤R(s+15) and
~~~
128s² ≤ R [128s + 4 binomial(s,2) + 12 b4].
~~~
In the same R-dimensional space put weight l at each size-l group centroid, including the singletons. Its squared length is 2+14/l; its product with another centroid is the common genuine cross product. The trace of the resulting real frame operator is 16D−14r, while its squared trace norm is bounded by
~~~
Σ(2l+14)² + 4(D²−Σl²) + 24b4 = 4D²+252D−196r+24b4.
~~~
This gives a second lower bound on b4. Take the maximum B of the two integer lower bounds and zero, not their sum.

Retain from the cited original-221 certificate its exact positive fullGcap multiplier 70, the active-star inequality S≥124D−14454−2I, and the K₂,₃ Fano upper bound h on four-contact pairs. The price after elimination of V is at least
~~~
13929579j−6954955 + 29806(54−F) +12906I +76022(141−D)
+70[max(B,124D−14454−2I−Z−3F) + binomial(F,2)−h]
~~~
on the left stock 6508T+86754N. In the T=0 column h=0. Elimination is valid because 18600V more than compensates for 70V/2. The expression increases with I at fixed D,r,q, so minimize with the smallest admissible nonnegative even I from 13620(141−D)+3275I≥189950. For D=0 include r=q=s=0. Select j actual native labels and examine all F up to the corresponding published cap; larger J or fewer F need not saturate it. The verifier checks every integer D,r,q permitted by the dimension and uses only exact comparisons. Keeping nondominated (Z,B) alternatives by discarding only those dominated by a larger Z and a no-larger B does not remove a lower possible price.

| J at least | T lower if N=0 | N lower if T=0 |
|---:|---:|---:|
|1|1270|108|
|2|3449|269|
|3|5664|430|
|4|7831|591|
|5|9976|752|
|6|12126|912|
|7|14271|1073|
|8|16411|1233|
|9|18556|1394|
|10|20701|1555|
|12|24982|1876|

The J≥1 bills are 8,264,202 unconditionally and 9,292,628 at T=0. These are necessary inventory bounds, not full entrance exclusions. Run `python3 -IB verify.py` (standard library only). The original 221 identity and the cited physical theorems are independent inputs; the program replays the entire new finite domain and integer minimization.

