# Paying exceptional 129 star bins with 121, 123 and 125; purely physical neutral witnesses of norm at most 38

Zhang, Yongxian.

Assumptions: rank 38, final seven-family palette with 018, 026, 024, 228 and 230 absent. Retain the signed-root bin notation, charge, root-projection radius, and two-field directions h,j of the two predecessor notes. The root p is a +1 with six negative neighbors R and no other nonzero neighbor. The group of inputs is always made of distinct fields. Raw fields may have a double outside the star. A "low field" here means an actual nonzero integral neutral field, not necessarily unit. Directed-shell counts G are the whole ordinary raw shell counts. Counts of groups always include the root.

## A seven-field payment and 63,234 true-source low pairs

Take seven genuine fields in one k=0 bin, with no pair for which h or j is nonzero of norm squared ≤40. The ordinary squared distances d_ij are even and all at least 42. Let Z denote the two seats of the unique whole-zero matched pair. Define
    t = −Σᵢ f_i−2·1−2D_R+D_Z.
It has charge +1. Its signed closed star is the very same as the input's: on p it is +1, on the six R sites −1, on every other neighbor zero. For L=2·1+2D_R−D_Z we have L²=688, f_i·L=−86. These follow from d Gram=21I−7A+2J, f_i·d_x=7f_i(x)+2, and 1·d_x=−11. The identity ||Σ f_i||²=29n²−Σ_{i<j}d_ij therefore gives
    t²=23−Σ_{i<j}(d_ij−42).
The charge-one floor is 21; t consequently belongs to the raw 121 or 123 shell. Each such small field can pay at most five or six bins respectively, since it has at most that many positive entries and the root uniquely determines its entire signed bin. A particular exceptional bin is paid only once: choose any witness group, then record the resulting t and root. At k=0 all independent sets have size ≤7 by the radius bound; the extra seventh slot over six is allowed only in a paid bin. For the other k the old capacities remain 1,1,2. Thus the number of good **two-field** pairs among true rooted 129s is at least
    I−5G121−6G123−99(6·448+1680+840+2·35) ≥ 63,234.
The maximal-matching bound gives 31,617 root-flag-disjoint pairs. The separate at-most-five-common-isolated-roots theorem for two genuine fields gives at least 12,647 distinct unrooted source pairs, not 12,647 different neutral outputs.

## A nonzero low field from ten raw sources, without classifying any native 042

Suppose ten raw fields occupy one k=0 bin, with no two-field nonzero neutral h or j of squared norm ≤38. Write d_ij=40+2w_ij with 0≤w_ij≤7, W=Σw_ij. Take
    s = Σᵢ f_i+3·1+d_p+3D_R−D_Z.
This is neutral. On the root its value is zero; on each singleton negative axis it is +1 on R and −1 at its mate. Thus it is automatically nonzero. With L=3·1+d_p+3D_R−D_Z we have L²=1306 and f_i·L=−118. The same sum identity gives s²=46−2W.

The original residue Gram of the ten neutral vectors 2f_i+1+d_p+D_R is a nonzero scalar times I+W_off, W_off=(w_ij) symmetric of zero diagonal, over F7; hence its rank is at most six. Each connected component on v vertices of the positive off-diagonal weight graph has rank at least one by its nonzero diagonal, and requires at least v−1 total edge weight. Summing nullities gives 4≤nullity≤total weight W. Thus s²≤38. This short argument uses no weighted-graph enumeration and does not assert the absence of native 042. Define a good hyperedge to be a two-field h/j witness, or a ten-field k=0 group with no good two-subgroup, producing this s. Every ten-field k=0 group therefore contains a good hyperedge.

Even without the next refinement, k=0,1,2,3 give independent capacities 9,5,1,2 for the purely-low hypergraph (k=1 all ordinary pair distances would be 40, so n≤5 by the squared radius 33/2). Since the raw rooted flag total is at least 1,344,166, deleting endpoints of a maximal hypergraph matching gives at least ceil((1,344,166−1,320,858)/10)=2,331 sources with mutually disjoint root flags, each group of size two or ten and producing an actual nonzero neutral field of norm squared ≤38.

