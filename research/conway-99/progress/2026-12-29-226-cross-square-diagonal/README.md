# Two mate cells at a zero cap: a joint price on adjacent and disjoint one-cap 226 pairs

Zhang, Yongxian

Use the [complete 99-site rooted masks and adjacent-slot invoice](https://github.com/mxym/math/commit/ae42090ee1634b59706b399e88652fbca8b5ae28). Work on an actual SRG(99,14,1,2), and for each oriented c1 source slot (unordered full positive pair, its unique zero cap z) keep at most one genuine 226. Write g for the number retained. On rank-38 L+226 (genuine 018/020/125/127/226/337), at most two mothers share an orientation, so g=n1-Drep of the previous note. Choices of retained representatives may be arbitrary. At z the two other roots belong to distinct mate pairs of the seven in N(z). There are precisely 99·21=2079 keys (z,unordered pair of mate cells). The four possible slots of a key need not all exist. For its k retained mothers M counts pairs whose positives intersect, and H pairs whose positives are disjoint. Over the whole retained family,
~~~
M ≥ 2g−8316,       H ≥ g−4158,      M+H ≥ F(2079,g),
full four-slot keys ≥ g−6237.
~~~
Here F(B,t) is the minimum of Σ binom(n_i,2) on B nonnegative counts of sum t, obtained by balancing. Indeed on the 2×2 grid of slots we count the horizontal/vertical pairs and its two diagonals, respectively. The four pointwise inequalities are M_key≥2k−4,H_key≥k−2,M_key+H_key=binom(k,2),full≥k−3. Every source identifies its one key. On the all-c1 N018≤500 subface H≥3786−Drep, M≥7572−2Drep and the last bound is ≥1707−Drep. None of these lower bounds uses absence of 123; allowing other 226 types affects n1, not the literal slot bookkeeping.

**Actual disjoint-slot signs.** Let p,p' and q,q' be the two physical mate edges in N(z), and take a mother b with positives p,q and c with positives p',q', both with zero cap z. In b, p',q' are negative; in c, p,q are negative. The ten other near sites contain four isolated negatives X for b, X' for c. Let T,T' be their isolated far five-sets of labels with both parents among the respective six sites outside X or X' in the ten. Put x=|X∩X'|, r=|T∩T'|. Their other common negatives are exactly (p,q'),(p',q) in the standard far labels (u,v); at (p,q) and (p',q') only the respectively named mother is negative. All other far negatives have one parent among the corresponding two positives or are in T,T'. Thus for half squared distance s,
~~~
 b·c=−4+2+x+r,       s=28−x−r,     19≤s≤28,
 r≤binom(2+x,2).
~~~
The last inequality counts available pairs among the intersection of the two six-site complements, not necessarily all actual labels.

Let d_v=(3I−Adj)e_v. The two neutral receipts, oriented with pp' positive, are
~~~
A=b−c+d_p'−d_q,          A'=−b+c+d_p−d_q'.
~~~
The two columns in each difference are at nonadjacent sites, so their squared difference is 42; its product with the indicated mother difference is −28. Hence both norms squared are 2s−14. Their sum D_pp'−D_qq' is nonzero and has an odd coordinate at any far label (p,i) in the ten, so the receipts are **distinct even as unoriented axes**.

At z they vanish, at p,p' they are +1, at q,q' they are −1, and at all four far labels (p_i,q_j) they are zero. For A at the ten other near sites the value is −1_X+1_X'. Away from these, its values at remote labels (p,i) are b and at (p',i) are −1−c (each 0 or −1); at (q,i) they are 1+b and at (q',i) are −c (each 0 or +1). Finally at labels with both parents among the ten they are −1_T+1_T'. Thus both A and A' are **genuine signed-unit neutral fields**. The two marked edges are isolated components in their respective signed shores; their triangle cap is the *same* actual zero z. All positive and negative heights of z equal k=6−x. This is not a payment by all true axes of that norm.

On L+226 s19 and s20 would require true 024 or 026, and are absent. At s≤23 one has x≥2: x≤1 gives x+r≤4 by the label bound. In fact at s21 one has x≥3. To see this use the actual charge-three field
~~~
J=d_z+d_p+d_q−b+c,       ||J||² = 2s−3 .
~~~
It is +1 at z, zero at all four near roots, and −2 at the 4−x sites of X' outside X. The direct identity is **J = D_{z,p,p'} − A**, since A=b−c+d_p'−d_q. The triangle has norm 39 and A has signs (0,+,+), giving 39+(2s−14)−28=2s−3. At s21, each −2 site t is in the independent set X'. J+d_t then has charge four and norm 46, with +1 at t. Another such −2 would remain −2 at its nonneighbor. A field of charge four and norm 46 has only one unit of Σ_v y_v(y_v+1)/2, so these two defects cannot coexist. Hence 4−x≤1, k≤3.

