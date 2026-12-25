# No four genuine 226 records on the same square, at any rank

Zhang, Yongxian

Let T be an induced four-cycle and take one diagonal as P, the other as R. The genuine 226s with their two positive sites at P and zero entries on R number **at most three**, with no rank or palette hypothesis. Consequently the number of genuine double square unsigned supports is bounded by

    D_square ≤ Σ_T w_T u_T ≤ min(198 G444, 3 Σ_T w_T)
            ≤ min(198 G444, 21 G333, 6 G230).

Here w_T counts the actual 333s containing T as a component. This is an upper bound on one price class; it does not exclude all square exchanges or any whole rank. It strengthens the [five-record obstruction and mandatory 11-distance](../2026-12-25-square-wing-020-and-five-record/). The [global uniqueness of an actual 022 wing exchange](../2026-12-25-square-wing-022-unique-cover/) remains available at smaller record multiplicities.

## The would-be fifth field detects the fourth

Use the square encoding: in each of the four ten-site wings a record selects a four-subset (complement of its negatives for a P wing, its negative set for an R wing). Distinct records have half-distance r≥11 by the unconditional square-wing exclusions through true 020. Each wing point has at most five wing neighbors, since its total codegree with the four roots gives wing degree 5 minus twice its cap-neighbor count.

Suppose there are four distinct genuine records U_i. Let a_w be their coordinate frequency at w, an integer between 0 and 4, and put D_X=(3I−A)1_X. The two integral fields

    V = 3D_P+2D_R−Σ_i U_i,
    z = 5V−3D_P−2D_R

satisfy the charged eigenfield relation for V and the neutral relation Az=−4z for z. At P, R, the four caps and all far sites, V has respectively 1,0,−1,0 and z vanishes. The would-be four-subset entries of V are 2−a_w, and z at a wing w has value σ_w[5(2−a_w)−2], with σ=+1 on the P wings and −1 on the R wings.

Using Σa_w=64 and Σa_w²=256−2Σr, the total nonnegative defect is

    Σ_w(a_w−1)(a_w−2) = 144−2Σ_{i<j}r_ij ≤12.

The five possible frequencies a=0,1,2,3,4 give defects 2,0,0,2,6 and absolute z-amplitudes 8,3,2,7,12. A 12-site would require opposite contributions totaling at least 48 among at most five wing neighbors. If there are two such sites their two defects exhaust the budget: the total opposite contribution at either would be at most 12+4·3=24. If there is only one, at most three 7/8-sites remain, giving at most 3·8+2·3=30. So no amplitude 12 occurs.

There are then at most six nonordinary sites, all of amplitude 7 or 8. Each requires at least three nonordinary neighbors of opposite sign: with at most two, opposite contributions total at most 2·8+3·3=25<28. If any exists, both signs therefore require at least three sites, and exactly three of each must be present, with all nine edges of a K_{3,3}. Any two vertices of one side would have three common neighbors, impossible in the given graph. All a_w are thus 1 or 2.

It follows that V actually is a genuine 226: all its wing choices 2−a_w are 0/1 with exactly four ones in each wing, and its other coordinates and charged eigen-relation are the required ones. It cannot equal one of the four records. If it did, in every wing that record would occupy the four frequency-one sites, so the other three would each select four from the same remaining six. Two of those records would then have total half-distance at most 4·2=8<11. Thus V would be a fifth distinct record, ruled out by the cited unconditional five-record theorem. This proves the assertion.
