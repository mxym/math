# Active-tip counting at 99 stars: the complete second entrance needs at least 63 genuine 026 axes

Zhang, Yongxian

At station rank 38, let D count ordinary unoriented 016 axes, g count positive-charge genuine 121 fields, and I=2772−g−8D. For **every palette**,
~~~
 g+16D ≤ 3860,       23 I ≥ 8D,
 13620(141−D)+3275 I ≥ 189950.
~~~
For the **second entrance**, with no genuine 018 and at least one genuine unoriented 026, write T for their number and F for the Fano population. Then
~~~
 1801 T + 13104 F ≥ 589823,       T ≥ 63.
~~~
At T=63 the only F still allowed by these bounds is 37; no realization is claimed. This excludes every layer through 62, strengthening the [previous T≥33](https://github.com/mxym/math/commit/07673e5bbfe477616b933132bd026341103e7ae0) without using that result as an input.

**Star and edge counts.** For each graph vertex x, let m be its number of ordinary axes, and k the number of its neighbors used with opposite sign by some such axis through x. Let L count distinct active edges globally. Then Σm=16D and Σk=2L. The [directed-star inequality](https://github.com/mxym/math/commit/cb96f6194e423e2dcc045719d00a2cc0d56165c5) at x gives m≤2k after the [all-palette P4 exclusion](../2026-12-28-all-rank-016-four-contacts-must-be-a-square/). The [site theorem](../2026-12-28-rank38-ordinary-016-cap142/) gives m≤23. Finally g≤2772−2L, and g is even: true 121 fields occur in reflected pairs in the through-edge count. Thus I≥2L−8D and I is nonnegative and even. The first inequality is already short: integer m≤min(2k,23) implies m≤k+11; sum over all stars and round to even.

**Exact necessary (k,m) states, without fitting a graph.** We give the local dynamic program since the older 24-line theorem by itself does not say which k permit 23 lines. A nonempty star uses at least four tips and k≤4m. The seven actual mate pairs have j pairs both active, k−2j having one active, and 7−k+j both inactive; max(0,k−7)≤j≤floor(k/2). Each ordinary axis uses four active mutually nonmate tips, and no triple of its tips can recur in a second axis. Therefore 4m≤binom(k,3)−j(k−2). This already handles the small end; in particular k≤9 does not need any unattested list of signatures.

Orient all lines positive on x. Use the [full/private pair decomposition](../2026-12-28-rank38-ordinary-016-cap142/): in each four-tip block five of its six pairs have a full label occupied on the positive shore; exactly one pair is private. Its two tips are peripheral. In addition to the five full labels the source uses two private positive labels. They never repeat across sources and are disjoint from all full labels by the all-palette same-shore rule. At tip i let r count uses, u peripheral uses, and d distinct full partners. Globally Σr=4m and Σu=2m. Here are the complete necessary tests used, valid at any size of this star:
* 1≤r≤min(m,18), 0≤u≤r, d≥2. The through-edge 18 cap and the five uses per full pair are the physical bounds in the same source.
* For v=1 if the mate of i is active, v=0 otherwise, d+u≤min(12,k−1−v). The u private tip partners are distinct, active, nonmate, and not among the d full partners.
* d≤3r−u≤5d. Each central use chooses three full partners, each peripheral use two.
* 3r−2u≤binom(d,2)−max(0,d−(k−j−1)). Pairs among full partners at i cannot repeat because that would repeat three tips. Each central use consumes three such pairs, each peripheral one. There are exactly k−j occupied mate groups on the active set; deleting the group of i leaves k−j−1 possible groups for its full partners. At least max(0,d−(k−j−1)) pairs are mates and cannot be used.
* Σd≤168−4m−2[binom(14−k,2)−(7−k+j)]. The 84 labels are the unordered nonmate tip pairs; each full label uses two degrees, and 2m distinct private positive labels are already occupied. The subtracted pairs of inactive nonmates cannot be occupied at all, since even a private positive partner needs an active common tip.

For each (k,j,m) retain the least possible d for each (v,r,u) satisfying those tests. Iterate over 2j tips with v=1 and the remaining k−2j with v=0, minimizing Σd at each (Σr,Σu). Sorting just the two types v is legitimate: no chosen ordering of the actual equal-type tips is imposed. Test the resulting minimum at (4m,2m) against the last display. Computing a minimum relaxes any untested compatibility between endpoints; a retained state is not a physical realization. The resulting largest m at k=4,…,14 is
~~~
 1, none, 3, 6, 8, 11, 15, 19, 23, 23, 23.
~~~
The empty star is (0,0). In particular all these states satisfy 12m≤23k, giving 192D≤46L and hence 23I≥8D. The C++ checker actually enumerates all possible m in all these columns, not only their maxima.

**99 stations, one parity word.** Fix D. The sum of deficits 23−m is 2277−16D. There are at least nine even-m stations: modulo two their indicator equals one plus the sum of the signed-unit ordinary support indicators. It has even neighbor count everywhere since each signed ordinary axis is a −4 eigenvector and the graph has even degree. The indicator has odd weight since 16D is even. It is nonempty; at any marked vertex each of its fourteen neighbors must also be adjacent to another marked vertex, and each other vertex accounts for at most two. Its odd weight is at least nine. This is the [original parity theorem](https://github.com/mxym/math/commit/d784fb78a69681bf903606d751227e0f541cdaed), which also proves D≤141.

For each of exactly 99 stations iterate every surviving local m (use its least k). At each exact prefix deficit and even-m count capped at nine keep only the least sum of k. This relaxes inter-station adjacency. At the prescribed deficit, this minimum K gives I≥max(0,2ceil(K/2)−8D), since the actual Σk is even. For D≤127 the 13620(141−D) term alone already exceeds 189950. Thus a maximum tracked deficit of 2277−16·128 suffices without dropping any relevant transition; deficits are nonnegative. Direct integer minimization on 128,…,141 gives the least permitted combined budget 189950, at D=141: K=1185, Σk≥1186 and I≥58. This is a lower bound on two named positive terms, not a separately purchased pair of upper bounds.

**Original certificate, no double use.** The [initial second-entrance affine identity](https://github.com/mxym/math/commit/9d1f5238ae211875b21d18b49daa07a57a9be7f4) proves 1801T+13104F≥399873. Its exact 95-term identity includes the two inequality rows `lim141` and `newActive` with positive multipliers 13620 and 3275. The new verifier first reconstructs that full original-221 identity, then literally omits these two named terms and re-adds all remaining 93 terms, checking every coefficient against 1801T+13104F−399873−13620(141−D)−3275I. That remainder is nonnegative on the second entrance. The newly established 189950 is inserted **only once** to obtain 589823. Lastly rebuild all four seven-anchor and eleven six-anchor fixed-F prices and the small-clique alternative of the [physical price](https://github.com/mxym/math/commit/23f2f8a17db20de9414bb8c40470ae68ee3f5c74). At each integer 0≤F≤54 take the maximum of that price and the new affine bound. The minima near the crossover, at F=35,…,39, are 73,66,63,67,71. All other F are checked too. No assumption on 337, on any individual ordinary axis, or on another exceptional marker is added.

**Replay:** in the full checkout run `python3 -IBu verify.py`. Optional five positional inputs are the old at-least19 package directory, the actual-anchor-price package directory, the decoded rank-38 atlas zip, the base small-shelf verifier, and the three-stock whole-rank checker, in this order. Python standard library, C++17 compiler, integer arithmetic, two temporary helper runs. No optimizer or cached solver output.
