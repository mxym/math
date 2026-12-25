# Radius-25 pairs are exactly zero-defect rooted 337 × 444 flags

Zhang, Yongxian

At any rank, restrict to genuine 337s whose positive pair is nonadjacent and whose two common neighbors are both negative. Write `E25` for the number of unordered pairs of distinct such fields with the same positive pair and 25 exchanged negatives. On the no-true-026 branch every actual 337 satisfies these restrictions by the [unit 026–337 transfer](../2026-12-20-unit-26-37-transport.md) (see also its [nonadjacent/two-negative-cap corollary](../2026-12-21-337-far-components-at-least-nine.md), first two paragraphs). In particular this covers all 337s on the residual seven-family rank-38 palette. No assertion about other 337s outside this sector is needed. Write Q for an actual 44-set with A1_Q=8·1−4·1_Q. No residue or positivity assumptions on an abstract shell point suffice. Then

    2E25 = #{(b,Q) with b in this sector and Q actual: P_b ⊂ Q and b·1_Q = −23}.

The 25-edges of any fixed color Q form a matching on all 337s in the specified sector. In particular this flag identity does not have an additional unsigned-support, physical-signing, positive-pair, or extension multiplicity. It is not a positive lower bound on E25.

## Pointwise involution

A is the adjacency matrix of the hypothetical srg(99,14,1,2); set D=3I−A. A 337 field b in this sector is integer with two positives (+1 at a nonadjacent pair P) and 35 negatives (−1), with (A+4I)b=−6·1. Its two common neighbors (hats) are negative; on each of the two private wings of 12 sites, eight are negative; on the 71 far sites 17 are negative. See the [rank-free local equations and extremal 25 geometry](https://github.com/mxym/math/commit/751547e7ea217672432a4fe361229d87ee9a7bf4).

Start from b,c exchanging 25 on P. A difference c−b has zero height at either root, so each of its sign shores meets a given private wing in k_j sites. Exactly 8−k_j among the remaining 12−2k_j sites of that wing are stationary negatives; hence k_j≤4. Nonnegativity of 17−25+k_1+k_2 far stationary negatives gives equality twice. All the private sites not moved are stationary negatives and no far negative is stationary. Consequently Q=D1_P−b−c is an **indicator**: on P it is 1, on the hats 0, on the private stationary negatives 1 (eight in total), and on the far moved sites 1 (34); it vanishes elsewhere. In particular b·Q=2−8−17=−23. The strongly regular identity (A+4I)D=−2J gives (A+4I)Q=8·1. Here and below a set inside a scalar product denotes its indicator.

Conversely fix *any* actual Q containing P and set c=D1_P−Q−b. The same linear equations give (A+4I)c=−6·1 and sum(c)=−33. Both coordinates on P are +1. Off P, the entries belong to {−2,−1,0,+1}. Write H for the two hats, N0 for the eight private zeros of b (four in either wing), and F− for its seventeen far negatives. Precisely Q∩(H∪N0) give off-root entries −2 in c, and precisely F− outside Q give off-root entries +1. This follows sitewise from D1_P equal to −2 on hats, −1 on private sites and 0 far away. Now (D1_P)^2=50 because D²=21I−7A+2J and P is nonadjacent, (D1_P)·Q=−2, and (D1_P)·b=26. Thus c²=83+2b·Q and we have the exact defect identity

    b·Q+23 = (# off-root −2 in c) + (# off-root +1 in c)
           = |Q∩(H∪N0)| + |F− outside Q| ≥0.

Indeed sum_x(c_x²+c_x)/2=(c²−33)/2, with the two roots contributing two. At equality Q avoids the two hats, so both remain negative in c. Thus c is again in the specified sector, a genuine 337 with 35 negatives. Also b·c=26−b·Q−37=12; their negative intersection is ten and their exchange radius is 25. The map is an involution at fixed Q: P and b recover c, and c has those same roots, proving the matching and the factor two. In the original mod-seven centered residue, (b+1/3)·(Q−4/9)=−25/3 = 1 mod 7 at equality. As centered D1_P is native, the two endpoint residues and Q residue sum to zero. This angular condition alone does not imply equality or the inclusion of P.

## A cost for genuine neighbors in this sector (any rank)

Fix b as above. Every one of its in-sector actual radius-25 partners c contains its two hats and eight private zeros as negatives. The other negatives are four of b's eight negatives in each private wing and seventeen of its 54 far zeros. For d distinct neighbors, let

    J(n,k;d) = (n−t)a(d−a)+t(a+1)(d−a−1),  kd=na+t,  0≤t<n,
    F(d) = [2J(8,4;d)+J(54,17;d)]/2.

Then their summed pairwise exchange radii are at most F(d). In each block, the column counts v sum to kd; balancing them maximizes sum v(d−v), the sum of all Hamming distances. An exchange radius is half of Hamming distance. This union-of-blocks bound is only necessary.

If all pairwise radii among these neighbors are at least R, their size cannot exceed the following entries:

    R:    16  17  18  19  20  21  22  23  24  25
    cap:  44  12   6   4   4   3   3   2   2   2

For each cap k it suffices to check just size k+1: any larger family contains a subfamily of that size. We assert upper bounds, not sharpness. In particular let weights be (19−r)_+ on all true pairs in each common-positive group. For any d neighbors of b their total weight is at least max(0,19 binom(d,2)−F(d)). At d=5,8,12,20 this is respectively 3,38,132,486. Summing over genuine centers gives

    sum_{u<v, r_uv<19}(19−r_uv) mu25(u,v)
      >= sum_b max(0, 19 binom(deg25(b),2)−F(deg25(b))),

where mu25 counts **actual common radius-25 neighbors** on the same P. The left side cannot be replaced by the unweighted-over-centers global short-pair stock.

Run `python3 -B verify.py` (standard library). This neither excludes the last seven-marker face nor establishes that a radius-25 pair has to occur.