## The exceptional fifth slot at k=1 is charged to at most four roots per raw 125

For k=1, write D for the two seats of the whole-negative pair, S for the four singleton negative seats, and Z for the four seats of the two whole-zero pairs. If five raw fields in the bin have no two-source nonzero neutral h/j of norm ≤38, then both norms equal 40 for every pair by their sum-80 identity. Define
    t = −(Σᵢf_i+1−d_p+2D_D+D_S−D_Z).
The fixed summand L in parentheses (excluding Σf) has L²=380 and f_i·L=−68. Consequently t²=25·29−10·40+380−680=25 and t has charge +1. Its closed p-star has +1 at p; both seats of D remain negative, and the signs of all four singleton pairs are reversed; the two whole-zero pairs stay zero. This transformation on the k=1 star masks is involutive. Hence any small output t with designated positive root p can pay at most one exceptional bin.

A genuine 125 has seven positives and eighteen negatives. By summing its eigen-equation on each shore, its negative-edge number is e_N=e_P+3. A k=1 isolated positive root caps a negative edge, and an edge has only one cap. If e_P=0 or 1, at most four such roots exist. If e_P≥2, at least three of the seven positives are nonisolated, again allowing at most four. A raw 125 with a positive double (or larger) has at most four other +1 stations: use Σx(x+1)=25−11=14, of which a +2 uses six. A raw 125 with a negative double but no positive double is impossible: adding the station there yields charge two of norm 24 (or <22 for a larger negative). There is no raw 224. Indeed its own positive or negative double would shift to charge one below 21 or charge three below 33. A unit 224 would have one positive p and 23 negatives. At p there are eight negative neighbors; a negative site's negative degree equals its positive degree, so the 15 far negatives are isolated and the eight near negatives are matched in four entire axes. Each far negative needs the distinct pair of its two p-neighbors among the other six seats, which are three entire axes. Only C(6,2)−3=12 such nonpaired seat pairs exist. Contradiction.

The pure-neutral hypergraph thus has independence number at most
    99(9·448+4·1680+840+2·35)+4G125=1,154,538+4G125.
The exact independent dual for the population difference yields
    (I+60G020)−4G125≥1,231,643.
Consequently there are at least **77,105** good rooted hyperedges and a matching of size at least **7,711** (each selected set removes at most ten vertices). These are disjoint rooted input groups, not distinct neutral output vectors. If instead one counts genuine two-source witnesses with the predecessor's relaxed conclusion "low h/j or h is a closed-star-blind native 042", its stronger ten-point native proof gives the same 77,105 lower bound for two-source raw pairs and a matching of at least 38,553 such pairs. The word genuine in this last sentence qualifies the existence of the pair, not the integrality height of its raw 129 inputs.

The attached verifier is optimizer-free Python; use the same prior verifier and eight inputs as in the 129 global-stock note. Its two certificates are independently sign-checked in 144 coordinates. Expected:
true signed flags less the 121/123 rooted stock terms 137 exact 1883200550124717838703074234461580543418422506/3214994576862701377681242725698197637747 integer lower bound 585756
raw signed flags less the four-root 125 stock terms 113 exact 165935835030039802181338121736567014576/134727268340493546364668732721609 integer lower bound 1231643
PASS: true rooted two-field low40 pairs >=63234; raw low38 hyperedges >=77105; disjoint rooted supports >=7711.

Independent exact replay: the two 144-coordinate rational certificates reproduced the integer lower bounds 585,756 and 1,231,643 and the stated 63,234 / 77,105 / 7,711 demand counts in a fresh cloud run. All counts retain their root-flag interpretation; no distinct-output count or graph exclusion is claimed.
