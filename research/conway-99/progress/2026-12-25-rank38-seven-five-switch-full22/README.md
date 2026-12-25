# Whole twenty-two-source accounting eliminates all fifth switches in seventeen groups

Zhang, Yongxian

On the seven-marker rank-38 face 016,020,121,125,127,226,337, a batch of seventeen co-positive 337 groups with all inter-group exchanges long has **at most four** switchable groups. A switchable group has two physical endpoints; no shortness assumption on the switch itself is needed. A possible radius-seven Fano exchange is included. In consequence over the whole graph,
~~~
                        8 N ≥ 11 B − 201·4158 .
~~~
Here N counts actual unordered short pairs of co-positive genuine 337s (radius at most 18), B is the full genuine 337 population. Thus **N≥28,140** over the entire seven face, and **N≥28,980** in its S=1 subcase. This is a necessary stock price, not a solution to Conway 99.

## Keep all 22 physical sources

Assume five switchable groups and freeze arbitrary representatives of any extra groups. The [previous tariff](https://github.com/mxym/math/commit/64947ddd7a09260dbc0ba0d962f80dc20709db34) selected a minimum-W 17-source transversal and priced the half-mean v=4 mean W+Σr≤203. Unlike the no-seven chart, here one switch *may* have radius seven. At most one of the five can do so: there is at most one physical Fano line on this face, and two copies across groups would force a rectangle with a long side at least 19 and parallel side 7, whose diagonal would have radius at least 26, above 25. Hence the five switch radii total at least 47, and the selected transversal has W≤39, not 38.

Replay the four/five orthogonal-anchor comparison at this larger ceiling: 11 four- and 21 five-anchor preliminary boxes give no completion after 2030 and 1850 search nodes. The six-axis reduction now has 15 signed charts rather than ten, with at most one outsider. Extend each by the five alternate endpoints, using the same native/W comparisons as in the previous checker. At a possible minimum-seven switch do not discard the alternate; if several cheap sevens occur, charge an additional seven for every one beyond the first since their next possible actual radius is at least fourteen. The enlarged search has 868 occupancy patterns, 495 retained cases, and 6365 nodes. Exactly 78 leaves survive the mean-price inequality, **none with even a cheapest possible seven**. No new physical conjecture about Fano angles is involved.

For each leaf take the original seventeen entries and all five alternates simultaneously. Form
~~~
 Lmin = Σ_(i<j among all 22) w_ij
        + Σ_(five internal pairs j) [r_j,min−19−w_j] ,
~~~
where w is the least native digit in 0..6, (r−19) modulo seven. Every cross pair is physically long, so its w is exactly r−19. Only internal pairs receive the signed replacement by their actual minimum radius minus 19. Duplicated native labels remain separate *physical entries*. Larger admissible internal radii increase the resulting total in multiples of seven and cannot help. This is a lower bound on the **ordinary full-family** L=Σ_all(r−19), not the transversal native W and not the weighted half-mean v.

The complete histogram below gives `Lmin:number of leaves`, classified by minimum v and number of unchanged oriented native labels (the old projection alone could not exclude these):

|v0|unchanged|full physical lower costs|
|---:|---:|---|
|196|3|23:1, 25:1, 29:1|
|198|5|25:2, 27:3, 29:2, 31:3, 33:1, 35:1|
|200|4|24:1, 26:1, 27:2, 28:1, 29:2, 30:1, 33:2|
|202|0|35:1|
|202|1|21:1, 23:1|
|203|4|32:13, 34:24, 36:8, 38:5|

All 78 require L≥21. The [full-fiber physical 22 theorem](https://github.com/mxym/math/commit/79468a4966ca87cfecf3e948651146fcd6587dda) gives L≤20 on this face. Its original four-block ceiling was 21; at equality 9D_P−5·1−Σb has charge −3, square 37, zero on P and −1 on H. Its negative would be a true 337 positive on H but with its two common P hats both zero, impossible. Thus **even the single Lmin=21 entry fails**, and no five-switch family exists.

The [already checked component ledger](https://github.com/mxym/math/commit/64947ddd7a09260dbc0ba0d962f80dc20709db34) established 8N_m≥11m−201 except possibly when the whole short graph on m=22 is exactly five disjoint edges. Those five pairs together with the twelve isolated vertices are precisely the forbidden batch. Thus the previous correction K22 vanishes, not merely K22≤126, and the graph-wide conclusion uses the published B≥96443 or 97054. This does not force all 028 axes or all Fano switches to be absent.

### Replay

Using the source files from the two preceding packages and a C++17 compiler run:
~~~
python3 -I -B verify.py PATH_TO_short-circle/verify.py PATH_TO_full-fiber-price/verify.py PATH_TO_broad-component-prices PATH_TO_seven-five-switch-native-inventory
~~~
The full-22 checker content-pins the old enumerator and modifies its search radius and recorded leaf statistic in a temporary directory, never the source files. All fifteen native frame charts are generated afresh at ceiling 39, all leaf bins and counts are checked as exact integers.
