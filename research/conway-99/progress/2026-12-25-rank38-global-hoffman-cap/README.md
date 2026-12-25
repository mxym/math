# Global native Hoffman cap and 140 unusable native 042 directions per eight-intersection

Zhang, Yongxian

In rank 38 let J=C222 be the number of original-native Hoffman 22-cocliques, counted once, not G222 and not the average over extensions. Let A=C042/2 be the number of *unoriented* original-native neutral 042 axes, S=C123−99 the native unit 123 population, E their positive-edge total, U the *unoriented genuine* native 028 stock. Then **J≤48, with no marker absences**. In fact there is a restored restriction effective at every stock combination; if ordinary 016,024 and positive-charge 337 are absent then **J≤33** even when 121 is present. This is not a closure of an entire rank nor of one of the four large 018/026 entry branches.

## Real Hoffman pairs and two disjoint 042 families

Write w_K=−1_K. A pair of distinct original-native Hoffman blocks intersects in 1 or 8: their neutral difference has square 44−2s, a nonzero multiple of 14 and at least 28. Let m1,m8 count unordered pairs, m1+m8=binom(J,2).

At s=1, y=w_K−w_L is a genuine 042 whose two 21-site shores are independent. Its positive and negative signs together determine the pair uniquely: any two native Hoffman extensions of the same shore would share at least 21>8. On w_K this direction has height 21. It cannot arise as a difference of genuine 026s if those endpoints have ternary Hoffman heights. In particular this applies on the pure face with no 016,024,121,337. Here and below height is the unscaled dot product; “ternary” means −7,0,7.

