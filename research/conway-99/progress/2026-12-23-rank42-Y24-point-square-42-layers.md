# Forty-two further complete W layers by actual positive-site square pricing

Zhang, Yongxian.

Same rank-42 no-Fano M51/Y24 chart, notation, original 143-column source, and phase order as the preceding fourteen-layer result. Starting at W=564/563/564/565/566, the first inventories not excluded by this proof are (by t=0,1,2,3,4) **578,579,582,583,584**. Thus 7+8+9+9+9=42 further entire W layers fall, with no assumption on E,R,T or additional local orbit. Necessary W intervals become [578,614], [579,611], [582,610], [583,609], [584,608], with the indicated parity. The controls at each new lower endpoint are not realizations.

## Counting the actual 028 second moment

Let P_y=# genuine native 123 fields positive at y, a_y the number of the 51 Hoffman cocliques containing y, X=Σ_y a_y²P_y, and SV=S·V. For each field f use δ_f=h_f−l_f and consider the oriented g=f−D_y at every positive y. By the preceding paper these maps give distinct oriented 028s. Single-double fields (only one −2, no +2) also contribute their negatives. Double-double fields have opposite orientation already present. Write B=Y028/98, i.e. the whole 028 second moment in S direction divided by 98. We may discard all other sources. A pair (f,y) with no neighboring positive at y contributes (a_y+δ_f)² to this lower bound for B, and an endpoint of the marked positive edge contributes half that value. The halves account exactly for orientations, even when the two projections vanish.

For any four or six distinct stations U we have
 Σ_{y∈U}a_y ≤ (34/3)|U|+sqrt(D*[3|U|+|U|²/9]/7).
Indeed Π=(3I−A+J/9)/7 is the projector on the −4 eigenspace. S∈imΠ, S_y=34/3−a_y, ||S||²=D, and |Π1_U|²=(3|U|−2e(U)+|U|²/9)/7. Let K4,K6 be integer upper bounds on the displayed expressions for four and six sites respectively, and set k=max(K4, ceil(3K6/4)).

An unmarked f (independent positive shore) contributes at least (3/5) Σ_{P_f} a_y² − k l_f. For δ≥0 this is immediate; if δ=−b<0 then b≤l_f, and per site (a−b)²≥(3/5)a²−(3/4)ab since b²−5ab/4+2a²/5≥0. Sum and use K6.

For each marked pair f,f′=D_p+D_q−f, put b=a_p+a_q, d=a_p−a_q, and x=δ_f+b/2, so δ_f′=−x−b/2. The four positive sites of f outside p,q and the four of f′ are disjoint, since (D_p+D_q) cannot take value 2 elsewhere. Write U,V for the nonnegative sums of a over these two four-sets (so 0≤U,V≤K4); X8 is their sum of squares. Their total contribution to B is
 X8−b(U+V)+2b²+2x(U−V)+10x²+d²/2.
Here 8x² comes from the eight single-double terms, 2x²+d²/2 from the half-weighted four endpoints. Completing the square gives a lower bound with 2x(U−V)+10x² replaced by −(U−V)²/10. The contribution of this pair to X is X8+b²+d². As X8≥(U²+V²)/4 and d²≤b², the deficit (3/5)X_pair minus its B contribution is at most
 b(U+V)−UV/5−13b²/10.
This is at most K4*b. For b=0 it follows at once. Otherwise maximize the bi-affine part over (U,V)∈[0,K4]²; only corners need be tested. The two-positive corner uses K4²/(5b)+13b/10≥K4 by AM-GM (4·13/50>1).

Let L denote total low native123 flags and H_m total high flags on marked fields. On each host C, the marked pair has δ_f,C +δ_f′,C=−|C∩{p,q}|, since D_p+D_q=f+f′. Thus L−H_m=Σ_{unmarked} l_f+Σ_{marked pairs} (a_p+a_q). The established 339 low-to-high gate with fixed host from the fixed-Hoffman price theorem (`404b4ca3738aad66b8b1adaf28ca32cb6c88b485`, or the local formulation in the four-upper-layer paper) gives L−H_m≤3R. Summing the preceding two estimates yields the universal physical inequality
 B ≥ (3/5) X − 3 k R. (1)
This does not assume all positive roots are dark.

## Exact global price and convex envelope

The five frozen nonnegative integer-priced certificates use the same local 143×17 coordinate table and thirteen global population identities as the preceding paper. Their new objective is X+40 SV. After subtracting 40 S_min, they lower-bound
 Z = X+40(SV−S_min), S_min=7(34F−9R)/3.
The old static dual-verification steps for local prices, signed exact equalities, and negligible rational residuals in the thirteen nonnegative free slots apply unchanged. Each residual in the size m_a of occupation bucket a has a known exact price r_a. It is expensive to use 99 times the worst r_a. Instead minimize Σ m_a r_a subject to Σm=99, Σam=1122 and Σa²m=D+12716. The fixed-mean simplex has extreme points supported on a pair (a,b), 0≤a≤11, 12≤b≤51. At such an extreme, the second-moment / cost point is
 (1122(a+b)−99ab, [(99b−1122)r_a+(1122−99a)r_b]/(b−a)).
The lower convex hull of the 480 such points provides the exact continuous minimum at the actual second moment, hence a valid lower bound for the true integer bucket sizes. The standard-library verifier builds this hull using rational arithmetic; it does not trust an optimizer or require SciPy.

Finally, the nine-shell frame gives 98B+SV²/q≤14(W+t)D. Our fixed prices certify Z≥z, and SV≥S_min>0. Choose α=min(3/5,S_min/(1960q))≥0. From B≥0 and (1), B≥α X−5α kR. Also SV²≥S_min²+2S_min(SV−S_min) ≥S_min²+98q*40α(SV−S_min). Combining,
 14(W+t)D−S_min²/q ≥98 α (z−5 kR).
The verifier tests every E,R,T consistent with elementary prior inventory conditions, for every one of the 42 asserted W layers. Each violates this necessary inequality. The five first remaining W all give nonempty relaxed controls.

**Replay:** place the .py and ASCII .prices next to one another under the same basename; `python VERIFY.py` reproduces all five ranges using only the standard library. Optional `python VERIFY.py NINE_SHELL_FRAME.py rank42-one-fano-rich.tar.gz` authenticates the same public harmonic sources and independently checks all 143 station-coordinate formulas by rational elimination. The archive and nine-shell script provenance are pinned in the fourteen-layer proof (`3040df545778d80852d8c776b5b5c9584549996d` is the nine-shell paper). The raw price compression changes only storage, not the integer coefficients.

Independent exact replay completed all five phases, reproducing 578,579,582,583,584 as the first remaining W, with 42 complete new excluded layers. The entire encoded 143×17 point-coordinate table is identical to the independently verified full source derivation in [the preceding fourteen-layer result](https://github.com/mxym/math/commit/7de29706851bbb9ab89b8c9e711b46fdcc868108). All price arithmetic was replayed from fresh files.