# Three low-axis physical inventories for true 337s: neutral 028 and charged 339/353

Zhang, Yongxian

**Scope and notation.** Rank 38, no raw neutral 016 or 026. B counts positively charged actual 337s. The [ten-column linear ledger](https://github.com/mxym/math/commit/a3a9eae232793ff2d736c8254c8824e2062232a4) requires at least β(B,8428)≥3978 same-projective pairs on all neutral and charged native recipient axes together. Here we add **per physical axis** quadratic tariffs to its low columns, allowing inter-bin receipts, different roots and nonunit recipients. L_s denotes *ordinary* unoriented neutral lines of square s and Q_s the positive *ordinary* raw charge-three fields of square s. The charged native 339 and 353 recipients have centered squares 28 and 42, respectively. These prices bound genuine pair multiplicities, not just finite labels.

**Neutral h²=28.** Take two physical h-receipts b_i−c_i=b_j−c_j=h. Write d=||b_i−b_j||²/2, F=±(b_i−b_j), g=−1−b_i−c_j. The charge formula gives 7≤d≤27, d≠8,13, and raw cost(g)=87−2d. The following are joint alternative upper prices on the number N_d of pairs within this one physical h:

    d≤13                    Q_(87−2d)
    d=14,15,16,17           (2,1,2,3)_d · Q_(87−2d)
    d=18,19,20              2 L_(2d)
    d≥21                    L_(2d).

In fact d=20 also has coefficient at most 2 as displayed even though distinct translate half-distances are already only seven. Proof: at fixed g,h the complementary W-line has W²=2d and the actual neutral halves (W_i±W_j)/2 of distinct completions both have square ≥14. The first two rows are exactly the W proof previously established [for the 042 ledger](https://github.com/mxym/math/commit/4818fa47705778cd323e96331504427f4109d1e1); it did not depend on the length of h. At fixed h and F a pair specifies a translated rectangle on prescribed perpendicular sides. Its center m has 4m²=104−2(14+d). In two different translates m−m' is neutral integral nonzero and m+m' is a folded charge-three center of square ≥22. Thus the half-distance between the translates is at most 41−14−d. For d≥21 this is <7, hence global uniqueness; for d≥18 it is ≤9, with only half-distances 7,9 allowed. An all-7/9 triangle is impossible by the true 014/018 angle restrictions as proved in the 042 ledger. This is an upper over all original bins at once, regardless of the root pattern of the physical 337s.

**Charged recipient E.** Let E=x_i+y_i be a fixed naturally folded charged native sum of centered 337s, with E²=2r. Every splitting gives an unoriented line z_i=(x_i−y_i)/2 in E-perp. For two different splittings put f=z_i−z_j, F=z_i+z_j after orienting to give f²=2d≤F²=2D. These are actual nonzero integral neutral fields (x_i−x_j, x_i−y_j), perpendicular, and d+D=52−r. Neither d nor D may be 8 or 13. An unordered pair of splittings is specified by the unordered perpendicular lines ±f,±F and E: the four corners are (E±f±F)/2, and opposite corners form exactly the two original splittings. In particular, if d=D, f and F are still **two distinct** lines and must both be counted, even if choosing a sign of an individual z_i interchanges them.

For N_d the unordered splitting-line pair count at this lesser half-cost, define
K(d)=1 for d≤13, K(14)=2, K(15)=1, K(16)=2, K(17)=3, K(18)=2, K(19)=5. When r=14 (charged 339), d≤19; when r=21 (charged 353) d≤15. On each actual charged axis we now have

    N_d ≤ K(d) L_(2D)                 if d<D;
    2 N_19 ≤ 5 L_38                  at equal d=D=19 (only charged 339).

When both costs are ≤19, also N_d≤K(D)L_(2d) if d<D, by swapping the two roles. Only actual neutral lines perpendicular to E can be used. No such charged-353 ticket has an inverse price >2; for charged 339 even the equal-cost case has price 5/2 after counting both physical axes. The two alternative estimates for one class are intersected, never added.

To prove K, fixing E and an orientation of F leaves the complementary possible neutral lines W=f of squared length 2d. Distinct W_i give distinct endpoint-pair completions; (W_i±W_j)/2 are actual nonzero integral neutral fields. For d≤17 the same neutral-half and Fano-sign arguments as above apply.

**New last two complementary lengths.** When d=18, write u_i=W_i/2, of square 9. The possible neutral-half squares are (14,22) or (18,18); hence u_i·u_j=±2 or 0. Two neighbors both nonorthogonal to one u_i can be oriented to give product +2 with it, so the two genuine Fano differences u_i−u_j,u_i−u_k have product 5+u_j·u_k in {3,5,7}, impossible. If instead both neighbors are orthogonal to u_i, the corresponding true 018 sums can be independently oriented on those neighbors to give product 9+|u_j·u_k|, equal to forbidden 9 or exceeding the upper 10. A triangle must have a vertex with two incident edges of the same kind (orthogonal or nonorthogonal), so at most two lines exist.

When d=19 the neutral halves have costs (14,24) or (18,20), giving W_i·W_j=±10 or ±2. Every triangle has negative sign product. Otherwise switch to all positive in that triangle and take its vertex incident to two edges of the same absolute type. In type 10 its two short Fano differences (W_i−W_j)/2,(W_i−W_k)/2 have product (38−20+(2 or 10))/4, i.e. 5 or 7. In type 2 the corresponding 018s have product (38−4+(2 or 10))/4, 9 or 11. Each is impossible. For ≥3 lines we can thus orient all actual products to be negative. Let H be the graph of products −10, with −2 on all other pairs. Each high edge ij gives a genuine Fano (W_i+W_j)/2. On two vertex-disjoint high edges, these Fanos have product −2−2k, with k the number of high crossing edges. Values at k≥2 are −6,−8 or −10, neither allowed by the real Fano angle list nor equal to a coinciding line (absolute product 14). Therefore k≤1.

At d=D=19, the fixed axis F has square 38≡3 (mod 7), nonsquare. In the original six-space of square determinant, F-perp is nondegenerate of dimension five and nonsquare determinant. All W_i are perpendicular to F. For any six candidate lines their Gram has diagonal 38 and entries −10/−2. Modulo seven it must have rank ≤5, and every nonsingular 5-by-5 principal minor must have nonsquare determinant because it spans the full F-perp. The checker tests all 2^15=32768 labeled edge sets: remove the disallowed physical Fano crossings, then take exact modular ranks and determinant classes. None survives. This proves K(19)=5 as an upper, **only used where the fixed complementary F has square 38**. No numerical eigenvalue or heuristic graph sampling is involved.

**Insertion in the joint ledger.** For each actual 028, 339 or 353 recipient let U be the sum of the right-hand sides above across its admissible d (intersect alternatives/capacity restrictions first; at d=D take the floor of 5 L_38/2). If it supports n actual 337 pairs, then binom(n,2)≤U. Thus in the physical-axis sum replace its earlier coefficient by the minimum of the earlier bound, floor(B/2), and floor((1+sqrt(1+8U))/2). Multiply by native *recipient* counts only after selecting applicable upper stocks; auxiliary L and Q in U are ordinary fields, not necessarily native. The same auxiliary fields may be reused across different recipient axes. No claim is made that all low axes are exhausted or that the 3978-pair requirement yields a contradiction.

Reproduce: `python -I verify.py` (standard library).

