# The far projection of a fixed 337 positive pair has four directed changes and a physical small-axis budget

Zhang, Yongxian

Let P={p,q} be the common positive pair of two different genuine 337s. A *far* site is neither root and is adjacent to neither. Each direction of the exchange contains **at least four actual far sites**: each of the two far-negative sets has at least four members not in the other. This holds at **every rank with every marker palette**, including zero common hats and unequal cardinalities of the two far sets. In the absence of genuine 026 these give a constant-weight code of 17-subsets of the 71 far vertices, at Hamming distance at least eight. The [four-site path bound](https://github.com/mxym/math/commit/930484a087ace642f7700ce8d19f642f3f18a0ba) applies to every such codeword in the latter case. None of this bounds the total number of codewords by 18.

At physical exchange radius r, the per-direction bounds are:

    r=7       r=8,9,10,11       r≥12
    ≥5             ≥4           ≥r−8.

In particular a directed change of exactly four is possible only at r=8 through 12. For a fixed actual **unoriented** difference axis, the number of eligible, unordered positive pairs P at that minimum is at most respectively **28,15,24,4,6**. This counts (axis,P) opportunities, not exchanges: no use of the same opportunity for different exchanges has been counted only once as a putative bound on exchanges.

## A local zero-height identity

Let f be a signed-unit neutral field, with r plus sites, r minus sites, and the remaining sites Z zero. At a zero station x let h(x) be its number of positive neighbors, equal to its number of negative neighbors by Af=−4f. On a supported site y let a(y) be its number of neighbors of the same sign; its number of opposite neighbors is 4+a(y). Write e for the number of edges in either sign (equal by counting cross edges). Let W be the sum of binom(a(y),2) over both signs. From A²=12I−A+2J one has, at every zero x,

    Σ_{y∈N(x)∩Z} h(y) = 2r−5h(x)−Σ_{y∈N(x)∩supp(f)} a(y).

Indeed there are 2r−h(x) length-two walks from x into the positive shore. The supported neighbors of x contribute 4h(x) plus their sum of a(y). In particular h(x)≤floor(2r/5). Of its 14−2h(x) zero neighbors, at least max(0,14+3h(x)−2r) are completely blind (height zero). Two distinct graph vertices share at most two neighbors, so two such blind-neighbor requirements of sizes u,v need at least u+v−2 blind sites, as well as at least max(u,v).

There is also the exact global identity

    Σ_{x∈Z} (h(x)−1)(h(x)−2)/2 = r²−19r+99−5e−W.

To see it, the sum of h on Z is 10r−4e by positive-shore edge counts. The sum of binom(h,2) on Z counts pairs of positive sites at zero common neighbors. All pairs pay 2binom(r,2)−e common sites in total. The two supported shores use W+6r+8e of these, by binom(4+a,2)=6+4a+binom(a,2). Subtract Σh and add |Z|=99−2r. All terms on the left are nonnegative, and a blind, a height-three and a height-four station cost 1,1 and 3 respectively.

## The two roots and the extremal cases

At a genuine 337 root the other positive is nonadjacent; the root sees ten negative and four zero neighbors. Thus at either root of a signed difference f each sign occurs at most four times. If h_p,h_q are these heights, at least r−h_p−h_q sites of **each** sign are far (two roots themselves have f-value zero). A common hat carrying that sign would only improve this bound. The physical neutral minimum gives r≥7.

* At r=7 the Fano zero heights are at most one ([three-layer equations](../2026-12-20-norm14-all-intersect-orthogonal-ten.md)); at r=8 the canonical true 016 has exactly eight height-two zero sites and all others have lower height ([canonical support and exterior pairs](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701)).
* At r=9 every height is at most three. Two height-three sites would require at least 5+5−2=8 blinds and two more units, exceeding the budget nine. A unique height-three, if present, already requires five blinds and forces e=0 (an edge lowers the budget to at most four). Therefore W=0, and the height distribution (n₀,n₁,n₂,n₃) is exactly (8,57,15,1). For h_p+h_q=5 there are at most 15 root pairs.
* At r=10 any height-four and its six necessarily blind neighbors use the entire budget nine. Thus it is unique, e=0, and every other nonblind height is one or two; the distribution is (6,48,24,0,1). At most 24 root pairs have height sum six here. Without a height-four, any height-three needs three blinds, so there are at most six height-three stations. At most 15 root pairs attain sum six in that case.
* At r=11 two height-fours would need 4+4−2=6 blind sites and six further units, exceeding the budget eleven. If a height-four exists, the four blinds and its three units leave room for at most four height-three stations. A pair of sum seven must use these two heights.
* At r=12 each root height is at most four. If the graph contains a height-four station, it needs at least two blind neighbors and costs three units itself. The budget is fifteen, allowing at most four height-fours and thus at most six root pairs of sum eight.
* For all larger radii it is enough to use h_p+h_q≤8. The r=8 extremal case uses two of the eight true height-two stations, at most 28 pairs.

## Additional per-codeword edge inventory when true 026 is absent

Take one such 337. Use the notation of the [near/far edge identity](https://github.com/mxym/math/commit/bd2582a145625b8efbc4a85e554259cd6529cbce): Z_p,Z_q are the two disjoint private four-site zero sets, c is the number of zero square-edge mates, u=e(Z_p,Z_q), and the seventeen far negatives F induce t=1+c+u edges. Write h for the number of the two common hats whose two square-edge mates are both zero; in particular h≥max(0,c−2). Let j count far path endpoints whose remaining negative neighbor is a hat. The two hats each have four negative neighbors, and 4−c of their private mates are negative in total, so j≤4+c.

Every internal far site sees two members of each tetrad. Every endpoint sees one of each if it attaches to a hat, and otherwise two members of one tetrad and one of the other. These are distinct physical common-neighbor incidences. On each tetrad, each pair has at most one extra common neighbor besides its root. Reserving also the other tetrad's same-side wedges gives

    2t−j + Σ_{z∈Z_p∪Z_q} binom(deg_cross(z),2) ≤ 12.

Indeed writing I and J for the numbers of internal and endpoint sites, 2t=2I+J: the far consumption counted is 2I+(J−j). Each tetrad supplies a degree sum u across four vertices, so the added wedge cost is at least 2max(0,u−4). For the 16 *cross* pairs the total common-neighbor count is exactly 32−u. Each internal site contributes four cross products, each endpoint two except that a hat endpoint contributes one; h distinct hat incidences are separate. Therefore 4t−j+h≤32−u. Using t=1+c+u and j≤4+c gives the two physical conditions

    c+2u+2max(0,u−4) ≤14,       3c+5u+h ≤32.

At c=0,1,2,3,4 the respective upper bounds on t are **6,7,8,8,8**. Every far codeword therefore has at least nine path components (including singletons), and at most two four-site paths. The integer table and height arithmetic are replayed by python3 -B verify.py.
