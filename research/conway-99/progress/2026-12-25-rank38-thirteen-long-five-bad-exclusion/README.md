# Thirteen mutually long 337s cannot contain five bads; full-rank mixed short-edge prices

Zhang, Yongxian

Throughout binary rank 38, at a fixed nonadjacent positive root pair P, let a pairwise long family (all exchange radii at least 19) have t genuine 337 sources, of which z are bad, meaning one common neighbor of P is zero. Then

    t+4z ≤ 32,       t+5z ≤ 37 except possibly at (t,z)=(8,6).

In particular thirteen long sources have at most four bads. No absence of any marker is required. For the exceptional eight-source face we give genuine marked axis inventories below. This is not an exclusion of all eight-source families, all rank 38 or the Conway graph.

## A real 337 witnesses the contradiction

If thirteen long sources contain five bads (more than five already impossible by [six-bad extension](https://github.com/mxym/math/commit/8c26005efcce9df6ed6a2c1a782ce67d86c9e8f1)), three miss one common neighbor h, two miss the other j. A single common neighbor cannot be missed by four mutually long bads by the [same-hat private-neighbor intersection](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f). The whole-rank physical four-block convexity bound for t=13 and misses (3,2) gives W=Σ(r−19)≤17. The [rank-38 long-source normalized residue chart](https://github.com/mxym/math/commit/8ced405a16f4e97e47d51b5e2bec3d50a3cad8d6) forces six orthogonal lines of multiplicities 3,2,2,2,2,2, all on one orientation per line. For clarity, the costs are rebuilt in the script: at three anchors the Turán floor is 22; the published four- and five-anchor lower rows at cutoff 17 both leave no case; at six anchors the only row is the indicated one with no outsider and cost 16. One minority already adds at least three. The source weight is 2 for different sources on one line, zero on two different lines, so the corresponding radii are 21 and 19. Each source on an n-member line has scalar product 253−2(n−1) with the full sum S.

Write D_i=(3I−A)e_i and D_P for the two-root sum. The field

    W' = −S + 6D_P + 2D_h + D_j − 3·1

has charge three, square 37 and values (−1,−1,+1,−1) on the ordered root square (p0,p1,h,j). In fact S²=18·13²+19·13−32, S·D_P=338, S·D_h=8, S·D_j=1, S·1=−429. W' is a real signed-unit 337: triangular excess Σ W'_s(W'_s+1)/2=2 forbids a positive double; any negative double s would normalize to square 44 and charge four in W'+D_s (a triple already exceeds the excess). Such a field must take values only 0 and −1, contradicting its positive value at s. Thus W' has **exactly one positive site outside the square**.

Let T be the sum of the five actual bads and set

    R = T − 3D_P − D_h − D_j + 1.

Its charge is −2, so its coordinate sum is 22. On the square R is (−1,−1,2,1). Its square is 40−4u ≤ 40, where u counts unordered same-line pairs inside the five bads (T²=18·5²+19·5−4u). For a bad b on a line of size n, W'·b is 13+2(n−1) if it misses h, and 6+2(n−1) if it misses j. This follows directly from the full sum product and D_s·b=7b_s+6. Thus T·W'=61+2v, where v is the number of the bads on the unique size-three line. As W'·D_P=−2, W'·D_h=13, W'·D_j=−1 and W'·1=−33,

    R·W' = 22+2v,       (R·W')outside the square = 19+2v.

But every R coordinate is at most six, and its entire negative mass is at most (R²−ΣR)/2≤9 by integrality. The one exterior positive of W' contributes at most six, and *all* its exterior negatives contribute at most nine. This gives at most 15, contradicting at least 19. In particular the contradiction is physical and independent of the other marker stocks, not a numerical near miss or a charge-class confusion.

## Bound for the exceptional physical 8/6 family

Let K mark distinct P admitting six mutually long bads and two mutually long goods simultaneously cross-long to them. Choose only one such family per P. By the [two-good constraint](https://github.com/mxym/math/commit/8c26005efcce9df6ed6a2c1a782ce67d86c9e8f1), all 28 source products are 18 except the two matched good/bad products 16. With S8 their sum, H={h,j}, set

    Z = −S8 + 4D_P + D_H − 2·1.

The direct Gram gives charge four, square 50 (S8²=1296, S8·D_P=208, S8·D_H=26, S8·1=−264). It is zero on P and −2 on H. Its triangular excess is three, two already spent at H; the final unit either gives a third −2 or the only +1. In both cases all other entries are zero or −1. It is non-native since the six-frame coefficients of S8 are 2,2,1,1,1,1. A real field of the three-double type gives at most three choices of H; one with a positive gives just one. Each H fixes P as its two common neighbors. For actual oriented non-native 450 inventories V3, V2 of those respective shapes this yields K≤3V3+V2, **not** a claim that all charge-four cost-50 fields have these shapes.

Alternatively each such P pays two distinct oriented true 024 lines with H negative and P zero in both. Fix an oriented 024 F, with twelve sites of each sign. The number e of edges within each signed shore is equal by counting the cross edges in the neutral eigenrelation. Each positive site of internal degree a has 4+a negative neighbors. Ordered by their two endpoints, all negative pairs have at most 2·binom(12,2)−e common tips together. At least Σ_pos binom(4+a,2) ≥72+8e of those tips are positive. An admissible pair H has two **zero** tips (exactly P), so there are at most (60−9e)/2≤30 eligible H per orientation. With L024 the genuine unoriented neutral inventory this yields 2K≤60L024. Neither of the two 024s is the reverse of the other, since their product is 5.

## Global counting

Combine the thirteen-source exclusion and the six-bad extension with the [full-rank independent chart](https://github.com/mxym/math/commit/5755d6e0406e8c3215314f4af7281e6c7a338d4f). The resulting upper bounds on z for t=6 through 18 are

    6 6 6 5 5 5 5 4 4 4 2 2 1.

For t≤5 use z≤t; t≥19 is impossible. This proves the two assertions in the header as well as t+3z≤27. If N counts unordered short co-positive 337 pairs (radius ≤18), Nbb the subset with two bads, B the genuine 337 population, and H26 the actual bad population (NOT all 026s), give each good weight one and each bad weight 1+s. Deleting the lesser-weight endpoint on each processed short edge costs at most N+sNbb in total. Across the 4158 root pairs P:

    N + 4Nbb ≥ B + 4H26 − 133056,
    N + 5Nbb ≥ B + 5H26 − 153846 − K,
    K ≤ min(4158, floor(H26/6), 30L024, 3V3+V2).

These are mixed prices, not additive separate lower bounds on N. If genuine 024s are absent, or if both of the allowed 450 shapes are absent, then K is zero.

Run `python3 -I -B verify.py`. The checker is standalone, using rank-38 anchor lower rows as in the linked publication, exact individual source Gram matrices and all compatible labeled five-bad choices. The contradiction itself needs only the single five-source sum R, not ten independent optimization runs.
