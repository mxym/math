# Height at an empty ordinary vertex and the threshold 678

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38, on every palette,
**T+13N ≥ 678** for the numbers of unoriented genuine 026 and 018 axes.
If the graph contains at most 24 Fano axes the lower bound is **681**. These are necessary conditions, not a nonexistence proof.

We use the [677 ledger](../2027-01-02-ordinary-empty-root-mod-four-677/): ordinary 016-axis population D ≤ 136, site multiplicity m ≤ 22, used tips k, used mate pairs j, distinct full pairs s with collision count P, and z exterior ordinary lines of height two. An exterior site of height i sees i vertices from each of the two shores. For a nonempty site let b be its number of empty neighbours, π its half-filled squares opposite an empty site, Y=2z−m+π and O the ordinary-transfer lower bound in the [directed ledger](../2027-01-02-ordinary-directed-675/). Thus ΣY=0 and Σm=16D. The inventory constant is the integer K=2354099+Σ(19012k+292P−13133m)/4. We prove K≥1987800. All local minima use only the published 677 cell cuts: **no removal of the (12,22,s≥38) cells**.

## One empty site, no singles

Let r be the empty vertex. Write H and B for the numbers of ordinary axes respectively high and blind at r, and S=Σ_{x~r}m_x. Every axis is external at r. Counting its support neighbours gives B=D−S/2+H. Moreover 4H is the sum of the fourteen directed loads into r. An axis blind at r sees at least two high vertices among its neighbours. In fact if s_f is its support indicator and h=(As_f−4s_f)/2 its exterior height (zero on the support), the SRG identity gives Ah=16−4s_f−5h. At a blind vertex the fourteen neighbours all lie off support; the number high exceeds the number blind by two. Consequently
~~~
sum_{x~r} min(z_x,B) >= 2B.
~~~
This uses distinct high axes at each neighbour, not an average estimate.