At s=8, y=w_K−w_L is a genuine 028 with independent shores, also determining its unordered source uniquely (14>8). In particular **m8≤U**. Fix its sign, and take p∈K outside L and q∈L outside K with p,q nonadjacent. Each p sees four points in L by the Hoffman affine row, all outside the common eight, so there are exactly 14·10=140 ordered choices in this fixed orientation. For every choice put h=y+d_p−d_q. Its square is 28+42−28=42. Its sole positive double is p, sole negative double is q: both shores of y are independent so no other singleton on the positive shore can be increased by adjacency to q, and likewise on the negative shore at p. Thus the only two doubles recover p,q, then y, then the source pair. Reversing sign reverses the orientation and creates no extra unsigned line. This gives exactly **140 distinct nonadjacent-opposite-double 042 lines per unordered pair**, with no overlap between pairs or with the preceding unit family. Moreover
```
h=(w_K+d_p)−(w_L+d_q).
```
Both summands are actual *native* positive-charge cost39 since p∈K,q∈L. They have mutual product 18. Hence h has product 21 with the first such station. On the pure face every genuine 026 has ternary products on **all** native 339s, not only the literal triangle stations, by the [physical-station proof](https://github.com/mxym/math/commit/9c11110badcbedffb2192da4544703811455cbd3). So none of these 140 per pair can pay r21. The inclusion as real 042 stock does not require these absences.

The site incidences also imply a universal convex price. The counts n_p of native blocks through p have sum 22J, and Σ n_p²=22J+2(m1+8m8)=J²+21J+14m8. By Cauchy on 99 sites,
```
m8 ≥ (5/18)J²−(3/2)J.
```
The exact integer version uses the minimum of Σ binom(n_p,2) on 99 integers with fixed sum. Equivalently if 22J=99a+b, then 7m8≥(99−b)binom(a,2)+b binom(a+1,2)−binom(J,2). For further discrete bounds this is applied directly to J native blocks or any selected subset of them.

## Disjoint physical stock: count 140m8 exactly once

We import the following previously proved **physical constructions**, not the numerical six-type assumptions once used with them.

* The magnitude-three family has 4158+76S unoriented members. The [real monochromatic triangle family](../2026-12-21-native042-angles-and-337-no-triangle.md) gives at least 949 additional genuine lines, each with a literal triangle of absolute sum three. These are disjoint; the independent s=1 lines above have no such triangle.
* [The two actual Hoffman constructions](../2026-12-21-native042-Hoffman-disjoint-stocks.md) give 385J lines with two adjacent same-sign doubles, and 770J lines with a single double and a monochromatic triangle. Of the former, exactly 154J have the cap in K and hence triangle sum 3; the other 231J need separate handling. These are disjoint from each other, from both H-pair output families above (nonadjacent opposite doubles or an independent unit), and from the previous stocks.
* For every native unit028 with e edges on either shore, opposite nonedge station shifts have total distinct count at least 140U−6Σe, with the sum over unoriented true lines. Here Σe≤5(U−m8): all m8 Hoffman differences are independent-shore, all remaining sources have e≤5. This is the [physical opposite-edge collision price](../2026-12-21-last-six-native339-Hoffman-prices/edge-prices.md) and [unconditional 028 shore bound](../2026-12-21-last-six-native28-edge/README.md). In detail, over oriented sources there are 140−2e flags per source, and each anticomplete pair of opposite internal edges causes at most two collision losses; an internal edge misses at most two whole opposite internal edges. The reversal-symmetric oriented inequality divides by two. Thus this family has at least 110U+30m8 lines. **It already contains the 140m8 injections. Do not add 140m8 again.** Every member contains opposite nonadjacent doubles, unlike both single-Hoffman families previously listed.
* The [separate genuine native123 pivot construction](../2026-12-21-last-six-native339-Hoffman-prices/station-source.md) supplies another 66S−53E unoriented axes. The double sign convention in that proof has been divided by two. Its two nonadjacent isolated positive pivots and its unique negative pivot missing both rule out every genuine-028 inverse; and it is disjoint from the two older Hoffman families and triples. It is nonunit, so cannot meet either family of unit 042s. Its only shell-shape hypothesis is the already general native unit123 fact e(P)≤1 plus rank-38 absence of native014; no marking-palette or 337 hypothesis is used. See [the original-class inventory proof](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962).

Hence the entire-rank, actual-axis necessity is
```
A ≥ 5107 + 142S−53E + 1155J + 110U + binom(J,2) + 29m8 .
```
Separately, on the pure true-026 face **the number of distinct native 042 axes actually usable by an r21 pair** is at most
```
A − 5107 − 76S − 924J − m1 − 140m8 .
```
Only the groups known unusable were subtracted here. In particular neither the entire 110U+30m8 stock nor the entire 1155J is deducted from usable axes. A bound on distinct axes does not by itself bound their total number of uses across residue bins.

An independent physical supply bounds the same free cells. Let P2_flat be the number of unordered pairs of genuine native123s b,c of dot product 2 with both fields ternary in their **coordinate sum on every actual triangle**. Then h=b−c is native042, has no magnitude-three coordinate and no triangle of absolute sum three, but has product 21 with b and is unusable. At fixed orientation of h there are at most three such ordered pairs, even without flatness. Indeed for different starts b_i,b_j their native half-distance t≥14, and b_i+c_j has charge two and square 50−2t≥22. Thus t=14 and all cross sums b_i+c_j for i≠j are actual negative Hoffman indicators. If there are at least three starts, at any h-zero site none of the b_i can be positive: all remaining c_j must there be −1, and any two remaining endpoints would give a cross sum −2. At a positive-single site at most one b_i can be positive, and at a negative-single site at most one c_i can be positive. Let u,v be counts of positive and negative doubles of h. Four starts would require 4(6−u)≤21−3u−v and 4(6−v)≤21−u−3v by the two singleton shore sizes, which is contradictory. Three starts further force three Hoffman cross sums pairwise meeting in eight, their differences being genuine native 028s. Consequently the last m1+140m8 deduction in the usable-axis inequality can be replaced by max(m1+140m8,ceil(P2_flat/3)), **not their sum**; these two new families need not be disjoint. No positive lower bound for P2_flat is assumed here.

## The surviving adjacent doubles: twice counted by real 234s

For scope here assume no raw 016,024,121,337. An r21 difference with same-sign adjacent doubles is, after a unique sign, d=D_F−w_K, where F is its unique graph edge of positive doubles and K a native Hoffman. At an actual pair take x−z=d. Then x and z have opposite extreme values at both endpoints of F. The cap of F avoids K: if inside K then d sums to three on this triangle, exceeding the difference of ternary heights. Define g=w_K+x=D_F+z. It has square 34 and positive charge two, and is a genuine signed-unit field: a positive or negative double would give 121 or 337 by its station shift (or a still lower impossible charge cost). Its six positives include F.

For a fixed such g, all native Hoffman choices K are precisely genuine splittings x=g−w_K with K missing P_g, meeting its 28 negatives in 15 and its zero sites in 7. Indeed squared norm 26 means w_K·g=15, and no K-positive hit is possible since x would have a double (every ordinary 026 is genuine here). Thus two such K meet in at least 15+15−28=2 points and so in exactly 8. Their x's form a complete graph of genuine native 028 short edges. For each positive edge F in g, z=g−D_F has norm 26. Any further positive adjacent to F would make z nonunit; hence the six positives induce a matching, with e_g≤3. When m_g≥1 admissible Hoffman exists, every positive-edge cap of g is negative (inspect z); it cannot lie in any such K, since an internal positive edge of x has its cap negative (unit026 matching and no zero cap when 337 is absent). Different positive-edge caps are distinct: using the 026 g−D_F, any other positive edge F' must retain a negative cap, impossible if its cap meets F. For m_g≥2 restricted intersections bound Σ binom(site occupancies,2)≤8binom(m_g,2) on the 28−e_g allowed negative sites. This is a check of actual multiplicities, not a need to count every g in the shell.

Each physical 028 receipt from an H8 difference has exactly two such 234 records: its two oriented readings lift to g,g' with g+g'=w_K+w_L. Each actual adjacent-double r21 receipt similarly lifts to two with g+g'=w_K+D_F, using (x,z) and (−z,−x). The fields are distinct because equality would identify the two 026 lines projectively. For either type the physical difference recovers its unordered station pair uniquely as above, so there is no further inverse label.

Consequently for any accepted forest, writing f14_H8 for the r14 edges on H8 directions and f21_adj for same-sign-adjacent-double r21 edges, each g with m_g≥1 has only m_g+e_g eligible vertices in its marked subgraph, and
```
2(f14_H8+f21_adj) ≤ Σ_{m_g≥1}(m_g+e_g−1).
```
When all r14 have been contracted first, the m_g Hoffman lifts already form one connected piece, giving separately 2 f21_adj≤Σ_{m_g≥1} e_g. These are real pair-graph receipts. Counting G234 times an unverified arbitrary number of different labels would lose both the double reading and the already-connected Hoffman clique.

## Certified thresholds, and what they actually exclude

The two rational 221-coordinate certificates are independently replayable with the preceding hash-pinned atlas. They use the convex tangents J²≥(2k+1)J−k(k+1) valid for all nonnegative **integer** J, the physical rows above, S−E≥0, and the previously published [rank-38 cap 56 unoriented Fanos](../2026-12-24-rank38-eight-and-fiftysix/README.md) i.e. G014≤112. For the universal J≤48 we provide additionally a redundant certificate **not using that Fano bound**. In the second main price remove the only three signed absence rows instead of assuming them, to obtain
```
J ≤ c0 + p16 D + p24 L + p337 B
```
where the checker prints the exact fractions; c0 is between 33 and 34 and the coefficients are positive. Here D=G016/2, L=G024/2, B=G337. This applies across the entire rank. In particular all J≥49 stocks are excluded universally, and all J≥34 stocks with D=L=B=0 are excluded, without assuming G121=0. On D=L=0 the [mixed-pool lower price](https://github.com/mxym/math/commit/5d9bd8c966ed132b47318f22c535c2f2d12754fc) also applies: M≥11605.455…+2.226…U. Full integer incidences show M≤11700 requires J≤15 and M≤12000 requires J≤28; if J≥10 and C123≥202 then U≥14 and the stronger mixed-pool certificate gives **M≥12343**. These upper shelves are conditional restrictions on candidates, not unconditional upper bounds on M. Large J exclusions alone do not exclude the low J inventories still permitted.

**Replay:** `python3 -I verify.py ATLAS_DIR BASE_PY`. The two source input hashes are pinned by the checker and base row library. The script checks disjoint-stock prices and restored zero-row signs, the native-Hoffman incidence arithmetic, and the two physical 234 readings. No optimizer is needed.

