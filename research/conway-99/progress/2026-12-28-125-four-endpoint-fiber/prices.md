# Optional independent station prices, including the rank/palette-free upper bound nine

Zhang, Yongxian

Fix m distinct genuine 125s at X; the three extra positives R_i are private by the [five-key theorem](../2026-12-28-125-five-positive-2k2-key/). Put R=union R_i. For each exterior vertex v of B_h set b=deg_B2, l=deg_B1=8−2h−2b, j=deg_B0=6+h+b. Let u=[v in R], t=# sources negative at v, g=deg_R(v), a=sum t(z) over the *B1* neighbors of v. For h=0, t=0 and u∈{0,1}; for h=1, t∈[0,m] and u=0; for h=2, t=m and u=0. The sum field equations give exactly

    m h + g − m b − a = −4(u−t)−2m.

Thus a is known and lies in [0,ml]. Also 0≤g≤min(j,3(m−u)): a private R vertex cannot see its own independent R triple.

Each true 125 here has exactly two positive edges. The [zero-centre conservation law](../2026-12-27-125-zero-centre-graph/) says that its number of zero vertices with two positive neighbors, **plus** its number of negative vertices of negative degree two, equals 2: b_old+3 l_old=2−h_old forces l_old=0. No zero therefore sees three positive vertices. On B0 this implies g≤2(m−u), and the number of zero two-centre payments at this station is at least max(0,g−(m−u)). If u=1, b≤2 from the five-key neighbor count. On B2 every membership is negative, and its degree in the negative graph equals its private R_i-degree, between b and 2. Thus g in [mb,2m] and negative degree-two payments ≥max(0,g−m).

On B1 let z=sum deg_R_i(v) over the t sources in which it is negative. For each such membership deg_R_i=1+b+deg_{L_i}(v)≤3. For a zero membership deg_R_i=b+deg_{L_i}(v)−3 is 0 or 1. These are direct rearrangements of the individual field equations. Hence max(t(1+b),g−(m−t))≤z≤min(3t,g). The residual L_i incidences z−t(1+b) and (g−z)+(3−b)(m−t) must not exceed lt and l(m−t), respectively; b>2 is forbidden when t>0. The zeros at v contribute exactly g−z two-centres and the negatives contribute at least max(0,z−2t) degree-two payments. The resulting station price beta is nonnegative in all three layers, and throughout the graph sum beta≤2m.

The checker uses exactly 18 linear equality margins for these types (in this order):
1. The three B_h masses 53,32,10; sum u=3m and sum_{B1}t=8m.
2. The two handshakes sum_{B0}b=sum_{B2}j and sum_{B1}b=sum_{B2}l.
3. The three handshakes for deg_R: sum g in each layer equals sum_R j, l, b, respectively.
4. The three weighted handshakes for a: sum a in the layers equals sum_{B1} tj, tl, tb, respectively.
5. Twice the pair-common-neighbor B2 equation gives sum (2·binom(b,2)+[h=2]b)=100, since X already pays 40 pairs. Similarly sum(2·binom(g,2)+ug)=4·binom(3m,2), as X sees no R. The mixed B2×R and B1×R codegrees give sum (bg+ub)=60m and sum(lg+ul)=192m: the subtracted edges between sets are restored by ub and ul.
6. The 3m private positives require six negative neighbors apiece in their own fields, hence sum_{B1} z + sum_R b =18m.

For m=10 the stored rational price on these margins proves sum beta≥305/13>20. This excludes ten distinct fields at X **without any rank or palette assumptions**. For m=3,4,5 separate prices give sum_{B1}binom(t,2)≥1,20/3,16, respectively, as a check on the independent structural proof. Each certificate checks all local types, not a sample. The respective table sizes for m=3,4,5,10 are 111,152,180,202. No survivor or optimality claim is inferred from a relaxation. Prices use integers scaled by 18,156,260,520, respectively. Run `python3 -IB verify.py`.