A **source** here means precisely the 677 neighbour (m,k,j,s,z)=(22,12,5,39,0); its load into r is exactly eleven. Write E_x=1 for a nonsource neighbour, and zero otherwise. There is at least one nonsource since 14·11 is not divisible by four. First relax the other loads to zero; then 4H≥11(#sources). The preceding two formulas imply ΣI≥0 over the 98 nonempty sites, where
~~~
I=8bm+4b(m+Y)−44(b−E_x)−m.
~~~
Indeed b=1 implies π=0, so the nonnegative inequality is 8(S+Σ_{x~r}z_x)−44(#sources)−16D≥0. For D≤128 the verifier prices Y,b,m,I with coefficients respectively −553234005824,−52570548759834,−1426951083704,+301867224249 on the original combined scale; the exact constant term is the minimum residual at one site. The signs respect Σm≤2048 and ΣI≥0. This gives K≥1988270.

For D≥129 suppose K<1987800. Keep the same 675 combined price (constant 576355739400000, denominator 40000000000). Minimize among the 84 exterior sites and among the source neighbours separately, getting z₀=−156457126485280 and z₁=−156456008785660 (here these two constants are prices, not heights). The budget above 84z₀+14z₁ must be strictly less than 104467008362760. Each nonsource costs at least 19824506778680 above z₁; consequently there are only 1 to 5 of them. Retain in its key (m,z,a), where a is a lower bound for the load into r. To compute a, the u=14−k unused tips have 2(7−k+j) caps min(12,k,m,24−m) and all other caps min(12,k−1,m), by the existing two-way ledger. Subtract the sum of the u−1 largest caps from O, and take the positive part. The code also records the maximum individual cap to verify the exact source load.

At equal m,z discard a cost/load pair only if another permits a weakly smaller incoming bound at weakly lower price. There are 37 nondominated, individually affordable rows. Enumerate all unordered lists of 1≤l≤5 such rows strictly below budget, filling the other 14−l places by sources. Odd S is impossible. For every even S, the integer B must be at least
~~~
max(0,129−S/2+ceil((11(14−l)+Σa)/4)).
~~~
None of those lists admits B up to 136 satisfying the truncated high-neighbour inequality. The proof never assumes a zero budget residual implies a realizable graph.

## Boundaries of singleton sites

Let n be the number of single sites and let A be the number of distinct nonsingle sites sharing an edge of an ordinary support with any single. We use this count when each ordinary line contains at most seven singles; all remaining cases have their separate published multisingular-line prices. On the sixteen-site ordinary nucleus enumerate every subset of 1 through 7 vertices. The minimum boundary **vertex** counts are (4,6,7,7,7,7,7); the minimum boundary **edge** counts are (4,6,8,8,10,10,10). The code includes the eight named neighbour masks of the [ordinary signed nucleus](../2026-12-21-norm16-cap-2310-and-rank38-support.md). Distinct lines meet in at most four sites and any one shore of either meets the other support in at most two: at rank 38 a repeated same-shore pair gives its full [common square](../2026-12-28-rank38-ordinary-016-cap142/), and the [no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/) allows no other contact on that pair. Without any repeated oriented cell the assertions also hold immediately. For a line with one single its four boundary sites belong to just one shore.

For n=1, 2–3, 4–7, 8–14 and ≥15 the respective lower bounds on A are 4,6,7,8 and 9. Here are details for possible collisions. If a line has at least three singles its seven boundary sites and those from any other nonempty contributing line already give at least nine (a singleton adds at least two new; a multiple contributes at least six with at most four in common). Two pair-lines contribute at least eight, and one pair-line plus a singleton also gives eight. For all singleton lines their four-sets meet in at most two. Within six points there are at most three (their complementary pairs are disjoint), within seven at most seven (complementary triples share at most one, so pack pairs), within eight at most fourteen (pack triples). Finally on eight sites each pair-line, if in a multiple-line family, has a boundary of at least six; if it has more than six, it cannot coexist there with any singleton or pair-line. Thus each has a two-point complement. Complements of pair-lines are disjoint. Each singleton's four-set must contain all these complement pairs. With just one pair-line there are at most three singleton lines; with two there is at most one, with three or four none. This proves all claimed thresholds.

For e=2, 8≤n≤14, A=8, at least one nonsingle has m≤21. Otherwise 16 divides 22(97−n)+n, forcing n=14. Each of the eight nonsingle boundary vertices, then of multiplicity 22, has at most two once-used incident tips: remove the owners of any three and at least nineteen axes remain on at most eleven tips, impossible. But the sixteen-unit edge budget is strictly exceeded: each line with t≤7 singles sends more than 8t/7 support edges to nonsingles by the checked edge minima. These edges are distinct, and each is once-used because one endpoint is single. In rate 12 the new restricted minimum is −135763000 against −156901200 unrestricted.

## Completing the finite ledger

* For e=0,n=1 or 2, at least 10 or 16 sites respectively have a nonempty unused neighbour sending at most one. For two singles use their ten unused neighbours each, with at most two common neighbours, then remove the two sites. For one single its ten unused neighbours are all distinct from it. The 676 bound on the number of incoming loads ≤1 (lowcap in the code) must be positive there. Use this, exact n and the eight-site lower bound on any nonempty odd-m support from 677. For e=0,n=0 and e=1,n=2,3, a min-plus recursion uses the exact number of sites, sum m in 16ℤ up to 2176, and count of odd sites capped at eight (zero or ≥8, including singles). At e=1,n≥4 the extra seventh boundary earns 60191667/40000 over the old six-boundary price. Terms calibrated with two selected singles still use only that original test.
* For e=2,3 price the number b of empty neighbours and its second binomial moment on the nonempty sites. In any fixed induced empty-site graph with q edges and degrees t_i these sums are 14e−2q and 2 binom(e,2)−q−Σ binom(t_i,2). The second counts common neighbours of empty pairs and removes their empty common neighbours. The verifier restores the original local discount on b=1, then bounds the combined tariff pointwise using the two exact moments, Y, n, Σm and the odd-site lower bound. Enter the preceding genuine boundary price separately. The only additional restricted-m calculation needed is the explicit e=2 case above.
* For e=5 apply the same two moments to the [661 elementary price](../2027-01-01-ordinary-661-forces-2196/), using P≥76 on the 677 exceptional cell. J=2π−b cap sums to ≤0; each price C≥q+tY−rJ+ub+v binom(b,2) has t≥2r≥0 as required by the extremized local (z,π) enumeration. The two integer prices verify on all 20,996 rows; take the stronger after summing at each permitted pair of moments.
* The other ranges retain their unrestricted prices explicitly named in 677. As before,
  2399(T+13N) ≥ K+292(binom(F,2)+3F−h)−18600F+964N,
  with F≤25 and h≤28 at F=25, and h≤min(binom(F,2),⌊3F/2⌋) otherwise. The two numerators are at least 1624124 and 1632504, respectively, against 677·2399=1624123 and 680·2399=1631320.

Run `python3 -IBu verify.py` with the linked source directories plus the upstream 675/676 dependencies as siblings, or give their common parent as sole argument. The proof uses Python standard library and C++17; all certificates and comparisons are integer.
