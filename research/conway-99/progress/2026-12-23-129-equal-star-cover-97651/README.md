# At least 48,826 vertex-disjoint equal-star pairs among true 129 fields

Zhang, Yongxian

In the rank-38 remaining seven-family face (no genuine 018, 026, 024, 228 or 230), let X be the simple graph of true charge-one norm-29 fields. Join two distinct fields when they have at least one identical signed star at a common isolated positive root. In particular two vertices are counted once regardless of the number of shared roots. **Every vertex cover of X has at least 97,651 vertices; every maximal matching has at least 48,826 edges.** Thus there are at least 97,651 distinct unordered pairs altogether. This is an existence result for actual field pairs, not a bound on distinct difference vectors, a demand that all differences are small, or a nonexistence proof.

Let U be the number of genuine 129s and U4 the number whose nine positive sites span four edges. The original physical stock proof establishes that the positive shore is a matching plus isolated vertices, so every field except those U4 has at least three isolated positive roots. A four-edge field has one. Also U4≤10 G335 by the physical 335 inverse theorem; G335 denotes the actual raw stock in this normalization. There are K=99·binom(14,6)=297297 literal isolated-positive-root signed stars.

Take any vertex cover C. Among fields outside C no two share any flagged star, hence they use at most K different stars. They use at least 3(U−|C|)−2U4, even if some four-edge fields lie inside C. Therefore
\[
 |C| \ge U-2U4/3-K/3\ \ge U-\tfrac{20}3 G335-99099 .
\]
The new whole-face 144-coordinate certificate gives
\[
 U-\tfrac{20}3G335\ \ge
 \frac{15282303343382464124859309714468072907194766571}
 {77674074425465538398904777272086551709733}
 =196749.0885\ldots .
\]
Subtract first and then round the *integer cover size*, giving |C|≥97,651. Do **not** round U−20G335/3 itself to 196750 as if that quantity had to be an integer. The ceiling computed by the verifier is used only after the integral shift in the vertex-cover conclusion. The endpoints of every maximal matching form a cover, proving the stated matching bound. In particular deleting fewer than 97,651 fields cannot destroy all equal-star pairs. No common-root multiplicity cap is needed here.

The standard-library verifier uses the exact same 144-coordinate physical model and original pins as the [true129 stock proof], with 137 signed equality or nonnegative inequality terms including the constant. The prior checker verifies the ordinary station and absence definitions; its certified row 3U+10G335−E≥0 is justified by the same four-edge physical inverse. Run: python verify.py prior-true129-stock-verify.py prior-middle-verify.py input0 ... input7. All nine prior model files, plus the prior true129 verifier, are hashed. Computing an improving exact dual used no extra rows about special wings or a particular candidate graph. This replaces the previous 87,642 total-pair lower bound by a stronger vertex-cover statement.
Independent exact replay: the 137-term rational certificate passed on the original 144-coordinate inputs and reproduced the exact displayed fraction, integer vertex-cover bound 97,651, and maximal-matching bound 48,826. The fractional objective itself has not been rounded to an integer.
