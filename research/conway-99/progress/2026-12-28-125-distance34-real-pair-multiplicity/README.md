# Actual 125-pair multiplicity at a two-key distance-34 line, with independent 020 payments

Zhang, Yongxian

The [distance-34 endpoint theorem](https://github.com/mxym/math/commit/a574b808f90ccac4157c49f6fbde5ec5cb2ae986) gives a payment from *unoriented lines* to edged 020s (path) or independent-positive 228s (square). We bound the number of *actual unordered pairs of genuine 125s with two shared literal keys* per such line. Define L to be the number of actual unoriented genuine 020s with both shores independent and let

    M = min(36, 24 + floor(L/6)).

At any rank, a path difference line pays at most **55M** real pairs and a square line at most **78M**. Thus if E is the number of *unoriented* genuine edged 020s and H the number of positive-charge genuine 228s with independent positive shore, all such distance-34 double-key payments number at most 55M E + 117M H. With no supplies used to improve M, the coefficients are 1,980 and 4,212. This is a genuine global upper stock; it need not be tight or sufficient to exclude a whole branch. In particular it applies without change in the +018/no026 entrance. Do not confuse E with the twice-as-large oriented same-shore edge count. These results do **not** assert no 016 difference within a fixed fiber.

## A path line has at most 11 blind sites; a square line at most 13

Orient f=Y−U at squared distance 34. It has two doubles on each sign, nine singletons of each sign, and no same-sign contacts at any double. The two signs induce equally many edges e on their singleton sets. If W counts their internal wedges, the [endpoint moment](https://github.com/mxym/math/commit/a574b808f90ccac4157c49f6fbde5ec5cb2ae986) gives

    b + sum_{h>=3} binom(h−1,2) n_h = 17−5e−W,

where b counts its blind (height-zero) vertices among the 77 exterior sites, and h is the common *weighted* height there. In particular e≤3. For each double sum h−2 over its exterior neighbours, nonnegative since the double is adjacent to them. These four sums total D. No exterior point sees both doubles of the same sign: their two common neighbours are already on f, by the path/square classification. Thus each exterior vertex is counted at most twice and b≤17−5e−W−ceil(D/2).

For clarity, A²=12I−A+2J applied to the positive mass vector at a positive double gives a sum of neighbour positive loads exactly 50: its own mass is 2, it sees no positive mass and the total positive mass is 13. The same holds on the other sign. If this double sees two opposite doubles, it sees four opposite singles and has eight exterior neighbours. Hence its contribution to D is 50−16−16−16 minus the sum of internal singleton degrees of those four singles, i.e. 2 minus that sum. If it sees one opposite double then it sees six opposite singles, has seven exterior neighbours, and the analogous contribution is 50−8−24−14=4 minus their internal degrees.

On a square eight singleton sites per side have one double neighbour, and one u,v per side has none. Writing d_u,d_v for their internal singleton degrees, D=8−4e+d_u+d_v. On a path all singles meet a double, one u,v on each side meets two, and D=12−4e−d_u−d_v. Since 0≤d_u,d_v≤e, e=0,1,2,3 yields the stated blind maxima. A shared key centre has no f-neighbour and is blind.

## True multiplicity after fixing the two centres

Fix an orientation of f, and an unordered pair K={p,q} of prospective centres. We do *not* require that the marked six-sets agree across different decompositions of f. Each decomposition gives a unique ordered (Y,U) with Y−U=f. Exactly K are common positives. There are ten common negatives, the union of the two six-sets in N(p),N(q); in particular the two common neighbours of p,q (denote them u,v in this paragraph alone) are both compulsory. They are nonadjacent, and in either rooted neighbourhood their two mates in the local matching must be zero. On each root's remaining ten labels the common negatives therefore select a four-set, denoted P and R. The two pools of ten labels are disjoint; the two common neighbours and their mates do not belong to these pools. This uses the SRG neighbourhood-matching axiom and each six-set occupying distinct matching edges; it imposes no guessed ordering on the twelve unmatched labels.

On the nine positive singles of f exactly three, S, are positive in Y (the others are zero in Y and negative in U). On the nine negative singles exactly three, T, are positive in U (the others are negative in Y and zero in U). Therefore S determines Y by its seven positive sites (K, the positive double pair, and S), and thus U. Likewise T determines the full decomposition. This uses the [all-rank positive-shore inverse](https://github.com/mxym/math/commit/4dd630ff251b928332bcebd6a76fd5129ea4e4c1).

For two distinct decompositions write x,y,l,r for the sizes of the intersections of their S,T,P,R sets. Both x,y≤2. The difference of their Y fields is also the difference of their U fields; it is signed-unit and neutral. Its square is

    2[(3−x)+(3−y)+(4−l)+(4−r)] = 28−2(x+y+l+r).

If x=2 the Y fields have six common positive sites, so the square is at least 20 by the [six-positive separation theorem](https://github.com/mxym/math/commit/bf2b8a9a63a0233208e0aad027d61a9ad399564f); equivalently y+l+r≤2. The same holds on exchange of signs.

Fix two labels of S. Four decompositions using both would require the summed y+l+r on their six pairs to be ≤12; but their twelve T incidences among nine stations already cause at least three pairs of incidences, and sixteen P incidences among ten labels cause at least six, as do their R incidences. The total at least 15 is impossible. Thus every fixed pair of S labels has at most three decompositions. The 36 possible two-label choices and three choices per decomposition imply at most 36 decompositions in this (f,K) fiber.

## Each saturated threefold label spends its own independent 020

If three decompositions use the same pair of S labels, their nine T incidences and twelve incidences on each ten-label wing force summed y+l+r at least four. Some pair must attain the per-pair cap 2, giving a genuine unit 020 difference g. The heights of p,q in g are 4−l,4−r, so their sum is 8−(2−y)=6+y. For an edged 020 the maximum height is three and *at most one* exterior site has height three, so the two heights sum to at most five; see the [one-edge 020 moment proof](../2026-12-24-one-edge020-eight-site-readback-and-fixed-corrections.md). Hence g is independent on both shores.

An independent 020 has exterior-height moment n₀+Σ_{h≥3}binom(h−1,2)n_h=9, and at an exterior vertex of height h the sum of heights on its exterior neighbours is 20−5h. These follow by squaring its ten-point positive shore using A²=12I−A+2J. In particular h≤4; a height-four site has six exterior neighbours, all blind, already spending the remaining six units after its own cost three. If there is any height four, there is no other height three or four. Positive y and l+r=2−y would require the two heights to be (4,3) or (4,4), impossible. Thus **x=2,y=0**. Conversely on the T side the paid difference has x=0,y=2.

For a given unoriented g in a fixed (f,K), the numbers of changed sites in the two original single shores reveal which of these cases is under consideration: 2 and 6, or 6 and 2. In the former case the two T selections are disjoint, and the signs of g on the negative f-singletons recover them completely up to exchanging the decompositions. Since T determines U, the two full decompositions are unique. They share exactly one pair of S labels, so the same g cannot pay other saturated S labels, nor any T label. The reversed case is identical. Thus each saturated S- or T-label consumes a *distinct actual independent 020 within that fiber*; there is no assertion that the same g cannot recur in different (f,K) fibers. If the fiber has m members, its 3m incidences over 36 S-labels force at least 3m−72 saturated labels; the same cost recurs on the T side. Hence 6m−144≤L, proving M.

Finally each distance-34 pair has exactly two key centres (its only common positives). Sum M over at most binom(11,2)=55 path-centre pairs or binom(13,2)=78 square-centre pairs. Apply the earlier path injection and the two-to-three square/independent-positive-228 payment to obtain the stated global real-pair upper bound.

## Additional Fano separation, not needed for the bound

There is no Fano difference g between two decompositions in the same (f,K) fiber. At norm 14 one must have x+y+l+r=7, x,y≤1; the exterior Fano heights of p,q are at most one, so l,r≥3 and x+y≤1. The 2(6−x−y) changed original f-singletons are in the Fano support and almost all must touch the four f-double sites. The f-doubles are exterior to g and can supply at most eight such incidences in total (one neighbour in each Fano sign). On a path all changed singletons touch a double, forcing at least ten incidences, impossible. On a square only the two missed singletons can avoid them, forcing equality with x+y=1, both missed sites changed, all four doubles at Fano height one. The positive and negative f-singletons on the Fano support then number 6−2x and 6−2y. Consequently f has mass ±2 on that support. In a genuine Fano with full support Sg and blind set B, A1_Sg=2·1_Sg−2·1_B+2·1; pairing with the neutral f gives f(B)=3f(Sg)=±6. But all four doubles are seeing, and on the required sign only three original singleton sites remain outside Sg. Contradiction. Nothing here excludes a norm-16 difference in general.

Run python3 -IB verify.py; the finite arithmetic is all integer. No complete graph nonexistence or realization is implied.

Independent maintainer-side integer replay exited 0 with the stated fixed-center and full-axis bounds. The proof does not assume the exclusion of norm-16 differences.