**Multiplicity on the marked axis.** Fix an unoriented receipt with an arbitrary sign convention; write pp' for its marked positive edge, qq' for its marked negative edge. The edges determine z as their physical triangle cap. Choose the above naming such that b is the source at the p,q slot for A. For each positive endpoint u let P_u be the negative i labels in its ten (u,i); for each negative endpoint v let Q_v be the positive i labels in its ten (v,i). Each has cardinality five. If V is the complement of X in the ten, the rooted mother has a single exception at each positive root. Therefore
~~~
 P_p = V minus one,             Q_q = X plus one outside X,
 P_p' = X' plus one outside X', Q_q' = V' minus one.
~~~
Consequently |P_p∩Q_q|, |P_p'∩Q_q'|≤1, whereas |P_p∩Q_q'|, |P_p'∩Q_q|≥x: for the first lower bound remove at most two sites from |V∩V'|=2+x; the second includes X∩X'. If x≥2 the two small intersections identify the unique opposite pairing of slots. If x≤1 there are only two opposite pairings possible. In the **retained** family each identified opposite pairing determines the two mothers uniquely, not two assignments depending on their ordering. Neither the companion receipt nor its negative is counted as another source on an identically marked axis. Each source pays two distinct such marked axes; if an arbitrary orientation of one axis is reversed, exchange the roles of the positive/negative edges (the negative of A is recovered by taking c first and swapping the named cells). Thus per marked **unoriented axis** the cap is one at x≥2 and two at x≤1.

Without deleting repeats one must not simply use the preceding caps. A weaker bound there is four per marked axis: additionally identify the positively ordered slot p,q of b. The displayed equation for A fixes b−c, with x+r≤9 potentially undecided common negatives beyond the two known far sites. Two alternative q,p-positive b's would differ at half-distance ≤9, contrary to the all-rank minimum eleven. There are only four choices of ordered slot within the two named cells.

**True-flag and original-coordinate bounds.** In the retained family let H_{s,k} count disjoint sources at this half-distance with common receipt height k. In each *unoriented* true norm-(2s−14) axis f, orient once arbitrarily, and at each zero z of height k let i_+,i_- count its positive- and negative-shore isolated-edge components whose physical triangle cap is z. Then
~~~
2 H_{s,k} ≤ (1 if k≤4 else 2) · Σ_{f,z} i_+ i_- .
~~~
Marks are pairs of opposite-sign edges at the same z, not a product of two graph-wide counts. Every source pays twice and each mark has the just-proved multiplicity. Since i_+,i_-≤floor(k/2), their product is at most floor(k/2)(i_++i_-)/2. Summed over any orientation of each axis, the latter edge sum is bounded by the full raw positive-edge/zero-cap row over **all signed** fields. This yields normalized usable bounds, writing B_n for that raw (++0) triangle count:
~~~
4H_21 ≤ B_28,        2H_22 ≤ B_30,       2H_23 ≤ B_32,
H_24 ≤ B_34,         2H_s ≤ 3 B_(2s−14)   for s=25,26,27,28 .
~~~
For s24, x=0 gives x+r≤1, impossible, so k≤5. At s21 k≤3; at s22/23 k≤4. Across different k of the same n, use disjoint height bins before taking the common worst constant, not the whole B_n once for every k. The eight original-221 rows in increasing n=28,...,42 are 693(344a_i−343a_j) at (3714,3715),(3721,-),(3728,-),(3735,-),(3742,-),(3749,-),(3756,-),(3768,3769); '-' denotes no C subtraction. The earlier mate prices can be imposed simultaneously, not added while claiming disjoint payment from the same signed field. No assertion is made that the raw upper bound is tight or that the full four-cell configuration has been excluded.

Run `python3 -IB verify.py` to check 20160 single-source masks, eight ordered-port orbits and 161280 representatives for the 406425600 labelled disjoint-slot pairs. `python3 -IB atoms.py` replays the same pinned (++0) rows as the adjacent-slot price.
