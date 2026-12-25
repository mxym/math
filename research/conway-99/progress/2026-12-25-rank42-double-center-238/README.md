# A common-center 238 field closes four entire angle-nine geometries

Zhang, Yongxian

This is a direct argument at the selected rank-42 unique-extra-123 endpoint N=412. Assume two distinct oriented 022s q,w of inner product 9, both doubly matched (e=2), with the same blank center x, three common positives A and six common negatives B. Negative charges are oriented as in the [two-axis theorem](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). That theorem establishes the inputs below; no support-board enumeration, floating point, or solver is needed.

Write P_q=A∪X, P_w=A∪U, Q_q=B∪Y, Q_w=B∪V. Here X,U have eight vertices each and Y,V five each. These six classes are disjoint and leave 64 sites, among which is x; write O for the **other 63**. The directed positive-to-positive count is 17. B is isolated in both negative shores. Y and V each contain a 2K₂ and one isolated site and are joined to one another by a perfect matching. Each V-site has q-height exactly one, with all four edge endpoints seeing their unique q-positive in A; likewise each Y-site has w-height one and its four endpoints see A. Thus there is either no edge between X and V or exactly one, incident with the isolated V-site; denote this count by ε_V. Similarly ε_Y counts edges between U and Y. These are *cross* edges, not the Y–V matching.

Let t_q and t_w count the members of A that belong to a positive matching edge in q and w respectively, and d count the edges internal to A. The numbers of internal edges on X and U are e_X=2−t_q+d and e_U=2−t_w+d. The genuine 026 z=q−w has positive shore X∪V and negative shore U∪Y. The two induced matchings have equal size at most three by the two-axis theorem. Consequently

    0 ≤ e_X+ε_V = e_U+ε_Y ≤ 1,    and    t_q−ε_V = t_w−ε_Y.

These cardinalities allow ten a priori ordered tuples (t_q,t_w,ε_Y,ε_V,d). The result is that exactly six remain *unexcluded by the test*.

## A field that detects the doubly high exterior

Let D_S be the sum of the actual stations d_s=3e_s−1_{N(s)} over S. Form the two genuine fields

    H  = 4q+5w + D_B−D_{P_q}−D_{P_w}−2·1,
    H′ = 5q+4w + D_B−D_{P_q}−D_{P_w}−2·1.

Both have charge two and square 38. For a short verification, the directed edge counts among B,P_q,P_w are given by the symmetric table with diagonal 0,4,4 and off-diagonals 24,24,17. Each B-site is isolated and sees four positives on either axis. Use D_R·D_S=2|R||S|+21|R∩S|−7E(R,S), where E counts directed incidences. The neutral q,w have inner product 9 and station products 7q_s,7w_s. Folding the initial charge −16 by adding −2·1 gives charge two. The checker computes both norms from this integer table.

Any such 238 takes values only in {−2,−1,0,1}. A +2 would give the absent 125 by subtracting its station; larger positives give a charge-one square below 23. Adding the station at any entry at most −3 gives a charge-three square below 33. Since the coordinate sum is −22, the sum of v(v+1) is 38−22=16: in each field exactly eight coordinates are +1 or −2.

For a site in O let k,l be the q- and w-heights (each one or two) and b its number of neighbors in B. There both fields are k+l−b−2. In particular **every simultaneous height-two site sees B**, since otherwise both fields would be +2. Also b≤min(k,l), so neither field is −2 there.

The 35 known sites and the center account for the eight distinguished entries as follows. On A the common value is 1+p_q+p_w−b, where p_q,p_w are the local positive matching flags and b is the B-degree. Call C_A the number of these three sites whose common value is +1 or −2. On B both fields vanish. On X the values are H=−1+p_q+δ, H′=p_q+δ, with δ=1 only for a possible V-neighbor. Indeed the w-height is the B-degree plus δ. Thus **the single optional landing, if present, is not a q-positive matching endpoint**, because H′≤1. The symmetric statement holds on U, where H=p_w+δ′ and H′=−1+p_w+δ′. On Y the values are H=−1+p_−, H′=−2+p_−, where p_− is the q-negative matching flag. On V the two formulas are exchanged with the w-negative flag. At x, H=H′=−2.

Count the +1 and −2 sites in H. Exactly two negative doubles occur outside A and O: x and the isolated site of V. The +1 sites in the known portion outside A and O are precisely 4−t_w+ε_Y of the U-sites (the optional landing cannot coincide with a matching endpoint). The remaining exterior positives are therefore counted **exactly** by

    P_out = #{v∈O : H_v=+1} = 2+t_w−ε_Y−C_A = 2+t_q−ε_V−C_A.

But N(x) lies entirely in O, and (AH)_x=−4H_x−4=4. No neighbor value exceeds +1. Hence P_out≥4, giving the board-independent necessary inequality

    t_q−ε_V = t_w−ε_Y ≥ 2+C_A.

In particular t_q and t_w are at least two. If either is two, its corresponding optional edge cannot be present. Of the ten initial geometries, the four (1,1,0,0,0), (1,2,1,0,0), (2,1,0,1,0), (2,2,1,1,0) are entirely excluded. The remaining six are (2,2,0,0,0), (2,2,0,0,1), (2,3,1,0,1), (3,2,0,1,1), (3,3,0,0,1), (3,3,1,1,1). These are geometry parameters, not six actual graphs.

Always 4≤P_out≤5. Unless t_q=t_w=3 and both optional edges are absent, C_A=0 and P_out=4. In that equality case all four exterior positives lie in N(x), and there are no negative entries of H anywhere in N(x). In the one exceptional geometry C_A≤1; even there at most one exterior positive can be outside N(x), and at most one negative unit can lie in N(x).

Run `python3 -I -B verify.py` for the arithmetic and the exhaustive ten-to-six parameter check. This does not eliminate all common-center angle-nine pairs, all e=2 axes, the endpoint, or rank 42.
