# The all-color 337 short-pair bound charges every actual marked 026

Zhang, Yongxian

In a hypothetical rank-38 Conway graph, fix a nonedge P and any m distinct genuine 337 fields with this positive pair. The two common neighbors of P are the hats. Write b for the number of selected fields with a zero at one hat and N_m for the number of actual unordered exchanges of radius at most eighteen. Then
~~~
             8 N_m ≥ 11m + b − 201.
             8 N   ≥ 11B + H26 − 835,758.
~~~
Here B is the total genuine 337 population. H26 is the total number of **genuine oriented 026 with a marked negative three-path component**, by the [all-color transfer](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02); it is not the number of all 026s. The result has no bad–bad edge correction, no Fano correction and no missing-color assumption. In particular a nineteen-source family with a bad must contain at least two distinct physical short exchanges; a 27-source family with a bad must contain at least 13. The inequalities alone do not exclude an entire large branch.

## Charging the actual bad endpoints in a matching

Delete degree-at-least-two vertices from the short graph until just a matching plus isolates remains. In this graph t is the number of components, k the number of two-source components, m=t+k, N_m=k. On reinstating a deleted vertex the slack 8N_m−11m−b goes up by at least 16−11−1=4. It suffices to show **11t+3k+b≤201 for physical matchings**, where both bad endpoints of a double group count. The [all-color eight-for-eleven theorem](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) bounds k by 1/4/8/12 at t=18/17/16/15; otherwise k≤t and t≤18. The [long-transversal bad caps](https://github.com/mxym/math/commit/5755d6e0406e8c3215314f4af7281e6c7a338d4f) bound the number z of groups containing a bad by selecting a bad representative from every such group. Thus b≤min(t+k,2z,z+k). This step does not replace the desired b by z.

Independently choose a uniform endpoint in each doubled group. Put W=Σ(r−19) on the resulting all-long transversal and v=4 E W + Σ r_j, where the second sum uses the actual radii of the k double groups. If b' is twice the expected number of bad fields, then b'=b+(number of bad singletons)≥b. With a,c,F,W_min as in the preceding mixed-hat proof let y=2 E(aD_P+c·1−Σsources). Its charge is q=2(2a−9c−3t), its two-root sum p=4(3a+c−t) and its two-hat sum h=4(−2a+c+t)−b'. The four standing block sums on 4,20,20,51 sites are j, x_P−j,x_H−j,−11q−p−h−x_P−x_H+j with x_P=−4p−4q−2h and x_H=−4h−4q−2p. Minimize the balanced integer square sums of these and of the two diagonals over |j|≤floor(sqrt(16F)); this suffices by Cauchy since ||y||²≤4F. The independent-switch variance formula gives v≤floor((4(F+2W_min)−min||y||²)/2). The physical upper costs for b'=0..6 are:

|t|0|1|2|3|4|5|6|
|--:|--:|--:|--:|--:|--:|--:|--:|
|14|225|218|211|203|195|182|169|
|15|226|219|208|196|184|169|154|
|16|212|204|196|187|178|164|147|
|17|203|195|183|170|157|143|129|

The checker tests all b' through 2t and proves these upper costs are nonincreasing. It combines the actual one/two/three-coordinate face lower bounds of the [15-group proof](https://github.com/mxym/math/commit/dbe37a1b7d045b25f5b4ee7fc1f2dfb888dea301), [16-group proof](https://github.com/mxym/math/commit/38fcc51728a04860c038d44675dd428e15ed2b17), and the all-color eight-for-eleven proof. In the enumeration, radius 12 is a lower-cost bin for **every** r≥12, never an assumption that actual 13 or another radius is absent.

One extra fifteen-group cost is useful. Any toggle of actual radius ten or eleven forces 4EW≥100 already on its one-dimensional face. Otherwise 2(W_0+W_1)<100 and both corners have W≤25. At W≤25 the [existing native chart](https://github.com/mxym/math/commit/5755d6e0406e8c3215314f4af7281e6c7a338d4f) consists solely of six wholly oriented axes of sizes 2,2,2,3,3,3, with W=24. Deleting one changed source leaves every original oriented axis occupied, so each new label lies on one of exactly these same orientations. Its mutual native weight with the old label is 0 or 2, whereas (10−19) or (11−19) mod seven is 5 or 6. Contradiction. The reference's classification of W≤25 does not require the separately studied four-bad case.

For example at t=15,k=12 one bad would give v≤219. Two sevens give at least 136+12·7=220. A seven plus an eight/nine gives at least 128+7+11·8=223 and a single seven with the rest ≥10 gives at least 118+7+110. Without sevens, four or more 8/9 cost ≥124+96. With one to three 8/9, the old single price ≥106 already gives ≥106+3·8+9·10=220. With none, any 10/11 costs ≥100+120; if there is none one gets ≥96+12·12. Thus every such matching is all good. At t=16,k=8 the same physical accounting allows at most one bad endpoint; at t=15,k=11 at most one as well. The checker explicitly tries every internal-radius multiset in the six bins and returns these bounds.

## Four switches at seventeen groups cannot accommodate three bad endpoints

At most two groups can contain bad fields. If there were three bad endpoints, one group would have both endpoints bad and another would contain at least one. Choose the bad endpoint of any mixed bad/good group: there is at most one mixed group in this situation. All four choices but at most this one switch may be toggled keeping a bad at each of the two groups. Both seventeen-corners of each such preserved toggle are [wholly on six oriented orthogonal lines of sizes 2,3,3,3,3,3, with W=32](https://github.com/mxym/math/commit/3c153be6f6eb2e99a09d80f9858573bb4c4a633c). The sixteen shared entries retain all six orientations. Equal labels require r≥14 (a native square-fourteen field does not exist), and different orthogonal labels require r≥12. The at least three preserved switches therefore cost ≥12 each. If there is one mixed group its edge cannot have radius seven, since a [physical radius-seven edge is good at both ends, without assuming absent 026](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02); it costs ≥8. Otherwise all four toggles cost ≥12. Either way v≥4·32+44=172 exceeds the hat upper bound 170 at b'≥3.

## A bad source in nineteen cannot coexist with a sole short edge

Nineteen mutually long sources are impossible. With exactly one short edge choose an eighteen-long transversal containing a bad field, picking the bad endpoint if necessary. By the [one-bad class theorem](https://github.com/mxym/math/commit/4d5548d86879125c336c6c4e3d4cf07bf07bc21f) the whole transversal is a wholly oriented six-axis frame: W=36 with multiplicities (3,3,3,3,3,3), or W=38 with (2,3,3,3,3,4). Write x for the nineteenth source, and W_all for the sum of least native digits over all nineteen. The sole short pair, between x and its mate, can have deficit at most two, so L_actual=Σ(r−19)≥W_all−14. Meanwhile the [whole-rank four-block overlap formula](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) gives L(19,b)≤30 for every b≥1.

If x has one of the six original orientations, its added cost is twice the size of that group, and its only short exchange must be r=12 or 14 (equal-label seven is excluded; cross-line digit zero). Its deficit is then just one. Hence L_actual≥min(36+6,38+4)−7=35. On the opposite orientation to a frame member the added cost is five times that group's size, giving L_actual≥min(36+15,38+10)−14=34. Off all six projective axes, its least axis digits y_i have at least two nonzero entries and Σ y_i²≡4 mod 7. Such six digits have sum at least four (total 2 or 3 cannot work on two nonzero entries). They add Σ n_i y_i, so L_actual≥min(36+3·4,38+2·4)−14=32. All three cases exceed 30. This is an all-color physical nineteen-source result, not an assumption that a prospective eighteen-center is absent.

## Global scope and integer boundary

The checker ranges over every t,k and every bad endpoint count permitted by these ceilings. All satisfy 11t+3k+b≤201. An equality can correspond only to a graph already a matching and isolates; the surviving necessary (t,k,b) are (14,14,5), (15,12,0), (16,8,1), (17,4,2), (18,1,0). No realization is claimed. Summing over all 4158 possible positive nonedges, counting each genuine 337 at its unique root, proves the result. Each oriented marked 026 recovers its 337 and its specific root pair, not an extra copy on every fiber; in the absence of true 026 the additional charge vanishes.

Reproduce using only Python 3 standard library: `python3 -I -B verify.py`. This checker recomputes all integer block minima, six-digit tests, face-payment combinations, switch shapes and equality arithmetic; the prior face bounds and listed native minimum-frame classifications are the explicitly cited geometric inputs.
